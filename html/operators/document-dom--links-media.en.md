# Links, images and embedded objects

Links, images and embedded objects — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L27070) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

- [`document\dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L37284)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L37284):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_blur(input_ele)
  ```

  <a id="worked-capi_899d4ab586609ca0"></a>
  **LMX example · `dom_html_anchor_element_blur`**

  Call `dom_html_anchor_element_blur` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_anchor_element_blur(ele)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_anchor_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-221)

  Source: [html_anchor_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-215) · [html_anchor_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-91) · [LMX adapter: document.lm2:37277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37277)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_899d4ab586609ca0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L37291)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L37291):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_focus(input_ele)
  ```

  **C implementation:** [html_anchor_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-241)

  Source: [html_anchor_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-235) · [html_anchor_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-92) · [LMX adapter: document.lm2:37277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37277)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_747f18fe5a8e37c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28659)

  **Call shape [`dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28659):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_access_key(input_anchor input_access_key)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-188) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-19) · [LMX adapter: document.lm2:28652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28652)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c45c5ffdbfbd5c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L28670)

  **Call shape [`dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L28670):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_charset(input_anchor input_charset)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-189) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-25) · [LMX adapter: document.lm2:28663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28663)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4f1462c341834bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28681)

  **Call shape [`dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L28681):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_coords(input_anchor input_coords)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-190) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-31) · [LMX adapter: document.lm2:28674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28674)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_355d77c67ba554e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28692)

  **Call shape [`dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28692):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_href(input_anchor input_href)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-191) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-37) · [LMX adapter: document.lm2:28685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28685)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5459aca86bea2ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L28703)

  **Call shape [`dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L28703):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_hreflang(input_anchor input_hreflang)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-192) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-43) · [LMX adapter: document.lm2:28696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28696)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e8fb38519187c830).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28714)

  **Call shape [`dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28714):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_name(input_anchor input_name)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-193) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-49) · [LMX adapter: document.lm2:28707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28707)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f9d651d32e5c2ff3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L28725)

  **Call shape [`dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L28725):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rel(input_anchor input_rel)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-194) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-55) · [LMX adapter: document.lm2:28718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28718)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1a2c6b1c8d41201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L28736)

  **Call shape [`dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L28736):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_rev(input_anchor input_rev)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-195) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-61) · [LMX adapter: document.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28729)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa9f4a74b0488dd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28747)

  **Call shape [`dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L28747):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_shape(input_anchor input_shape)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-196) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-67) · [LMX adapter: document.lm2:28740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28740)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b89147f3a5392be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28647)

  **Call shape [`dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28647):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_tab_index(input_anchor input_tab_index)
  ```

  **C implementation:** [html_anchor_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-200)

  Source: [html_anchor_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-85) · [LMX adapter: document.lm2:28640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28640)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0eb7a4ce7d8640eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28758)

  **Call shape [`dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28758):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_target(input_anchor input_target)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-197) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-73) · [LMX adapter: document.lm2:28751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28751)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd0115015592ee57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28769)

  **Call shape [`dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28769):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_get_type(input_anchor input_type)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-198) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-79) · [LMX adapter: document.lm2:28762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28762)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b2bc7b3ae7efa669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28525)

  **Call shape [`dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28525):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_access_key(input_anchor input_access_key)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-188) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-22) · [LMX adapter: document.lm2:28518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28518)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_277659759e5e58ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L28536)

  **Call shape [`dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L28536):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_charset(input_anchor input_charset)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-189) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-28) · [LMX adapter: document.lm2:28529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28529)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12a9a37f24897d22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28547)

  **Call shape [`dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L28547):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_coords(input_anchor input_coords)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-190) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-34) · [LMX adapter: document.lm2:28540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28540)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_459926aefd8fd8f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28558)

  **Call shape [`dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28558):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_href(input_anchor input_href)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-191) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-40) · [LMX adapter: document.lm2:28551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28551)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a541bb40c3b0806a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L28569)

  **Call shape [`dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L28569):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_hreflang(input_anchor input_hreflang)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-192) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-46) · [LMX adapter: document.lm2:28562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28562)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1686f7517785dcae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28580)

  **Call shape [`dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28580):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_name(input_anchor input_name)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-193) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-52) · [LMX adapter: document.lm2:28573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28573)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28b9cc11300b2b2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L28591)

  **Call shape [`dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L28591):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rel(input_anchor input_rel)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-194) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-58) · [LMX adapter: document.lm2:28584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28584)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb1031319d69cb53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L28602)

  **Call shape [`dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L28602):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_rev(input_anchor input_rev)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-195) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-64) · [LMX adapter: document.lm2:28595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28595)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_345bf7461453cf5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28613)

  **Call shape [`dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L28613):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_shape(input_anchor input_shape)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-196) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-70) · [LMX adapter: document.lm2:28606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28606)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1957f6786cf5ce22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28781)

  **Call shape [`dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28781):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_tab_index(input_anchor input_tab_index)
  ```

  **C implementation:** [html_anchor_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-207)

  Source: [html_anchor_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-88) · [LMX adapter: document.lm2:28774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4ec0da3f1e2196a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28624)

  **Call shape [`dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28624):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_target(input_anchor input_target)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-197) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-76) · [LMX adapter: document.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28617)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c2440feae9c2cfa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L28635)

  **Call shape [`dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L28635):**

  ```lm2
  document\dom\libdom\dom_html_anchor_element_set_type(input_anchor input_type)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-198) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-82) · [LMX adapter: document.lm2:28628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28628)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fec46ff5595e952e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29148)

  **Call shape [`dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29148):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_access_key(input_area input_access_key)
  ```

  **Macro-generated implementation:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-243) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-21) · [LMX adapter: document.lm2:29141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29141)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_525c3b81f1460a7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29159)

  **Call shape [`dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29159):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_alt(input_area input_alt)
  ```

  **Macro-generated implementation:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-244) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-27) · [LMX adapter: document.lm2:29152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29152)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e254de453bfd0fc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L29170)

  **Call shape [`dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L29170):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_coords(input_area input_coords)
  ```

  **Macro-generated implementation:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-245) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-33) · [LMX adapter: document.lm2:29163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29163)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c3c2bd8055644647).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L29181)

  **Call shape [`dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L29181):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_href(input_area input_href)
  ```

  **Macro-generated implementation:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-246) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-39) · [LMX adapter: document.lm2:29174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29174)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e90d15f423aed1a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L29136)

  Get the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L29136):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_no_href(input_ele input_no_href)
  ```

  **C implementation:** [html_area_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-94)

  Source: [html_area_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-87) · [html_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-45) · [LMX adapter: document.lm2:29127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29127)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_68a6dc2cd760a53b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L29192)

  **Call shape [`dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L29192):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_shape(input_area input_shape)
  ```

  **Macro-generated implementation:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-247) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-51) · [LMX adapter: document.lm2:29185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29185)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7fabd8da10472cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29122)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29122):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_tab_index(input_area input_tab_index)
  ```

  **C implementation:** [html_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-122)

  Source: [html_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-115) · [html_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-57) · [LMX adapter: document.lm2:29113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29113)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_769a1e7e35b3fcea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29203)

  **Call shape [`dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29203):**

  ```lm2
  document\dom\libdom\dom_html_area_element_get_target(input_area input_target)
  ```

  **Macro-generated implementation:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-248) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-63) · [LMX adapter: document.lm2:29196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29196)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_145165345fde7088).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29053)

  **Call shape [`dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29053):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_access_key(input_area input_access_key)
  ```

  **Macro-generated implementation:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-243) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-24) · [LMX adapter: document.lm2:29046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29046)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d8f79ee46a59a07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29064)

  **Call shape [`dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29064):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_alt(input_area input_alt)
  ```

  **Macro-generated implementation:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-244) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-30) · [LMX adapter: document.lm2:29057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29057)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_65cc76a2bd0be029).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L29075)

  **Call shape [`dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L29075):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_coords(input_area input_coords)
  ```

  **Macro-generated implementation:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-245) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-36) · [LMX adapter: document.lm2:29068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29068)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_10e8b9baecd7fbe0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L29086)

  **Call shape [`dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L29086):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_href(input_area input_href)
  ```

  **Macro-generated implementation:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-246) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-42) · [LMX adapter: document.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29079)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e7b31164993952b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L29041)

  Set the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L29041):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_no_href(input_ele input_no_href)
  ```

  **C implementation:** [html_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-108)

  Source: [html_area_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-101) · [html_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-48) · [LMX adapter: document.lm2:29032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29032)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_757fb3bdfb587d7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L29097)

  **Call shape [`dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L29097):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_shape(input_area input_shape)
  ```

  **Macro-generated implementation:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-247) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-54) · [LMX adapter: document.lm2:29090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29090)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6f4603bf387b11d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29217)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29217):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_tab_index(input_area input_tab_index)
  ```

  **C implementation:** [html_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-136)

  Source: [html_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-129) · [html_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-60) · [LMX adapter: document.lm2:29208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29208)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9623214bc527cb72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29108)

  **Call shape [`dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29108):**

  ```lm2
  document\dom\libdom\dom_html_area_element_set_target(input_area input_target)
  ```

  **Macro-generated implementation:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-248) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-66) · [LMX adapter: document.lm2:29101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29101)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19e3504ee22a92d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31822)

  **Call shape [`dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31822):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-214) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-23) · [LMX adapter: document.lm2:31815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31815)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ceb51e58f3a0c9b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31810)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31810):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_link_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-95)

  Source: [html_link_element.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-88) · [html_link_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-17) · [LMX adapter: document.lm2:31801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31801)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7da1ed8c9cd5c8e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31833)

  **Call shape [`dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L31833):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_href(input_ele input_href)
  ```

  **Macro-generated implementation:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-215) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-29) · [LMX adapter: document.lm2:31826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31826)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a5d5be5f32e7f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31844)

  **Call shape [`dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31844):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_hreflang(input_ele input_hreflang)
  ```

  **Macro-generated implementation:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-216) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-35) · [LMX adapter: document.lm2:31837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31837)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52919d4f14701941).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31855)

  **Call shape [`dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31855):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-217) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-41) · [LMX adapter: document.lm2:31848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31848)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aefe105bb496c3de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31866)

  **Call shape [`dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L31866):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rel(input_ele input_rel)
  ```

  **Macro-generated implementation:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-218) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-47) · [LMX adapter: document.lm2:31859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31859)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f480c82c7595279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31877)

  **Call shape [`dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L31877):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_rev(input_ele input_rev)
  ```

  **Macro-generated implementation:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-219) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-53) · [LMX adapter: document.lm2:31870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_75dbc5adb35feaef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31888)

  **Call shape [`dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L31888):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-220) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-59) · [LMX adapter: document.lm2:31881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31881)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c7125f17f4940eab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31899)

  **Call shape [`dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31899):**

  ```lm2
  document\dom\libdom\dom_html_link_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-221) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-65) · [LMX adapter: document.lm2:31892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31892)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4a1ce7a8f921027d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31719)

  **Call shape [`dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31719):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-214) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-26) · [LMX adapter: document.lm2:31712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31712)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_abf16f58a7222a2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31707)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31707):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_link_element.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-109)

  Source: [html_link_element.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-102) · [html_link_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31698)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a255db1e79acb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L31730)

  **Call shape [`dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L31730):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_href(input_ele input_href)
  ```

  **Macro-generated implementation:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-215) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-32) · [LMX adapter: document.lm2:31723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31723)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a94e49a11de336).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31741)

  **Call shape [`dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L31741):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_hreflang(input_ele input_hreflang)
  ```

  **Macro-generated implementation:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-216) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-38) · [LMX adapter: document.lm2:31734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31734)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_96ad213cb6e9453a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31752)

  **Call shape [`dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31752):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-217) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-44) · [LMX adapter: document.lm2:31745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31745)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1cd2519116c12fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31763)

  **Call shape [`dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L31763):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rel(input_ele input_rel)
  ```

  **Macro-generated implementation:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-218) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-50) · [LMX adapter: document.lm2:31756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31756)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9eb0e54bab615c21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31774)

  **Call shape [`dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L31774):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_rev(input_ele input_rev)
  ```

  **Macro-generated implementation:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-219) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-56) · [LMX adapter: document.lm2:31767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31767)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a32e0766f7960cad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31785)

  **Call shape [`dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L31785):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-220) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-62) · [LMX adapter: document.lm2:31778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31778)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23b282b9bf008455).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31796)

  **Call shape [`dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31796):**

  ```lm2
  document\dom\libdom\dom_html_link_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-221) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-68) · [LMX adapter: document.lm2:31789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31789)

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

- [`document\dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31016)

  **Call shape [`dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31016):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_align(input_image input_align)
  ```

  **Macro-generated implementation:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-189) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-26) · [LMX adapter: document.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31009)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e59ab68e8ad3d79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L31027)

  **Call shape [`dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L31027):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_alt(input_image input_alt)
  ```

  **Macro-generated implementation:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-190) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-32) · [LMX adapter: document.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31020)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_270ae065e89b3a5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31038)

  **Call shape [`dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L31038):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_border(input_image input_border)
  ```

  **Macro-generated implementation:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-191) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-38) · [LMX adapter: document.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31031)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d67268888aa1406d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30957)

  **Call shape [`dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30957):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_height(input_image input_height)
  ```

  **C implementation:** [html_image_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-196)

  Source: [html_image_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-62) · [LMX adapter: document.lm2:30950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30950)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5dbd08a5802f8f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30968)

  **Call shape [`dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30968):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_hspace(input_image input_hspace)
  ```

  **C implementation:** [html_image_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-210)

  Source: [html_image_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-68) · [LMX adapter: document.lm2:30961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30961)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70628f97947afbf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L31004)

  Get the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L31004):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_is_map(input_ele input_is_map)
  ```

  **C implementation:** [html_image_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-259)

  Source: [html_image_element.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-252) · [html_image_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-86) · [LMX adapter: document.lm2:30995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30995)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6bfc9964ffe6aa22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L31049)

  **Call shape [`dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L31049):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_long_desc(input_image input_long_desc)
  ```

  **Macro-generated implementation:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-192) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-44) · [LMX adapter: document.lm2:31042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31042)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6a9bfbc1f91a6289).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31060)

  **Call shape [`dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31060):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_name(input_image input_name)
  ```

  **Macro-generated implementation:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-188) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31053)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1bcc6c8a1584e411).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31071)

  **Call shape [`dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31071):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_src(input_image input_src)
  ```

  **Macro-generated implementation:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-193) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-50) · [LMX adapter: document.lm2:31064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31064)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fbd190f9ffd8440).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31082)

  **Call shape [`dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L31082):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_use_map(input_image input_use_map)
  ```

  **Macro-generated implementation:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-194) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-56) · [LMX adapter: document.lm2:31075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31075)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2356923ddb028de1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30979)

  **Call shape [`dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30979):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_vspace(input_image input_vspace)
  ```

  **C implementation:** [html_image_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-224)

  Source: [html_image_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-74) · [LMX adapter: document.lm2:30972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30972)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_657f2fa93ffc765c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30990)

  **Call shape [`dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30990):**

  ```lm2
  document\dom\libdom\dom_html_image_element_get_width(input_image input_width)
  ```

  <a id="worked-capi_3b29c50e550657ae"></a>
  **LMX example · `dom_html_image_element_get_width`**

  Call `dom_html_image_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_image_element_get_width(image width)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_image_element.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-238)

  Source: [html_image_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-80) · [LMX adapter: document.lm2:30983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30983)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3b29c50e550657ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30879)

  **Call shape [`dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30879):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_align(input_image input_align)
  ```

  **Macro-generated implementation:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-189) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-29) · [LMX adapter: document.lm2:30872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30872)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e829e32044e877d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30890)

  **Call shape [`dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30890):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_alt(input_image input_alt)
  ```

  **Macro-generated implementation:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-190) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-35) · [LMX adapter: document.lm2:30883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30883)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_873a69dfdc8a3147).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30901)

  **Call shape [`dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30901):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_border(input_image input_border)
  ```

  **Macro-generated implementation:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-191) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-41) · [LMX adapter: document.lm2:30894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30894)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c35775acd8e41df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30820)

  **Call shape [`dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30820):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_height(input_image input_height)
  ```

  **C implementation:** [html_image_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-203)

  Source: [html_image_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-65) · [LMX adapter: document.lm2:30813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30813)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6271f66bb712f65f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30831)

  **Call shape [`dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30831):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_hspace(input_image input_hspace)
  ```

  **C implementation:** [html_image_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-217)

  Source: [html_image_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-71) · [LMX adapter: document.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30824)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f17c7e3146e84d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30867)

  Set the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L30867):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_is_map(input_ele input_is_map)
  ```

  **C implementation:** [html_image_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-273)

  Source: [html_image_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-266) · [html_image_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-89) · [LMX adapter: document.lm2:30858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30858)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49c47008ed6c8ad9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30912)

  **Call shape [`dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30912):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_long_desc(input_image input_long_desc)
  ```

  **Macro-generated implementation:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-192) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-47) · [LMX adapter: document.lm2:30905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30905)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_44fe7d51fb490555).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30923)

  **Call shape [`dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30923):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_name(input_image input_name)
  ```

  **Macro-generated implementation:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-188) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30916)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52d897eb37042889).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30934)

  **Call shape [`dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30934):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_src(input_image input_src)
  ```

  **Macro-generated implementation:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-193) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-53) · [LMX adapter: document.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30927)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c360c6e7ccb9466).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30945)

  **Call shape [`dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30945):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_use_map(input_image input_use_map)
  ```

  **Macro-generated implementation:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-194) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-59) · [LMX adapter: document.lm2:30938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30938)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ba920c62b60384cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30842)

  **Call shape [`dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30842):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_vspace(input_image input_vspace)
  ```

  **C implementation:** [html_image_element.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-231)

  Source: [html_image_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-77) · [LMX adapter: document.lm2:30835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30835)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9fac7d69d80931e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30853)

  **Call shape [`dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30853):**

  ```lm2
  document\dom\libdom\dom_html_image_element_set_width(input_image input_width)
  ```

  **C implementation:** [html_image_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-245)

  Source: [html_image_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-83) · [LMX adapter: document.lm2:30846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30846)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf01553d280e449b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31925)

  Get the areas property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L31925):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_areas(input_ele input_areas)
  ```

  **C implementation:** [html_map_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-213)

  Source: [html_map_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-205) · [html_map_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=en#line-25) · [LMX adapter: document.lm2:31916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31916)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d0798b1968b3f98f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31937)

  **Call shape [`dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31937):**

  ```lm2
  document\dom\libdom\dom_html_map_element_get_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-190) · [macro body: html_map_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-153)

  Source: [html_map_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=en#line-19) · [LMX adapter: document.lm2:31930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31930)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6af88a98190ca9c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31911)

  **Call shape [`dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31911):**

  ```lm2
  document\dom\libdom\dom_html_map_element_set_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-190) · [macro body: html_map_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-170)

  Source: [html_map_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=en#line-22) · [LMX adapter: document.lm2:31904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31904)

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

- [`document\dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30324)

  **Call shape [`dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30324):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_content_document(input_ele input_content_document)
  ```

  **C implementation:** [html_frame_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-223)

  Source: [html_frame_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-66) · [LMX adapter: document.lm2:30316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30316) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:30316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30316)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95730103e6e00902).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30347)

  **Call shape [`dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30347):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-218) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-18) · [LMX adapter: document.lm2:30340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30340)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9531d9e1230ee56f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30336)

  **Call shape [`dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30336):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-215) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-27) · [LMX adapter: document.lm2:30329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30329)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1450ffecbc2dadf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30358)

  **Call shape [`dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30358):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-220) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-30) · [LMX adapter: document.lm2:30351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30351)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4b79445e6feb6b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30369)

  **Call shape [`dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30369):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-219) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-36) · [LMX adapter: document.lm2:30362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30362)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9b2558f25b1e4077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30380)

  **Call shape [`dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30380):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-216) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-42) · [LMX adapter: document.lm2:30373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30373)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cab28fb174e148d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L30311)

  Get the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L30311):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_no_resize(input_ele input_no_resize)
  ```

  **C implementation:** [html_frame_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-94)

  Source: [html_frame_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-87) · [html_frame_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-63) · [LMX adapter: document.lm2:30302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30302)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24cebd5d3228323e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30391)

  **Call shape [`dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30391):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-221) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-48) · [LMX adapter: document.lm2:30384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30384)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f78c74dc371f36d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30402)

  **Call shape [`dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30402):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_get_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-217) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-54) · [LMX adapter: document.lm2:30395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30395)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7672d615ad4cd300).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30242)

  **Call shape [`dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30242):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-218) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-21) · [LMX adapter: document.lm2:30235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30235)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_72886db98b1e9540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30231)

  **Call shape [`dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30231):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-215) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-24) · [LMX adapter: document.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30224)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5050c28d6db130b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30253)

  **Call shape [`dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30253):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-220) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-33) · [LMX adapter: document.lm2:30246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30246)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5deb98598541e078).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30264)

  **Call shape [`dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30264):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-219) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-39) · [LMX adapter: document.lm2:30257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30257)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b4d6d1af58a17167).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30275)

  **Call shape [`dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30275):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-216) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-45) · [LMX adapter: document.lm2:30268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30268)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0de56843edd022b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L30219)

  Set the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L30219):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_no_resize(input_ele input_no_resize)
  ```

  <a id="worked-capi_7125bfbb82eca3ff"></a>
  **LMX example · `dom_html_frame_element_set_no_resize`**

  Call `dom_html_frame_element_set_no_resize` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_frame_element_set_no_resize(ele no_resize)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_frame_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-108)

  Source: [html_frame_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-101) · [html_frame_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-60) · [LMX adapter: document.lm2:30210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7125bfbb82eca3ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30286)

  **Call shape [`dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30286):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-221) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-51) · [LMX adapter: document.lm2:30279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30279)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9392a28ee25c092a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30297)

  **Call shape [`dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30297):**

  ```lm2
  document\dom\libdom\dom_html_frame_element_set_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-217) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-57) · [LMX adapter: document.lm2:30290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30290)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1c353ac0edb6c9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L30440)

  **Call shape [`dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L30440):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_cols(input_ele input_cols)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-188) · [macro body: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-150)

  Source: [html_frameset_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30432)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60dbdcf2520fa3b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L30452)

  **Call shape [`dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L30452):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_get_rows(input_element input_rows)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-187) · [macro body: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-150)

  Source: [html_frameset_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-17) · [LMX adapter: document.lm2:30444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30444)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11dbe57f0d2cd84b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L30415)

  **Call shape [`dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L30415):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_cols(input_ele input_cols)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-188) · [macro body: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-167)

  Source: [html_frameset_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30407)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50adab5fbbfd110c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L30427)

  **Call shape [`dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L30427):**

  ```lm2
  document\dom\libdom\dom_html_frame_set_element_set_rows(input_element input_rows)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-187) · [macro body: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-167)

  Source: [html_frameset_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30419)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9545585bb9ffce9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30720)

  **Call shape [`dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30720):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-188) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-24) · [LMX adapter: document.lm2:30713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30713)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50cee3c4d4c2950b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30697)

  Get the content_document property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30697):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_content_document(input_ele input_content_document)
  ```

  **C implementation:** [html_iframe_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-206)

  Source: [html_iframe_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-199) · [html_iframe_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-78) · [LMX adapter: document.lm2:30688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30688)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9d2dc7bfb2ea65d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30731)

  **Call shape [`dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30731):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-194) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-18) · [LMX adapter: document.lm2:30724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30724)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_93d4605cb708bae3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30742)

  **Call shape [`dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30742):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_height(input_element input_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-196) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-66) · [LMX adapter: document.lm2:30735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30735)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1447aa2fc6f5762b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30709)

  **Call shape [`dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30709):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-187) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-33) · [LMX adapter: document.lm2:30702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30702)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_810188a857e656bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30753)

  **Call shape [`dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30753):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-192) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-36) · [LMX adapter: document.lm2:30746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30746)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bd33570d632c5bb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30764)

  **Call shape [`dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30764):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-191) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-42) · [LMX adapter: document.lm2:30757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30757)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4ad5a8355bccb5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30775)

  **Call shape [`dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30775):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-189) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-48) · [LMX adapter: document.lm2:30768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30768)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb5a418e38a6c4dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30786)

  **Call shape [`dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30786):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-193) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-54) · [LMX adapter: document.lm2:30779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30779)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_88e8cb1cd59e35c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30797)

  **Call shape [`dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30797):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-190) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-60) · [LMX adapter: document.lm2:30790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30790)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_048b0649a5b819b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30808)

  **Call shape [`dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30808):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_get_width(input_element input_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-195) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-72) · [LMX adapter: document.lm2:30801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30801)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c05700b3c33bb5db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30595)

  **Call shape [`dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30595):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-188) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-27) · [LMX adapter: document.lm2:30588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30588)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a6359f6226d10801).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30606)

  **Call shape [`dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L30606):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-194) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-21) · [LMX adapter: document.lm2:30599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30599)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a1feda9872e30cb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30617)

  **Call shape [`dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30617):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_height(input_element input_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-196) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-69) · [LMX adapter: document.lm2:30610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30610)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28f2d2b90243a398).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30584)

  **Call shape [`dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L30584):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-187) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-30) · [LMX adapter: document.lm2:30577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30577)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fe3c955b486c20e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30628)

  **Call shape [`dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L30628):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-192) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-39) · [LMX adapter: document.lm2:30621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30621)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5b74775b0491fe4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30639)

  **Call shape [`dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L30639):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-191) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-45) · [LMX adapter: document.lm2:30632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30632)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_64a5e0daeb352054).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30650)

  **Call shape [`dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30650):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-189) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-51) · [LMX adapter: document.lm2:30643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30643)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_87781663236e25e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30661)

  **Call shape [`dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L30661):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-193) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-57) · [LMX adapter: document.lm2:30654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30654)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3c3201529f8a0d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30672)

  **Call shape [`dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30672):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-190) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-63) · [LMX adapter: document.lm2:30665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30665)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70ef1e8a7c10e6b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30683)

  **Call shape [`dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30683):**

  ```lm2
  document\dom\libdom\dom_html_iframe_element_set_width(input_element input_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-195) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-75) · [LMX adapter: document.lm2:30676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30676)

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

- [`document\dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28916)

  **Call shape [`dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28916):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_align(input_applet input_align)
  ```

  **Macro-generated implementation:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-188) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-18) · [LMX adapter: document.lm2:28909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28909)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e95fbe12f3290871).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28927)

  **Call shape [`dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L28927):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_alt(input_applet input_alt)
  ```

  **Macro-generated implementation:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-189) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-24) · [LMX adapter: document.lm2:28920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28920)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4277c81cb894bd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28938)

  **Call shape [`dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L28938):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_archive(input_applet input_archive)
  ```

  **Macro-generated implementation:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-190) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-30) · [LMX adapter: document.lm2:28931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28931)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc25afaabdd380c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28960)

  **Call shape [`dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L28960):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code(input_applet input_code)
  ```

  **Macro-generated implementation:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-191) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-36) · [LMX adapter: document.lm2:28953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28953)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_26ec02615962639b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28949)

  **Call shape [`dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L28949):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_code_base(input_applet input_code_base)
  ```

  **Macro-generated implementation:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-192) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-42) · [LMX adapter: document.lm2:28942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28942)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7a583943cfc63ab5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28971)

  **Call shape [`dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28971):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_height(input_applet input_height)
  ```

  **Macro-generated implementation:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-193) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-48) · [LMX adapter: document.lm2:28964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28964)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_48f040743750322d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28893)

  **Call shape [`dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L28893):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_hspace(input_applet input_hspace)
  ```

  **C implementation:** [html_applet_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-198)

  Source: [html_applet_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-73) · [LMX adapter: document.lm2:28886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28886)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_585c9fdc5a49fa5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28982)

  **Call shape [`dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28982):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_name(input_applet input_name)
  ```

  **Macro-generated implementation:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-194) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-54) · [LMX adapter: document.lm2:28975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28975)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8614e609e670469f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28993)

  **Call shape [`dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L28993):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_object(input_applet input_object)
  ```

  **Macro-generated implementation:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-195) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-60) · [LMX adapter: document.lm2:28986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28986)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0bb63b174e980f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28904)

  **Call shape [`dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L28904):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_vspace(input_applet input_vspace)
  ```

  **C implementation:** [html_applet_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-212)

  Source: [html_applet_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-79) · [LMX adapter: document.lm2:28897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28897)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67cb26c0d6c2de64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29004)

  **Call shape [`dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29004):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_get_width(input_applet input_width)
  ```

  <a id="worked-capi_e1ad37c830d5739a"></a>
  **LMX example · `dom_html_applet_element_get_width`**

  Call `dom_html_applet_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_applet_element_get_width(applet width)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Macro-generated implementation:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-196) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-66) · [LMX adapter: document.lm2:28997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28997)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e1ad37c830d5739a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28793)

  **Call shape [`dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28793):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_align(input_applet input_align)
  ```

  **Macro-generated implementation:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-188) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-21) · [LMX adapter: document.lm2:28786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28786)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f8e447bcad59c5c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28804)

  **Call shape [`dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L28804):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_alt(input_applet input_alt)
  ```

  **Macro-generated implementation:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-189) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-27) · [LMX adapter: document.lm2:28797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28797)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e83b2d16d33e357a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28815)

  **Call shape [`dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L28815):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_archive(input_applet input_archive)
  ```

  **Macro-generated implementation:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-190) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-33) · [LMX adapter: document.lm2:28808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28808)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_201b8602c517d595).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28837)

  **Call shape [`dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L28837):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code(input_applet input_code)
  ```

  **Macro-generated implementation:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-191) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-39) · [LMX adapter: document.lm2:28830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28830)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c87a0c604cf82a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28826)

  **Call shape [`dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L28826):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_code_base(input_applet input_code_base)
  ```

  **Macro-generated implementation:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-192) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-45) · [LMX adapter: document.lm2:28819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28819)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a14110a672df7ca7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28848)

  **Call shape [`dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28848):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_height(input_applet input_height)
  ```

  **Macro-generated implementation:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-193) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-51) · [LMX adapter: document.lm2:28841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28841)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b1bbf46a58e38d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L29016)

  **Call shape [`dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L29016):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_hspace(input_applet input_hspace)
  ```

  **C implementation:** [html_applet_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-205)

  Source: [html_applet_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-76) · [LMX adapter: document.lm2:29009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29009)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e549f659607dadfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28859)

  **Call shape [`dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28859):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_name(input_applet input_name)
  ```

  **Macro-generated implementation:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-194) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-57) · [LMX adapter: document.lm2:28852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28852)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c302ac4cb9e1a77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28870)

  **Call shape [`dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L28870):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_object(input_applet input_object)
  ```

  **Macro-generated implementation:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-195) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-63) · [LMX adapter: document.lm2:28863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28863)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d448f128c2005fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L29027)

  **Call shape [`dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L29027):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_vspace(input_applet input_vspace)
  ```

  **C implementation:** [html_applet_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-219)

  Source: [html_applet_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-82) · [LMX adapter: document.lm2:29020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29020)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7b45e36b30f1d71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28881)

  **Call shape [`dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28881):**

  ```lm2
  document\dom\libdom\dom_html_applet_element_set_width(input_applet input_width)
  ```

  **Macro-generated implementation:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-196) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-69) · [LMX adapter: document.lm2:28874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28874)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_033e9387b1a93a81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29935)

  **Call shape [`dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L29935):**

  ```lm2
  document\dom\libdom\dom_html_document_get_anchors(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-170) · [LMX adapter: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29928)

  Source: [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-170) · [LMX adapter: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29928)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d78ec3df0e4ddb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29941)

  **Call shape [`dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L29941):**

  ```lm2
  document\dom\libdom\dom_html_document_get_applets(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-140) · [LMX adapter: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29928)

  Source: [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-140) · [LMX adapter: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29928)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b86a4433545359bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29953)

  **Call shape [`dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L29953):**

  ```lm2
  document\dom\libdom\dom_html_document_get_images(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-130) · [LMX adapter: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29928)

  Source: [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-130) · [LMX adapter: document.lm2:29928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29928)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d54578bfff6911d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32340)

  **Call shape [`dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32340):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_align(input_object input_align)
  ```

  **Macro-generated implementation:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-191) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32333)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a2842094c11291b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:30 (libdom: dom_html_object_element_get_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32333)

- [`document\dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L32351)

  **Call shape [`dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L32351):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_archive(input_object input_archive)
  ```

  **Macro-generated implementation:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-192) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-36) · [LMX adapter: document.lm2:32344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32344)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13be4bffc367081e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:36 (libdom: dom_html_object_element_get_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-36) · [LMX adapter: document.lm2:32344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32344)

- [`document\dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32362)

  **Call shape [`dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32362):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_border(input_object input_border)
  ```

  **Macro-generated implementation:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-193) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-42) · [LMX adapter: document.lm2:32355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32355)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_398c693a057404de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:42 (libdom: dom_html_object_element_get_border)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-42) · [LMX adapter: document.lm2:32355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32355)

- [`document\dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L32384)

  **Call shape [`dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L32384):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code(input_object input_code)
  ```

  **Macro-generated implementation:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-190) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-24) · [LMX adapter: document.lm2:32377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32377)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55ede9614fdf5094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:24 (libdom: dom_html_object_element_get_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-24) · [LMX adapter: document.lm2:32377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32377)

- [`document\dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L32373)

  **Call shape [`dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L32373):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_base(input_object input_code_base)
  ```

  **Macro-generated implementation:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-194) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-48) · [LMX adapter: document.lm2:32366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32366)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_16950719823a6fa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:48 (libdom: dom_html_object_element_get_code_base)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-48) · [LMX adapter: document.lm2:32366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32366)

- [`document\dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L32395)

  **Call shape [`dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L32395):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_code_type(input_object input_code_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-195) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-54) · [LMX adapter: document.lm2:32388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32388)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_17f4bd675617e476).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:54 (libdom: dom_html_object_element_get_code_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-54) · [LMX adapter: document.lm2:32388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32388)

- [`document\dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L32316)

  **Call shape [`dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L32316):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_content_document(input_object input_content_document)
  ```

  **C implementation:** [html_object_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-286)

  Source: [html_object_element.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-126) · [LMX adapter: document.lm2:32308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32308) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:32308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32308)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2be378bc177468d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:126 (libdom: dom_html_object_element_get_content_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-126) · [LMX adapter: document.lm2:32308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32308)

- [`document\dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L32406)

  **Call shape [`dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L32406):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_data(input_object input_data)
  ```

  **Macro-generated implementation:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-196) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-60) · [LMX adapter: document.lm2:32399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32399)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0407533a87107d31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:60 (libdom: dom_html_object_element_get_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-60) · [LMX adapter: document.lm2:32399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32399)

- [`document\dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L32303)

  **Call shape [`dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L32303):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_declare(input_ele input_declare)
  ```

  **C implementation:** [html_object_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-246)

  Source: [html_object_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-66) · [LMX adapter: document.lm2:32296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32296)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5c8ddff79c1b447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:66 (libdom: dom_html_object_element_get_declare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-66) · [LMX adapter: document.lm2:32296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32296)

- [`document\dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32417)

  **Call shape [`dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32417):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_height(input_object input_height)
  ```

  **Macro-generated implementation:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-197) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-72) · [LMX adapter: document.lm2:32410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32410)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a60761464e4e066).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:72 (libdom: dom_html_object_element_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-72) · [LMX adapter: document.lm2:32410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32410)

- [`document\dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L32269)

  **Call shape [`dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L32269):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_hspace(input_object input_hspace)
  ```

  **C implementation:** [html_object_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-204)

  Source: [html_object_element.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-108) · [LMX adapter: document.lm2:32262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32262)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cfe511fbca34bd21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:108 (libdom: dom_html_object_element_get_hspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-108) · [LMX adapter: document.lm2:32262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32262)

- [`document\dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32428)

  **Call shape [`dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32428):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_name(input_object input_name)
  ```

  **Macro-generated implementation:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-198) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-78) · [LMX adapter: document.lm2:32421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32421)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f512721edaa8532e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:78 (libdom: dom_html_object_element_get_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-78) · [LMX adapter: document.lm2:32421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32421)

- [`document\dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L32439)

  **Call shape [`dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L32439):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_standby(input_object input_standby)
  ```

  **Macro-generated implementation:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-199) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-84) · [LMX adapter: document.lm2:32432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32432)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5c2c26b4e5336b81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:84 (libdom: dom_html_object_element_get_standby)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-84) · [LMX adapter: document.lm2:32432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32432)

- [`document\dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32280)

  **Call shape [`dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32280):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_tab_index(input_object input_tab_index)
  ```

  **C implementation:** [html_object_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-232)

  Source: [html_object_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-114) · [LMX adapter: document.lm2:32273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32273)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d49732ad2012a1c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:114 (libdom: dom_html_object_element_get_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-114) · [LMX adapter: document.lm2:32273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32273)

- [`document\dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32450)

  **Call shape [`dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32450):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_type(input_object input_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-200) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-90) · [LMX adapter: document.lm2:32443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_259e17b97aa8432f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:90 (libdom: dom_html_object_element_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-90) · [LMX adapter: document.lm2:32443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32443)

- [`document\dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L32461)

  **Call shape [`dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L32461):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_use_map(input_object input_use_map)
  ```

  **Macro-generated implementation:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-201) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-96) · [LMX adapter: document.lm2:32454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32454)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd53723288836a62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:96 (libdom: dom_html_object_element_get_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-96) · [LMX adapter: document.lm2:32454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32454)

- [`document\dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L32291)

  **Call shape [`dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L32291):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_vspace(input_object input_vspace)
  ```

  **C implementation:** [html_object_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-218)

  Source: [html_object_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-120) · [LMX adapter: document.lm2:32284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32284)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_545d02f402d0fe8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:120 (libdom: dom_html_object_element_get_vspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-120) · [LMX adapter: document.lm2:32284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32284)

- [`document\dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32472)

  **Call shape [`dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32472):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_width(input_object input_width)
  ```

  **Macro-generated implementation:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-202) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-102) · [LMX adapter: document.lm2:32465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32465)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_320991ecd1590978).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:102 (libdom: dom_html_object_element_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-102) · [LMX adapter: document.lm2:32465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32465)

- [`document\dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32125)

  **Call shape [`dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32125):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_align(input_object input_align)
  ```

  **Macro-generated implementation:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-191) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-33) · [LMX adapter: document.lm2:32118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32118)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_da5db566effda1d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:33 (libdom: dom_html_object_element_set_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-33) · [LMX adapter: document.lm2:32118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32118)

- [`document\dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L32136)

  **Call shape [`dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L32136):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_archive(input_object input_archive)
  ```

  **Macro-generated implementation:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-192) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-39) · [LMX adapter: document.lm2:32129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32129)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4fb71d98ea3ce46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:39 (libdom: dom_html_object_element_set_archive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-39) · [LMX adapter: document.lm2:32129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32129)

- [`document\dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32147)

  **Call shape [`dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32147):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_border(input_object input_border)
  ```

  **Macro-generated implementation:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-193) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-45) · [LMX adapter: document.lm2:32140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_92469c796b6ff96d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:45 (libdom: dom_html_object_element_set_border)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-45) · [LMX adapter: document.lm2:32140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32140)

- [`document\dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L32169)

  **Call shape [`dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L32169):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code(input_object input_code)
  ```

  **Macro-generated implementation:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-190) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32162)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7215c826d99e40b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:27 (libdom: dom_html_object_element_set_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32162)

- [`document\dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L32158)

  **Call shape [`dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L32158):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_base(input_object input_code_base)
  ```

  **Macro-generated implementation:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-194) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-51) · [LMX adapter: document.lm2:32151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32151)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47f2b12cf3e0f2c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:51 (libdom: dom_html_object_element_set_code_base)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-51) · [LMX adapter: document.lm2:32151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32151)

- [`document\dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L32180)

  **Call shape [`dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L32180):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_code_type(input_object input_code_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-195) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-57) · [LMX adapter: document.lm2:32173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32173)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8254ee7065b1c4ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:57 (libdom: dom_html_object_element_set_code_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-57) · [LMX adapter: document.lm2:32173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32173)

- [`document\dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L32191)

  **Call shape [`dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L32191):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_data(input_object input_data)
  ```

  **Macro-generated implementation:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-196) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-63) · [LMX adapter: document.lm2:32184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32184)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e40494dda87b8690).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:63 (libdom: dom_html_object_element_set_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-63) · [LMX adapter: document.lm2:32184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32184)

- [`document\dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L32113)

  **Call shape [`dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L32113):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_declare(input_ele input_declare)
  ```

  **C implementation:** [html_object_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-253)

  Source: [html_object_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-69) · [LMX adapter: document.lm2:32106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32106)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_977989ab3a244f45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:69 (libdom: dom_html_object_element_set_declare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-69) · [LMX adapter: document.lm2:32106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32106)

- [`document\dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32202)

  **Call shape [`dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32202):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_height(input_object input_height)
  ```

  **Macro-generated implementation:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-197) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-75) · [LMX adapter: document.lm2:32195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32195)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d66c1efe398f7950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:75 (libdom: dom_html_object_element_set_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-75) · [LMX adapter: document.lm2:32195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32195)

- [`document\dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L32484)

  **Call shape [`dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L32484):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_hspace(input_object input_hspace)
  ```

  **C implementation:** [html_object_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-211)

  Source: [html_object_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-111) · [LMX adapter: document.lm2:32477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32477)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d43ed3cfdb9b044).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:111 (libdom: dom_html_object_element_set_hspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-111) · [LMX adapter: document.lm2:32477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32477)

- [`document\dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32213)

  **Call shape [`dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32213):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_name(input_object input_name)
  ```

  **Macro-generated implementation:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-198) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-81) · [LMX adapter: document.lm2:32206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32206)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff4b325b906e02b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:81 (libdom: dom_html_object_element_set_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-81) · [LMX adapter: document.lm2:32206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32206)

- [`document\dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L32224)

  **Call shape [`dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L32224):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_standby(input_object input_standby)
  ```

  **Macro-generated implementation:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-199) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-87) · [LMX adapter: document.lm2:32217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32217)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f72ad3ccabdab38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:87 (libdom: dom_html_object_element_set_standby)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-87) · [LMX adapter: document.lm2:32217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32217)

- [`document\dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32495)

  **Call shape [`dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32495):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_tab_index(input_object input_tab_index)
  ```

  **C implementation:** [html_object_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-239)

  Source: [html_object_element.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-117) · [LMX adapter: document.lm2:32488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32488)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_46c8aed4972cfabc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:117 (libdom: dom_html_object_element_set_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-117) · [LMX adapter: document.lm2:32488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32488)

- [`document\dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32235)

  **Call shape [`dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32235):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_type(input_object input_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-200) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-93) · [LMX adapter: document.lm2:32228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32228)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_130cc9f7adec57be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:93 (libdom: dom_html_object_element_set_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-93) · [LMX adapter: document.lm2:32228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32228)

- [`document\dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L32246)

  **Call shape [`dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L32246):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_use_map(input_object input_use_map)
  ```

  **Macro-generated implementation:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-201) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-99) · [LMX adapter: document.lm2:32239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32239)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6cdd4867e13fad46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:99 (libdom: dom_html_object_element_set_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-99) · [LMX adapter: document.lm2:32239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32239)

- [`document\dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L32506)

  **Call shape [`dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L32506):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_vspace(input_object input_vspace)
  ```

  **C implementation:** [html_object_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-225)

  Source: [html_object_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-123) · [LMX adapter: document.lm2:32499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32499)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e894325f432c4106).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:123 (libdom: dom_html_object_element_set_vspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-123) · [LMX adapter: document.lm2:32499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32499)

- [`document\dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32257)

  **Call shape [`dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32257):**

  ```lm2
  document\dom\libdom\dom_html_object_element_set_width(input_object input_width)
  ```

  **Macro-generated implementation:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-202) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-105) · [LMX adapter: document.lm2:32250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32250)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_083c827596cc8a08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:105 (libdom: dom_html_object_element_set_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-105) · [LMX adapter: document.lm2:32250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32250)

- [`document\dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32971)

  **Call shape [`dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32971):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-186) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-17) · [LMX adapter: document.lm2:32964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32964)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_686bb1682e00f2a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32982)

  **Call shape [`dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32982):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_type(input_element input_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-187) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-23) · [LMX adapter: document.lm2:32975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32975)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5e9f4f3c793d490).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32949)

  **Call shape [`dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32949):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value(input_ele input_value)
  ```

  **Macro-generated implementation:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-188) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-29) · [LMX adapter: document.lm2:32942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32942)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff15db6b376d8f6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32960)

  **Call shape [`dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L32960):**

  ```lm2
  document\dom\libdom\dom_html_param_element_get_value_type(input_ele input_value_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-189) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-35) · [LMX adapter: document.lm2:32953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32953)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7bd58ba8e5fd4af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32937)

  **Call shape [`dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32937):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-186) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-20) · [LMX adapter: document.lm2:32930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32930)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1fa0071ee2ee6958).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32904)

  **Call shape [`dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32904):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-187) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-26) · [LMX adapter: document.lm2:32897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32897)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4a15f00f5a709c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32915)

  **Call shape [`dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32915):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value(input_ele input_value)
  ```

  **Macro-generated implementation:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-188) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-32) · [LMX adapter: document.lm2:32908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32908)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d0c4450e4a2e349).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32926)

  **Call shape [`dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L32926):**

  ```lm2
  document\dom\libdom\dom_html_param_element_set_value_type(input_ele input_value_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-189) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-38) · [LMX adapter: document.lm2:32919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32919)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_248a8758a30142cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
