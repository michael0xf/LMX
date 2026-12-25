# Links, images and embedded objects

Links, images and embedded objects — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

- [`document.dom\dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35674)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_anchor_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35674):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_blur(input_ele)
  ```

  <a id="worked-capi_899d4ab586609ca0"></a>
  **LMX example · `dom_html_anchor_element_blur`**

  Call `dom_html_anchor_element_blur` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_anchor_element_blur(ele)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_anchor_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-221)

  Source: [html_anchor_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-215) · [html_anchor_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-91) · [LMX adapter: document.lm2:35667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35667)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_899d4ab586609ca0).

  <a id="reading-method-capi_899d4ab586609ca0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35681)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_anchor_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35681):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_focus(input_ele)
  ```

  **C implementation:** [html_anchor_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-241)

  Source: [html_anchor_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-235) · [html_anchor_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-92) · [LMX adapter: document.lm2:35667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35667)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_747f18fe5a8e37c3).

  <a id="reading-method-capi_747f18fe5a8e37c3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27049)

  **Call shape [`dom_html_anchor_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27049):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_access_key(input_anchor input_access_key)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-188) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-19) · [LMX adapter: document.lm2:27042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27042)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c45c5ffdbfbd5c3).

  <a id="reading-method-capi_4c45c5ffdbfbd5c3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27060)

  **Call shape [`dom_html_anchor_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L27060):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_charset(input_anchor input_charset)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-189) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-25) · [LMX adapter: document.lm2:27053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27053)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4f1462c341834bd).

  <a id="reading-method-capi_f4f1462c341834bd"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27071)

  **Call shape [`dom_html_anchor_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27071):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_coords(input_anchor input_coords)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-190) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-31) · [LMX adapter: document.lm2:27064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27064)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_355d77c67ba554e9).

  <a id="reading-method-capi_355d77c67ba554e9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27082)

  **Call shape [`dom_html_anchor_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27082):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_href(input_anchor input_href)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-191) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-37) · [LMX adapter: document.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27075)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5459aca86bea2ad).

  <a id="reading-method-capi_c5459aca86bea2ad"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27093)

  **Call shape [`dom_html_anchor_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L27093):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_hreflang(input_anchor input_hreflang)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-192) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-43) · [LMX adapter: document.lm2:27086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27086)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e8fb38519187c830).

  <a id="reading-method-capi_e8fb38519187c830"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27104)

  **Call shape [`dom_html_anchor_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27104):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_name(input_anchor input_name)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-193) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-49) · [LMX adapter: document.lm2:27097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27097)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f9d651d32e5c2ff3).

  <a id="reading-method-capi_f9d651d32e5c2ff3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27115)

  **Call shape [`dom_html_anchor_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L27115):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_rel(input_anchor input_rel)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-194) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-55) · [LMX adapter: document.lm2:27108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27108)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1a2c6b1c8d41201).

  <a id="reading-method-capi_b1a2c6b1c8d41201"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27126)

  **Call shape [`dom_html_anchor_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L27126):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_rev(input_anchor input_rev)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-195) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-61) · [LMX adapter: document.lm2:27119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27119)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa9f4a74b0488dd0).

  <a id="reading-method-capi_fa9f4a74b0488dd0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27137)

  **Call shape [`dom_html_anchor_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27137):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_shape(input_anchor input_shape)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-196) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-67) · [LMX adapter: document.lm2:27130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27130)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b89147f3a5392be).

  <a id="reading-method-capi_4b89147f3a5392be"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27037)

  **Call shape [`dom_html_anchor_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27037):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_tab_index(input_anchor input_tab_index)
  ```

  **C implementation:** [html_anchor_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-200)

  Source: [html_anchor_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-85) · [LMX adapter: document.lm2:27030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27030)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0eb7a4ce7d8640eb).

  <a id="reading-method-capi_0eb7a4ce7d8640eb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27148)

  **Call shape [`dom_html_anchor_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27148):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_target(input_anchor input_target)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-197) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-73) · [LMX adapter: document.lm2:27141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27141)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd0115015592ee57).

  <a id="reading-method-capi_cd0115015592ee57"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L27159)

  **Call shape [`dom_html_anchor_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L27159):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_get_type(input_anchor input_type)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-198) · [macro body: html_anchor_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-151)

  Source: [html_anchor_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-79) · [LMX adapter: document.lm2:27152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27152)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b2bc7b3ae7efa669).

  <a id="reading-method-capi_b2bc7b3ae7efa669"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L26915)

  **Call shape [`dom_html_anchor_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L26915):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_access_key(input_anchor input_access_key)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-188) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-22) · [LMX adapter: document.lm2:26908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26908)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_277659759e5e58ca).

  <a id="reading-method-capi_277659759e5e58ca"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L26926)

  **Call shape [`dom_html_anchor_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L26926):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_charset(input_anchor input_charset)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-189) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-28) · [LMX adapter: document.lm2:26919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26919)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12a9a37f24897d22).

  <a id="reading-method-capi_12a9a37f24897d22"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L26937)

  **Call shape [`dom_html_anchor_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L26937):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_coords(input_anchor input_coords)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-190) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-34) · [LMX adapter: document.lm2:26930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26930)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_459926aefd8fd8f8).

  <a id="reading-method-capi_459926aefd8fd8f8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L26948)

  **Call shape [`dom_html_anchor_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L26948):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_href(input_anchor input_href)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-191) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-40) · [LMX adapter: document.lm2:26941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26941)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a541bb40c3b0806a).

  <a id="reading-method-capi_a541bb40c3b0806a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L26959)

  **Call shape [`dom_html_anchor_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L26959):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_hreflang(input_anchor input_hreflang)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-192) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-46) · [LMX adapter: document.lm2:26952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26952)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1686f7517785dcae).

  <a id="reading-method-capi_1686f7517785dcae"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L26970)

  **Call shape [`dom_html_anchor_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L26970):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_name(input_anchor input_name)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-193) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-52) · [LMX adapter: document.lm2:26963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26963)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28b9cc11300b2b2f).

  <a id="reading-method-capi_28b9cc11300b2b2f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L26981)

  **Call shape [`dom_html_anchor_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L26981):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_rel(input_anchor input_rel)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-194) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-58) · [LMX adapter: document.lm2:26974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26974)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb1031319d69cb53).

  <a id="reading-method-capi_cb1031319d69cb53"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L26992)

  **Call shape [`dom_html_anchor_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L26992):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_rev(input_anchor input_rev)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-195) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-64) · [LMX adapter: document.lm2:26985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26985)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_345bf7461453cf5d).

  <a id="reading-method-capi_345bf7461453cf5d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27003)

  **Call shape [`dom_html_anchor_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27003):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_shape(input_anchor input_shape)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-196) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-70) · [LMX adapter: document.lm2:26996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26996)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1957f6786cf5ce22).

  <a id="reading-method-capi_1957f6786cf5ce22"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27171)

  **Call shape [`dom_html_anchor_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27171):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_tab_index(input_anchor input_tab_index)
  ```

  **C implementation:** [html_anchor_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-207)

  Source: [html_anchor_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-88) · [LMX adapter: document.lm2:27164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4ec0da3f1e2196a2).

  <a id="reading-method-capi_4ec0da3f1e2196a2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27014)

  **Call shape [`dom_html_anchor_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27014):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_target(input_anchor input_target)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-197) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-76) · [LMX adapter: document.lm2:27007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27007)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c2440feae9c2cfa).

  <a id="reading-method-capi_9c2440feae9c2cfa"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27025)

  **Call shape [`dom_html_anchor_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L27025):**

  ```lm2
  document.dom\libdom\dom_html_anchor_element_set_type(input_anchor input_type)
  ```

  **Macro-generated implementation:** [html_anchor_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-198) · [macro body: html_anchor_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_anchor_element.c&lang=en#line-168)

  Source: [html_anchor_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_anchor_element.h&lang=en#line-82) · [LMX adapter: document.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27018)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fec46ff5595e952e).

  <a id="reading-method-capi_fec46ff5595e952e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27538)

  **Call shape [`dom_html_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27538):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_access_key(input_area input_access_key)
  ```

  **Macro-generated implementation:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-243) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-21) · [LMX adapter: document.lm2:27531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27531)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_525c3b81f1460a7a).

  <a id="reading-method-capi_525c3b81f1460a7a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27549)

  **Call shape [`dom_html_area_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27549):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_alt(input_area input_alt)
  ```

  **Macro-generated implementation:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-244) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-27) · [LMX adapter: document.lm2:27542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27542)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e254de453bfd0fc4).

  <a id="reading-method-capi_e254de453bfd0fc4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27560)

  **Call shape [`dom_html_area_element_get_coords`](../../docs/core_catalog/bindings/document.lm2#L27560):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_coords(input_area input_coords)
  ```

  **Macro-generated implementation:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-245) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-33) · [LMX adapter: document.lm2:27553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27553)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c3c2bd8055644647).

  <a id="reading-method-capi_c3c2bd8055644647"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27571)

  **Call shape [`dom_html_area_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27571):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_href(input_area input_href)
  ```

  **Macro-generated implementation:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-246) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-39) · [LMX adapter: document.lm2:27564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27564)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e90d15f423aed1a3).

  <a id="reading-method-capi_e90d15f423aed1a3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L27526)

  Get the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_get_no_href`](../../docs/core_catalog/bindings/document.lm2#L27526):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_no_href(input_ele input_no_href)
  ```

  **C implementation:** [html_area_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-94)

  Source: [html_area_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-87) · [html_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-45) · [LMX adapter: document.lm2:27517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27517)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_68a6dc2cd760a53b).

  <a id="reading-method-capi_68a6dc2cd760a53b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27582)

  **Call shape [`dom_html_area_element_get_shape`](../../docs/core_catalog/bindings/document.lm2#L27582):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_shape(input_area input_shape)
  ```

  **Macro-generated implementation:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-247) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-51) · [LMX adapter: document.lm2:27575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27575)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7fabd8da10472cc).

  <a id="reading-method-capi_f7fabd8da10472cc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27512)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27512):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_tab_index(input_area input_tab_index)
  ```

  **C implementation:** [html_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-122)

  Source: [html_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-115) · [html_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-57) · [LMX adapter: document.lm2:27503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27503)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_769a1e7e35b3fcea).

  <a id="reading-method-capi_769a1e7e35b3fcea"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27593)

  **Call shape [`dom_html_area_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27593):**

  ```lm2
  document.dom\libdom\dom_html_area_element_get_target(input_area input_target)
  ```

  **Macro-generated implementation:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-248) · [macro body: html_area_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-206)

  Source: [html_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-63) · [LMX adapter: document.lm2:27586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27586)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_145165345fde7088).

  <a id="reading-method-capi_145165345fde7088"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27443)

  **Call shape [`dom_html_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27443):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_access_key(input_area input_access_key)
  ```

  **Macro-generated implementation:** [html_area_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-243) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-24) · [LMX adapter: document.lm2:27436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27436)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d8f79ee46a59a07).

  <a id="reading-method-capi_4d8f79ee46a59a07"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27454)

  **Call shape [`dom_html_area_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27454):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_alt(input_area input_alt)
  ```

  **Macro-generated implementation:** [html_area_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-244) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-30) · [LMX adapter: document.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27447)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_65cc76a2bd0be029).

  <a id="reading-method-capi_65cc76a2bd0be029"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27465)

  **Call shape [`dom_html_area_element_set_coords`](../../docs/core_catalog/bindings/document.lm2#L27465):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_coords(input_area input_coords)
  ```

  **Macro-generated implementation:** [html_area_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-245) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-36) · [LMX adapter: document.lm2:27458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27458)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_10e8b9baecd7fbe0).

  <a id="reading-method-capi_10e8b9baecd7fbe0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27476)

  **Call shape [`dom_html_area_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27476):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_href(input_area input_href)
  ```

  **Macro-generated implementation:** [html_area_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-246) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-42) · [LMX adapter: document.lm2:27469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27469)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e7b31164993952b).

  <a id="reading-method-capi_8e7b31164993952b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L27431)

  Set the no_href property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_set_no_href`](../../docs/core_catalog/bindings/document.lm2#L27431):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_no_href(input_ele input_no_href)
  ```

  **C implementation:** [html_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-108)

  Source: [html_area_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-101) · [html_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-48) · [LMX adapter: document.lm2:27422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27422)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_757fb3bdfb587d7f).

  <a id="reading-method-capi_757fb3bdfb587d7f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27487)

  **Call shape [`dom_html_area_element_set_shape`](../../docs/core_catalog/bindings/document.lm2#L27487):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_shape(input_area input_shape)
  ```

  **Macro-generated implementation:** [html_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-247) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-54) · [LMX adapter: document.lm2:27480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27480)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6f4603bf387b11d).

  <a id="reading-method-capi_d6f4603bf387b11d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27607)

  Set the tab_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27607):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_tab_index(input_area input_tab_index)
  ```

  **C implementation:** [html_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-136)

  Source: [html_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-129) · [html_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-60) · [LMX adapter: document.lm2:27598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27598)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9623214bc527cb72).

  <a id="reading-method-capi_9623214bc527cb72"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27498)

  **Call shape [`dom_html_area_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27498):**

  ```lm2
  document.dom\libdom\dom_html_area_element_set_target(input_area input_target)
  ```

  **Macro-generated implementation:** [html_area_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-248) · [macro body: html_area_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_area_element.c&lang=en#line-223)

  Source: [html_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_area_element.h&lang=en#line-66) · [LMX adapter: document.lm2:27491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27491)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19e3504ee22a92d6).

  <a id="reading-method-capi_19e3504ee22a92d6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L30212)

  **Call shape [`dom_html_link_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L30212):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-214) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30205)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ceb51e58f3a0c9b8).

  <a id="reading-method-capi_ceb51e58f3a0c9b8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30200)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_link_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30200):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_link_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-95)

  Source: [html_link_element.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-88) · [html_link_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-17) · [LMX adapter: document.lm2:30191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30191)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7da1ed8c9cd5c8e6).

  <a id="reading-method-capi_7da1ed8c9cd5c8e6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L30223)

  **Call shape [`dom_html_link_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L30223):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_href(input_ele input_href)
  ```

  **Macro-generated implementation:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-215) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-29) · [LMX adapter: document.lm2:30216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30216)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a5d5be5f32e7f01).

  <a id="reading-method-capi_2a5d5be5f32e7f01"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30234)

  **Call shape [`dom_html_link_element_get_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30234):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_hreflang(input_ele input_hreflang)
  ```

  **Macro-generated implementation:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-216) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-35) · [LMX adapter: document.lm2:30227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30227)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52919d4f14701941).

  <a id="reading-method-capi_52919d4f14701941"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L30245)

  **Call shape [`dom_html_link_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L30245):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-217) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-41) · [LMX adapter: document.lm2:30238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30238)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aefe105bb496c3de).

  <a id="reading-method-capi_aefe105bb496c3de"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L30256)

  **Call shape [`dom_html_link_element_get_rel`](../../docs/core_catalog/bindings/document.lm2#L30256):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_rel(input_ele input_rel)
  ```

  **Macro-generated implementation:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-218) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-47) · [LMX adapter: document.lm2:30249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30249)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f480c82c7595279).

  <a id="reading-method-capi_5f480c82c7595279"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L30267)

  **Call shape [`dom_html_link_element_get_rev`](../../docs/core_catalog/bindings/document.lm2#L30267):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_rev(input_ele input_rev)
  ```

  **Macro-generated implementation:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-219) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-53) · [LMX adapter: document.lm2:30260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30260)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_75dbc5adb35feaef).

  <a id="reading-method-capi_75dbc5adb35feaef"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L30278)

  **Call shape [`dom_html_link_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L30278):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-220) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-59) · [LMX adapter: document.lm2:30271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30271)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c7125f17f4940eab).

  <a id="reading-method-capi_c7125f17f4940eab"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30289)

  **Call shape [`dom_html_link_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30289):**

  ```lm2
  document.dom\libdom\dom_html_link_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-221) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-65) · [LMX adapter: document.lm2:30282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30282)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4a1ce7a8f921027d).

  <a id="reading-method-capi_4a1ce7a8f921027d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30109)

  **Call shape [`dom_html_link_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L30109):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_link_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-214) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30102)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_abf16f58a7222a2f).

  <a id="reading-method-capi_abf16f58a7222a2f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30097)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_link_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30097):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_link_element.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-109)

  Source: [html_link_element.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-102) · [html_link_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30088)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a255db1e79acb2).

  <a id="reading-method-capi_38a255db1e79acb2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30120)

  **Call shape [`dom_html_link_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L30120):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_href(input_ele input_href)
  ```

  **Macro-generated implementation:** [html_link_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-215) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-32) · [LMX adapter: document.lm2:30113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30113)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38a94e49a11de336).

  <a id="reading-method-capi_38a94e49a11de336"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30131)

  **Call shape [`dom_html_link_element_set_hreflang`](../../docs/core_catalog/bindings/document.lm2#L30131):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_hreflang(input_ele input_hreflang)
  ```

  **Macro-generated implementation:** [html_link_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-216) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-38) · [LMX adapter: document.lm2:30124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30124)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_96ad213cb6e9453a).

  <a id="reading-method-capi_96ad213cb6e9453a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L30142)

  **Call shape [`dom_html_link_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L30142):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_link_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-217) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-44) · [LMX adapter: document.lm2:30135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30135)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1cd2519116c12fe).

  <a id="reading-method-capi_f1cd2519116c12fe"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L30153)

  **Call shape [`dom_html_link_element_set_rel`](../../docs/core_catalog/bindings/document.lm2#L30153):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_rel(input_ele input_rel)
  ```

  **Macro-generated implementation:** [html_link_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-218) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-50) · [LMX adapter: document.lm2:30146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30146)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9eb0e54bab615c21).

  <a id="reading-method-capi_9eb0e54bab615c21"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L30164)

  **Call shape [`dom_html_link_element_set_rev`](../../docs/core_catalog/bindings/document.lm2#L30164):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_rev(input_ele input_rev)
  ```

  **Macro-generated implementation:** [html_link_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-219) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-56) · [LMX adapter: document.lm2:30157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30157)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a32e0766f7960cad).

  <a id="reading-method-capi_a32e0766f7960cad"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L30175)

  **Call shape [`dom_html_link_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L30175):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_link_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-220) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-62) · [LMX adapter: document.lm2:30168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30168)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23b282b9bf008455).

  <a id="reading-method-capi_23b282b9bf008455"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30186)

  **Call shape [`dom_html_link_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30186):**

  ```lm2
  document.dom\libdom\dom_html_link_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_link_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-221) · [macro body: html_link_element.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_link_element.c&lang=en#line-179)

  Source: [html_link_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_link_element.h&lang=en#line-68) · [LMX adapter: document.lm2:30179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30179)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_244a6647ebe9ec62).

  <a id="reading-method-capi_244a6647ebe9ec62"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Images and image maps

| Arguments | Meaning and use |
| --- | --- |
| `image`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `src`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `alt`, `long_desc`, `areas` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document.dom\dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29406)

  **Call shape [`dom_html_image_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29406):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_align(input_image input_align)
  ```

  **Macro-generated implementation:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-189) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-26) · [LMX adapter: document.lm2:29399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29399)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e59ab68e8ad3d79).

  <a id="reading-method-capi_4e59ab68e8ad3d79"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29417)

  **Call shape [`dom_html_image_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29417):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_alt(input_image input_alt)
  ```

  **Macro-generated implementation:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-190) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-32) · [LMX adapter: document.lm2:29410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29410)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_270ae065e89b3a5f).

  <a id="reading-method-capi_270ae065e89b3a5f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L29428)

  **Call shape [`dom_html_image_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L29428):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_border(input_image input_border)
  ```

  **Macro-generated implementation:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-191) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-38) · [LMX adapter: document.lm2:29421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29421)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d67268888aa1406d).

  <a id="reading-method-capi_d67268888aa1406d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29347)

  **Call shape [`dom_html_image_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29347):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_height(input_image input_height)
  ```

  **C implementation:** [html_image_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-196)

  Source: [html_image_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-62) · [LMX adapter: document.lm2:29340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29340)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5dbd08a5802f8f0).

  <a id="reading-method-capi_c5dbd08a5802f8f0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L29358)

  **Call shape [`dom_html_image_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L29358):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_hspace(input_image input_hspace)
  ```

  **C implementation:** [html_image_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-210)

  Source: [html_image_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-68) · [LMX adapter: document.lm2:29351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29351)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70628f97947afbf0).

  <a id="reading-method-capi_70628f97947afbf0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L29394)

  Get the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_image_element_get_is_map`](../../docs/core_catalog/bindings/document.lm2#L29394):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_is_map(input_ele input_is_map)
  ```

  **C implementation:** [html_image_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-259)

  Source: [html_image_element.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-252) · [html_image_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-86) · [LMX adapter: document.lm2:29385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29385)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6bfc9964ffe6aa22).

  <a id="reading-method-capi_6bfc9964ffe6aa22"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29439)

  **Call shape [`dom_html_image_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29439):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_long_desc(input_image input_long_desc)
  ```

  **Macro-generated implementation:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-192) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-44) · [LMX adapter: document.lm2:29432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29432)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6a9bfbc1f91a6289).

  <a id="reading-method-capi_6a9bfbc1f91a6289"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29450)

  **Call shape [`dom_html_image_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29450):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_name(input_image input_name)
  ```

  **Macro-generated implementation:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-188) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1bcc6c8a1584e411).

  <a id="reading-method-capi_1bcc6c8a1584e411"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29461)

  **Call shape [`dom_html_image_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29461):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_src(input_image input_src)
  ```

  **Macro-generated implementation:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-193) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-50) · [LMX adapter: document.lm2:29454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29454)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fbd190f9ffd8440).

  <a id="reading-method-capi_7fbd190f9ffd8440"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29472)

  **Call shape [`dom_html_image_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29472):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_use_map(input_image input_use_map)
  ```

  **Macro-generated implementation:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-194) · [macro body: html_image_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-151)

  Source: [html_image_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-56) · [LMX adapter: document.lm2:29465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29465)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2356923ddb028de1).

  <a id="reading-method-capi_2356923ddb028de1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L29369)

  **Call shape [`dom_html_image_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L29369):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_vspace(input_image input_vspace)
  ```

  **C implementation:** [html_image_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-224)

  Source: [html_image_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-74) · [LMX adapter: document.lm2:29362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29362)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_657f2fa93ffc765c).

  <a id="reading-method-capi_657f2fa93ffc765c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29380)

  **Call shape [`dom_html_image_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29380):**

  ```lm2
  document.dom\libdom\dom_html_image_element_get_width(input_image input_width)
  ```

  <a id="worked-capi_3b29c50e550657ae"></a>
  **LMX example · `dom_html_image_element_get_width`**

  Call `dom_html_image_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_image_element_get_width(image width)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_image_element.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-238)

  Source: [html_image_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-80) · [LMX adapter: document.lm2:29373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29373)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3b29c50e550657ae).

  <a id="reading-method-capi_3b29c50e550657ae"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29269)

  **Call shape [`dom_html_image_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29269):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_align(input_image input_align)
  ```

  **Macro-generated implementation:** [html_image_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-189) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-29) · [LMX adapter: document.lm2:29262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29262)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e829e32044e877d7).

  <a id="reading-method-capi_e829e32044e877d7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29280)

  **Call shape [`dom_html_image_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29280):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_alt(input_image input_alt)
  ```

  **Macro-generated implementation:** [html_image_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-190) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-35) · [LMX adapter: document.lm2:29273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29273)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_873a69dfdc8a3147).

  <a id="reading-method-capi_873a69dfdc8a3147"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L29291)

  **Call shape [`dom_html_image_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L29291):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_border(input_image input_border)
  ```

  **Macro-generated implementation:** [html_image_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-191) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-41) · [LMX adapter: document.lm2:29284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29284)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c35775acd8e41df).

  <a id="reading-method-capi_4c35775acd8e41df"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29210)

  **Call shape [`dom_html_image_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29210):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_height(input_image input_height)
  ```

  **C implementation:** [html_image_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-203)

  Source: [html_image_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-65) · [LMX adapter: document.lm2:29203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6271f66bb712f65f).

  <a id="reading-method-capi_6271f66bb712f65f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L29221)

  **Call shape [`dom_html_image_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L29221):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_hspace(input_image input_hspace)
  ```

  **C implementation:** [html_image_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-217)

  Source: [html_image_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-71) · [LMX adapter: document.lm2:29214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29214)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f17c7e3146e84d0).

  <a id="reading-method-capi_5f17c7e3146e84d0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L29257)

  Set the is_map property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_image_element_set_is_map`](../../docs/core_catalog/bindings/document.lm2#L29257):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_is_map(input_ele input_is_map)
  ```

  **C implementation:** [html_image_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-273)

  Source: [html_image_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-266) · [html_image_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-89) · [LMX adapter: document.lm2:29248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29248)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49c47008ed6c8ad9).

  <a id="reading-method-capi_49c47008ed6c8ad9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29302)

  **Call shape [`dom_html_image_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29302):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_long_desc(input_image input_long_desc)
  ```

  **Macro-generated implementation:** [html_image_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-192) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-47) · [LMX adapter: document.lm2:29295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29295)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_44fe7d51fb490555).

  <a id="reading-method-capi_44fe7d51fb490555"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29313)

  **Call shape [`dom_html_image_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29313):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_name(input_image input_name)
  ```

  **Macro-generated implementation:** [html_image_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-188) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-23) · [LMX adapter: document.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52d897eb37042889).

  <a id="reading-method-capi_52d897eb37042889"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29324)

  **Call shape [`dom_html_image_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29324):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_src(input_image input_src)
  ```

  **Macro-generated implementation:** [html_image_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-193) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-53) · [LMX adapter: document.lm2:29317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29317)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c360c6e7ccb9466).

  <a id="reading-method-capi_0c360c6e7ccb9466"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29335)

  **Call shape [`dom_html_image_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29335):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_use_map(input_image input_use_map)
  ```

  **Macro-generated implementation:** [html_image_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-194) · [macro body: html_image_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-168)

  Source: [html_image_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-59) · [LMX adapter: document.lm2:29328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29328)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ba920c62b60384cb).

  <a id="reading-method-capi_ba920c62b60384cb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L29232)

  **Call shape [`dom_html_image_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L29232):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_vspace(input_image input_vspace)
  ```

  **C implementation:** [html_image_element.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-231)

  Source: [html_image_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-77) · [LMX adapter: document.lm2:29225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29225)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9fac7d69d80931e).

  <a id="reading-method-capi_b9fac7d69d80931e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29243)

  **Call shape [`dom_html_image_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29243):**

  ```lm2
  document.dom\libdom\dom_html_image_element_set_width(input_image input_width)
  ```

  **C implementation:** [html_image_element.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_image_element.c&lang=en#line-245)

  Source: [html_image_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_image_element.h&lang=en#line-83) · [LMX adapter: document.lm2:29236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29236)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf01553d280e449b).

  <a id="reading-method-capi_bf01553d280e449b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L30315)

  Get the areas property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_map_element_get_areas`](../../docs/core_catalog/bindings/document.lm2#L30315):**

  ```lm2
  document.dom\libdom\dom_html_map_element_get_areas(input_ele input_areas)
  ```

  **C implementation:** [html_map_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-213)

  Source: [html_map_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-205) · [html_map_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=en#line-25) · [LMX adapter: document.lm2:30306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d0798b1968b3f98f).

  <a id="reading-method-capi_d0798b1968b3f98f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30327)

  **Call shape [`dom_html_map_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30327):**

  ```lm2
  document.dom\libdom\dom_html_map_element_get_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-190) · [macro body: html_map_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-153)

  Source: [html_map_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=en#line-19) · [LMX adapter: document.lm2:30320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30320)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6af88a98190ca9c8).

  <a id="reading-method-capi_6af88a98190ca9c8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30301)

  **Call shape [`dom_html_map_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30301):**

  ```lm2
  document.dom\libdom\dom_html_map_element_set_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_map_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-190) · [macro body: html_map_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_map_element.c&lang=en#line-170)

  Source: [html_map_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_map_element.h&lang=en#line-22) · [LMX adapter: document.lm2:30294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30294)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cea96c66c5894016).

  <a id="reading-method-capi_cea96c66c5894016"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Frames

| Arguments | Meaning and use |
| --- | --- |
| `element`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `src`, `name` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `margin_width`, `margin_height`, `frame_border`, `scrolling`, `width`, `height`, `align` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `long_desc`, `no_resize`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document.dom\dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L28714)

  **Call shape [`dom_html_frame_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L28714):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_content_document(input_ele input_content_document)
  ```

  **C implementation:** [html_frame_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-223)

  Source: [html_frame_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-66) · [LMX adapter: document.lm2:28706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28706) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:28706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28706)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95730103e6e00902).

  <a id="reading-method-capi_95730103e6e00902"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28737)

  **Call shape [`dom_html_frame_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28737):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-218) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-18) · [LMX adapter: document.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28730)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9531d9e1230ee56f).

  <a id="reading-method-capi_9531d9e1230ee56f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28726)

  **Call shape [`dom_html_frame_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28726):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-215) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-27) · [LMX adapter: document.lm2:28719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28719)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1450ffecbc2dadf2).

  <a id="reading-method-capi_1450ffecbc2dadf2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28748)

  **Call shape [`dom_html_frame_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28748):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-220) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-30) · [LMX adapter: document.lm2:28741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28741)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4b79445e6feb6b7).

  <a id="reading-method-capi_f4b79445e6feb6b7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28759)

  **Call shape [`dom_html_frame_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28759):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-219) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-36) · [LMX adapter: document.lm2:28752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28752)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9b2558f25b1e4077).

  <a id="reading-method-capi_9b2558f25b1e4077"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28770)

  **Call shape [`dom_html_frame_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28770):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-216) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-42) · [LMX adapter: document.lm2:28763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28763)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cab28fb174e148d6).

  <a id="reading-method-capi_cab28fb174e148d6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28701)

  Get the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_frame_element_get_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28701):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_no_resize(input_ele input_no_resize)
  ```

  **C implementation:** [html_frame_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-94)

  Source: [html_frame_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-87) · [html_frame_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-63) · [LMX adapter: document.lm2:28692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28692)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24cebd5d3228323e).

  <a id="reading-method-capi_24cebd5d3228323e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28781)

  **Call shape [`dom_html_frame_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28781):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-221) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-48) · [LMX adapter: document.lm2:28774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f78c74dc371f36d4).

  <a id="reading-method-capi_f78c74dc371f36d4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L28792)

  **Call shape [`dom_html_frame_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L28792):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_get_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-217) · [macro body: html_frame_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-178)

  Source: [html_frame_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-54) · [LMX adapter: document.lm2:28785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28785)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7672d615ad4cd300).

  <a id="reading-method-capi_7672d615ad4cd300"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28632)

  **Call shape [`dom_html_frame_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28632):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_frame_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-218) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-21) · [LMX adapter: document.lm2:28625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28625)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_72886db98b1e9540).

  <a id="reading-method-capi_72886db98b1e9540"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28621)

  **Call shape [`dom_html_frame_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28621):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_frame_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-215) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-24) · [LMX adapter: document.lm2:28614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28614)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5050c28d6db130b).

  <a id="reading-method-capi_a5050c28d6db130b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28643)

  **Call shape [`dom_html_frame_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L28643):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_frame_element.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-220) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-33) · [LMX adapter: document.lm2:28636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28636)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5deb98598541e078).

  <a id="reading-method-capi_5deb98598541e078"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28654)

  **Call shape [`dom_html_frame_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L28654):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_frame_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-219) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-39) · [LMX adapter: document.lm2:28647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28647)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b4d6d1af58a17167).

  <a id="reading-method-capi_b4d6d1af58a17167"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28665)

  **Call shape [`dom_html_frame_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28665):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_frame_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-216) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-45) · [LMX adapter: document.lm2:28658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28658)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0de56843edd022b).

  <a id="reading-method-capi_b0de56843edd022b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28609)

  Set the no_resize property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_frame_element_set_no_resize`](../../docs/core_catalog/bindings/document.lm2#L28609):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_no_resize(input_ele input_no_resize)
  ```

  <a id="worked-capi_7125bfbb82eca3ff"></a>
  **LMX example · `dom_html_frame_element_set_no_resize`**

  Call `dom_html_frame_element_set_no_resize` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_frame_element_set_no_resize(ele no_resize)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_frame_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-108)

  Source: [html_frame_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-101) · [html_frame_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-60) · [LMX adapter: document.lm2:28600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28600)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7125bfbb82eca3ff).

  <a id="reading-method-capi_7125bfbb82eca3ff"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28676)

  **Call shape [`dom_html_frame_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L28676):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_frame_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-221) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-51) · [LMX adapter: document.lm2:28669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28669)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9392a28ee25c092a).

  <a id="reading-method-capi_9392a28ee25c092a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L28687)

  **Call shape [`dom_html_frame_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L28687):**

  ```lm2
  document.dom\libdom\dom_html_frame_element_set_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_frame_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-217) · [macro body: html_frame_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frame_element.c&lang=en#line-195)

  Source: [html_frame_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frame_element.h&lang=en#line-57) · [LMX adapter: document.lm2:28680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28680)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b1c353ac0edb6c9c).

  <a id="reading-method-capi_b1c353ac0edb6c9c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L28830)

  **Call shape [`dom_html_frame_set_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L28830):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_get_cols(input_ele input_cols)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-188) · [macro body: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-150)

  Source: [html_frameset_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-26) · [LMX adapter: document.lm2:28822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28822)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60dbdcf2520fa3b3).

  <a id="reading-method-capi_60dbdcf2520fa3b3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L28842)

  **Call shape [`dom_html_frame_set_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L28842):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_get_rows(input_element input_rows)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-187) · [macro body: html_frameset_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-150)

  Source: [html_frameset_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28834)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11dbe57f0d2cd84b).

  <a id="reading-method-capi_11dbe57f0d2cd84b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L28805)

  **Call shape [`dom_html_frame_set_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L28805):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_set_cols(input_ele input_cols)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-188) · [macro body: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-167)

  Source: [html_frameset_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-23) · [LMX adapter: document.lm2:28797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28797)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50adab5fbbfd110c).

  <a id="reading-method-capi_50adab5fbbfd110c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L28817)

  **Call shape [`dom_html_frame_set_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L28817):**

  ```lm2
  document.dom\libdom\dom_html_frame_set_element_set_rows(input_element input_rows)
  ```

  **Macro-generated implementation:** [html_frameset_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-187) · [macro body: html_frameset_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_frameset_element.c&lang=en#line-167)

  Source: [html_frameset_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_frameset_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28809)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9545585bb9ffce9a).

  <a id="reading-method-capi_9545585bb9ffce9a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29110)

  **Call shape [`dom_html_iframe_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29110):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-188) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-24) · [LMX adapter: document.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29103)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50cee3c4d4c2950b).

  <a id="reading-method-capi_50cee3c4d4c2950b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29087)

  Get the content_document property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_iframe_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L29087):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_content_document(input_ele input_content_document)
  ```

  **C implementation:** [html_iframe_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-206)

  Source: [html_iframe_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-199) · [html_iframe_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-78) · [LMX adapter: document.lm2:29078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29078)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9d2dc7bfb2ea65d).

  <a id="reading-method-capi_e9d2dc7bfb2ea65d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29121)

  **Call shape [`dom_html_iframe_element_get_frame_border`](../../docs/core_catalog/bindings/document.lm2#L29121):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-194) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-18) · [LMX adapter: document.lm2:29114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29114)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_93d4605cb708bae3).

  <a id="reading-method-capi_93d4605cb708bae3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29132)

  **Call shape [`dom_html_iframe_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29132):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_height(input_element input_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-196) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-66) · [LMX adapter: document.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29125)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1447aa2fc6f5762b).

  <a id="reading-method-capi_1447aa2fc6f5762b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29099)

  **Call shape [`dom_html_iframe_element_get_long_desc`](../../docs/core_catalog/bindings/document.lm2#L29099):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-187) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-33) · [LMX adapter: document.lm2:29092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29092)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_810188a857e656bb).

  <a id="reading-method-capi_810188a857e656bb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29143)

  **Call shape [`dom_html_iframe_element_get_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29143):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-192) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-36) · [LMX adapter: document.lm2:29136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29136)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bd33570d632c5bb7).

  <a id="reading-method-capi_bd33570d632c5bb7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29154)

  **Call shape [`dom_html_iframe_element_get_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29154):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-191) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-42) · [LMX adapter: document.lm2:29147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29147)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4ad5a8355bccb5f).

  <a id="reading-method-capi_e4ad5a8355bccb5f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29165)

  **Call shape [`dom_html_iframe_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29165):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-189) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-48) · [LMX adapter: document.lm2:29158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29158)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb5a418e38a6c4dc).

  <a id="reading-method-capi_bb5a418e38a6c4dc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29176)

  **Call shape [`dom_html_iframe_element_get_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29176):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-193) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-54) · [LMX adapter: document.lm2:29169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29169)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_88e8cb1cd59e35c6).

  <a id="reading-method-capi_88e8cb1cd59e35c6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29187)

  **Call shape [`dom_html_iframe_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29187):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-190) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-60) · [LMX adapter: document.lm2:29180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29180)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_048b0649a5b819b4).

  <a id="reading-method-capi_048b0649a5b819b4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29198)

  **Call shape [`dom_html_iframe_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29198):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_get_width(input_element input_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-195) · [macro body: html_iframe_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-150)

  Source: [html_iframe_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-72) · [LMX adapter: document.lm2:29191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29191)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c05700b3c33bb5db).

  <a id="reading-method-capi_c05700b3c33bb5db"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28985)

  **Call shape [`dom_html_iframe_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28985):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-188) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-27) · [LMX adapter: document.lm2:28978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28978)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a6359f6226d10801).

  <a id="reading-method-capi_a6359f6226d10801"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28996)

  **Call shape [`dom_html_iframe_element_set_frame_border`](../../docs/core_catalog/bindings/document.lm2#L28996):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_frame_border(input_element input_frame_border)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-194) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-21) · [LMX adapter: document.lm2:28989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28989)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a1feda9872e30cb5).

  <a id="reading-method-capi_a1feda9872e30cb5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29007)

  **Call shape [`dom_html_iframe_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29007):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_height(input_element input_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-196) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-69) · [LMX adapter: document.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29000)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28f2d2b90243a398).

  <a id="reading-method-capi_28f2d2b90243a398"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28974)

  **Call shape [`dom_html_iframe_element_set_long_desc`](../../docs/core_catalog/bindings/document.lm2#L28974):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_long_desc(input_ele input_long_desc)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-187) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-30) · [LMX adapter: document.lm2:28967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28967)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fe3c955b486c20e4).

  <a id="reading-method-capi_fe3c955b486c20e4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29018)

  **Call shape [`dom_html_iframe_element_set_margin_height`](../../docs/core_catalog/bindings/document.lm2#L29018):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_margin_height(input_element input_margin_height)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-192) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-39) · [LMX adapter: document.lm2:29011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29011)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a5b74775b0491fe4).

  <a id="reading-method-capi_a5b74775b0491fe4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29029)

  **Call shape [`dom_html_iframe_element_set_margin_width`](../../docs/core_catalog/bindings/document.lm2#L29029):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_margin_width(input_element input_margin_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-191) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-45) · [LMX adapter: document.lm2:29022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29022)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_64a5e0daeb352054).

  <a id="reading-method-capi_64a5e0daeb352054"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29040)

  **Call shape [`dom_html_iframe_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29040):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-189) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-51) · [LMX adapter: document.lm2:29033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29033)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_87781663236e25e8).

  <a id="reading-method-capi_87781663236e25e8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29051)

  **Call shape [`dom_html_iframe_element_set_scrolling`](../../docs/core_catalog/bindings/document.lm2#L29051):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_scrolling(input_element input_scrolling)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-193) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-57) · [LMX adapter: document.lm2:29044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29044)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3c3201529f8a0d5).

  <a id="reading-method-capi_a3c3201529f8a0d5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29062)

  **Call shape [`dom_html_iframe_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29062):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_src(input_element input_src)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-190) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-63) · [LMX adapter: document.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29055)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70ef1e8a7c10e6b0).

  <a id="reading-method-capi_70ef1e8a7c10e6b0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29073)

  **Call shape [`dom_html_iframe_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29073):**

  ```lm2
  document.dom\libdom\dom_html_iframe_element_set_width(input_element input_width)
  ```

  **Macro-generated implementation:** [html_iframe_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-195) · [macro body: html_iframe_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_iframe_element.c&lang=en#line-167)

  Source: [html_iframe_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_iframe_element.h&lang=en#line-75) · [LMX adapter: document.lm2:29066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29066)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_027d2b6b63600135).

  <a id="reading-method-capi_027d2b6b63600135"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Embedded objects and parameters

| Arguments | Meaning and use |
| --- | --- |
| `object`, `applet`, `ele`, `doc`, `element` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `name`, `value`, `data` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `type`, `code`, `code_base`, `archive`, `data`, `use_map` | Resource address, navigation target or embedded-object settings. These values are read/written as DOM element properties. |
| `width`, `height`, `hspace`, `vspace`, `align`, `border` | Element dimensions, spacing and presentation; coords/shape defines a linked image-map area. |
| `col`, `alt`, `tab_index`, `content_document` | Accessibility and textual description, navigation/resize restrictions or the returned document/collection of embedded content. |

- [`document.dom\dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L27306)

  **Call shape [`dom_html_applet_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L27306):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_align(input_applet input_align)
  ```

  **Macro-generated implementation:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-188) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-18) · [LMX adapter: document.lm2:27299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27299)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e95fbe12f3290871).

  <a id="reading-method-capi_e95fbe12f3290871"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27317)

  **Call shape [`dom_html_applet_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L27317):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_alt(input_applet input_alt)
  ```

  **Macro-generated implementation:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-189) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-24) · [LMX adapter: document.lm2:27310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27310)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4277c81cb894bd6).

  <a id="reading-method-capi_e4277c81cb894bd6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L27328)

  **Call shape [`dom_html_applet_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L27328):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_archive(input_applet input_archive)
  ```

  **Macro-generated implementation:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-190) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-30) · [LMX adapter: document.lm2:27321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27321)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc25afaabdd380c9).

  <a id="reading-method-capi_bc25afaabdd380c9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L27350)

  **Call shape [`dom_html_applet_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L27350):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_code(input_applet input_code)
  ```

  **Macro-generated implementation:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-191) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-36) · [LMX adapter: document.lm2:27343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27343)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_26ec02615962639b).

  <a id="reading-method-capi_26ec02615962639b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L27339)

  **Call shape [`dom_html_applet_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L27339):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_code_base(input_applet input_code_base)
  ```

  **Macro-generated implementation:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-192) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-42) · [LMX adapter: document.lm2:27332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27332)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7a583943cfc63ab5).

  <a id="reading-method-capi_7a583943cfc63ab5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L27361)

  **Call shape [`dom_html_applet_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L27361):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_height(input_applet input_height)
  ```

  **Macro-generated implementation:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-193) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-48) · [LMX adapter: document.lm2:27354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27354)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_48f040743750322d).

  <a id="reading-method-capi_48f040743750322d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L27283)

  **Call shape [`dom_html_applet_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L27283):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_hspace(input_applet input_hspace)
  ```

  **C implementation:** [html_applet_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-198)

  Source: [html_applet_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-73) · [LMX adapter: document.lm2:27276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27276)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_585c9fdc5a49fa5b).

  <a id="reading-method-capi_585c9fdc5a49fa5b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27372)

  **Call shape [`dom_html_applet_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27372):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_name(input_applet input_name)
  ```

  **Macro-generated implementation:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-194) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-54) · [LMX adapter: document.lm2:27365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27365)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8614e609e670469f).

  <a id="reading-method-capi_8614e609e670469f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L27383)

  **Call shape [`dom_html_applet_element_get_object`](../../docs/core_catalog/bindings/document.lm2#L27383):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_object(input_applet input_object)
  ```

  **Macro-generated implementation:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-195) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-60) · [LMX adapter: document.lm2:27376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27376)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0bb63b174e980f5).

  <a id="reading-method-capi_b0bb63b174e980f5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L27294)

  **Call shape [`dom_html_applet_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L27294):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_vspace(input_applet input_vspace)
  ```

  **C implementation:** [html_applet_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-212)

  Source: [html_applet_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-79) · [LMX adapter: document.lm2:27287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27287)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67cb26c0d6c2de64).

  <a id="reading-method-capi_67cb26c0d6c2de64"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L27394)

  **Call shape [`dom_html_applet_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L27394):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_get_width(input_applet input_width)
  ```

  <a id="worked-capi_e1ad37c830d5739a"></a>
  **LMX example · `dom_html_applet_element_get_width`**

  Call `dom_html_applet_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_applet_element_get_width(applet width)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Macro-generated implementation:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-196) · [macro body: html_applet_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-151)

  Source: [html_applet_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-66) · [LMX adapter: document.lm2:27387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27387)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e1ad37c830d5739a).

  <a id="reading-method-capi_e1ad37c830d5739a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L27183)

  **Call shape [`dom_html_applet_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L27183):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_align(input_applet input_align)
  ```

  **Macro-generated implementation:** [html_applet_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-188) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-21) · [LMX adapter: document.lm2:27176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27176)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f8e447bcad59c5c8).

  <a id="reading-method-capi_f8e447bcad59c5c8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27194)

  **Call shape [`dom_html_applet_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L27194):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_alt(input_applet input_alt)
  ```

  **Macro-generated implementation:** [html_applet_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-189) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-27) · [LMX adapter: document.lm2:27187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27187)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e83b2d16d33e357a).

  <a id="reading-method-capi_e83b2d16d33e357a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L27205)

  **Call shape [`dom_html_applet_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L27205):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_archive(input_applet input_archive)
  ```

  **Macro-generated implementation:** [html_applet_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-190) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-33) · [LMX adapter: document.lm2:27198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27198)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_201b8602c517d595).

  <a id="reading-method-capi_201b8602c517d595"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L27227)

  **Call shape [`dom_html_applet_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L27227):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_code(input_applet input_code)
  ```

  **Macro-generated implementation:** [html_applet_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-191) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-39) · [LMX adapter: document.lm2:27220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27220)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c87a0c604cf82a3).

  <a id="reading-method-capi_1c87a0c604cf82a3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L27216)

  **Call shape [`dom_html_applet_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L27216):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_code_base(input_applet input_code_base)
  ```

  **Macro-generated implementation:** [html_applet_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-192) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-45) · [LMX adapter: document.lm2:27209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27209)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a14110a672df7ca7).

  <a id="reading-method-capi_a14110a672df7ca7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L27238)

  **Call shape [`dom_html_applet_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L27238):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_height(input_applet input_height)
  ```

  **Macro-generated implementation:** [html_applet_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-193) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-51) · [LMX adapter: document.lm2:27231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27231)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b1bbf46a58e38d2).

  <a id="reading-method-capi_0b1bbf46a58e38d2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L27406)

  **Call shape [`dom_html_applet_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L27406):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_hspace(input_applet input_hspace)
  ```

  **C implementation:** [html_applet_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-205)

  Source: [html_applet_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-76) · [LMX adapter: document.lm2:27399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27399)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e549f659607dadfc).

  <a id="reading-method-capi_e549f659607dadfc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27249)

  **Call shape [`dom_html_applet_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27249):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_name(input_applet input_name)
  ```

  **Macro-generated implementation:** [html_applet_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-194) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-57) · [LMX adapter: document.lm2:27242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27242)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c302ac4cb9e1a77b).

  <a id="reading-method-capi_c302ac4cb9e1a77b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L27260)

  **Call shape [`dom_html_applet_element_set_object`](../../docs/core_catalog/bindings/document.lm2#L27260):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_object(input_applet input_object)
  ```

  **Macro-generated implementation:** [html_applet_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-195) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-63) · [LMX adapter: document.lm2:27253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27253)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d448f128c2005fc).

  <a id="reading-method-capi_2d448f128c2005fc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L27417)

  **Call shape [`dom_html_applet_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L27417):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_vspace(input_applet input_vspace)
  ```

  **C implementation:** [html_applet_element.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-219)

  Source: [html_applet_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-82) · [LMX adapter: document.lm2:27410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27410)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7b45e36b30f1d71).

  <a id="reading-method-capi_f7b45e36b30f1d71"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L27271)

  **Call shape [`dom_html_applet_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L27271):**

  ```lm2
  document.dom\libdom\dom_html_applet_element_set_width(input_applet input_width)
  ```

  **Macro-generated implementation:** [html_applet_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-196) · [macro body: html_applet_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_applet_element.c&lang=en#line-168)

  Source: [html_applet_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_applet_element.h&lang=en#line-69) · [LMX adapter: document.lm2:27264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27264)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_033e9387b1a93a81).

  <a id="reading-method-capi_033e9387b1a93a81"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L28325)

  **Call shape [`dom_html_document_get_anchors`](../../docs/core_catalog/bindings/document.lm2#L28325):**

  ```lm2
  document.dom\libdom\dom_html_document_get_anchors(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-170) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  Source: [html_document.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-170) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d78ec3df0e4ddb0).

  <a id="reading-method-capi_3d78ec3df0e4ddb0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L28331)

  **Call shape [`dom_html_document_get_applets`](../../docs/core_catalog/bindings/document.lm2#L28331):**

  ```lm2
  document.dom\libdom\dom_html_document_get_applets(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-140) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  Source: [html_document.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-140) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b86a4433545359bb).

  <a id="reading-method-capi_b86a4433545359bb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L28343)

  **Call shape [`dom_html_document_get_images`](../../docs/core_catalog/bindings/document.lm2#L28343):**

  ```lm2
  document.dom\libdom\dom_html_document_get_images(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-130) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  Source: [html_document.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-130) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d54578bfff6911d).

  <a id="reading-method-capi_4d54578bfff6911d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30730)

  **Call shape [`dom_html_object_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30730):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_align(input_object input_align)
  ```

  **Macro-generated implementation:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-191) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-30) · [LMX adapter: document.lm2:30723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30723)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a2842094c11291b9).

  <a id="reading-method-capi_a2842094c11291b9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L30741)

  **Call shape [`dom_html_object_element_get_archive`](../../docs/core_catalog/bindings/document.lm2#L30741):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_archive(input_object input_archive)
  ```

  **Macro-generated implementation:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-192) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-36) · [LMX adapter: document.lm2:30734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30734)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13be4bffc367081e).

  <a id="reading-method-capi_13be4bffc367081e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30752)

  **Call shape [`dom_html_object_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L30752):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_border(input_object input_border)
  ```

  **Macro-generated implementation:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-193) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-42) · [LMX adapter: document.lm2:30745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30745)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_398c693a057404de).

  <a id="reading-method-capi_398c693a057404de"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L30774)

  **Call shape [`dom_html_object_element_get_code`](../../docs/core_catalog/bindings/document.lm2#L30774):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_code(input_object input_code)
  ```

  **Macro-generated implementation:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-190) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-24) · [LMX adapter: document.lm2:30767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30767)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55ede9614fdf5094).

  <a id="reading-method-capi_55ede9614fdf5094"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L30763)

  **Call shape [`dom_html_object_element_get_code_base`](../../docs/core_catalog/bindings/document.lm2#L30763):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_code_base(input_object input_code_base)
  ```

  **Macro-generated implementation:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-194) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-48) · [LMX adapter: document.lm2:30756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30756)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_16950719823a6fa2).

  <a id="reading-method-capi_16950719823a6fa2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L30785)

  **Call shape [`dom_html_object_element_get_code_type`](../../docs/core_catalog/bindings/document.lm2#L30785):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_code_type(input_object input_code_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-195) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-54) · [LMX adapter: document.lm2:30778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30778)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_17f4bd675617e476).

  <a id="reading-method-capi_17f4bd675617e476"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30706)

  **Call shape [`dom_html_object_element_get_content_document`](../../docs/core_catalog/bindings/document.lm2#L30706):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_content_document(input_object input_content_document)
  ```

  **C implementation:** [html_object_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-286)

  Source: [html_object_element.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-126) · [LMX adapter: document.lm2:30698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30698) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:30698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30698)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2be378bc177468d9).

  <a id="reading-method-capi_2be378bc177468d9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L30796)

  **Call shape [`dom_html_object_element_get_data`](../../docs/core_catalog/bindings/document.lm2#L30796):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_data(input_object input_data)
  ```

  **Macro-generated implementation:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-196) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-60) · [LMX adapter: document.lm2:30789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30789)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0407533a87107d31).

  <a id="reading-method-capi_0407533a87107d31"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L30693)

  **Call shape [`dom_html_object_element_get_declare`](../../docs/core_catalog/bindings/document.lm2#L30693):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_declare(input_ele input_declare)
  ```

  **C implementation:** [html_object_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-246)

  Source: [html_object_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-66) · [LMX adapter: document.lm2:30686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30686)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5c8ddff79c1b447).

  <a id="reading-method-capi_c5c8ddff79c1b447"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30807)

  **Call shape [`dom_html_object_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L30807):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_height(input_object input_height)
  ```

  **Macro-generated implementation:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-197) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-72) · [LMX adapter: document.lm2:30800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30800)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a60761464e4e066).

  <a id="reading-method-capi_3a60761464e4e066"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30659)

  **Call shape [`dom_html_object_element_get_hspace`](../../docs/core_catalog/bindings/document.lm2#L30659):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_hspace(input_object input_hspace)
  ```

  **C implementation:** [html_object_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-204)

  Source: [html_object_element.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-108) · [LMX adapter: document.lm2:30652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30652)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cfe511fbca34bd21).

  <a id="reading-method-capi_cfe511fbca34bd21"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30818)

  **Call shape [`dom_html_object_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30818):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_name(input_object input_name)
  ```

  **Macro-generated implementation:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-198) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-78) · [LMX adapter: document.lm2:30811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30811)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f512721edaa8532e).

  <a id="reading-method-capi_f512721edaa8532e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L30829)

  **Call shape [`dom_html_object_element_get_standby`](../../docs/core_catalog/bindings/document.lm2#L30829):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_standby(input_object input_standby)
  ```

  **Macro-generated implementation:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-199) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-84) · [LMX adapter: document.lm2:30822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30822)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5c2c26b4e5336b81).

  <a id="reading-method-capi_5c2c26b4e5336b81"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30670)

  **Call shape [`dom_html_object_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30670):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_tab_index(input_object input_tab_index)
  ```

  **C implementation:** [html_object_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-232)

  Source: [html_object_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-114) · [LMX adapter: document.lm2:30663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30663)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d49732ad2012a1c5).

  <a id="reading-method-capi_d49732ad2012a1c5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30840)

  **Call shape [`dom_html_object_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30840):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_type(input_object input_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-200) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-90) · [LMX adapter: document.lm2:30833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30833)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_259e17b97aa8432f).

  <a id="reading-method-capi_259e17b97aa8432f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30851)

  **Call shape [`dom_html_object_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30851):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_use_map(input_object input_use_map)
  ```

  **Macro-generated implementation:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-201) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-96) · [LMX adapter: document.lm2:30844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30844)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd53723288836a62).

  <a id="reading-method-capi_fd53723288836a62"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30681)

  **Call shape [`dom_html_object_element_get_vspace`](../../docs/core_catalog/bindings/document.lm2#L30681):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_vspace(input_object input_vspace)
  ```

  **C implementation:** [html_object_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-218)

  Source: [html_object_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-120) · [LMX adapter: document.lm2:30674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30674)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_545d02f402d0fe8f).

  <a id="reading-method-capi_545d02f402d0fe8f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30862)

  **Call shape [`dom_html_object_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30862):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_width(input_object input_width)
  ```

  **Macro-generated implementation:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-202) · [macro body: html_object_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-153)

  Source: [html_object_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-102) · [LMX adapter: document.lm2:30855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30855)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_320991ecd1590978).

  <a id="reading-method-capi_320991ecd1590978"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30515)

  **Call shape [`dom_html_object_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30515):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_align(input_object input_align)
  ```

  **Macro-generated implementation:** [html_object_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-191) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-33) · [LMX adapter: document.lm2:30508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30508)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_da5db566effda1d8).

  <a id="reading-method-capi_da5db566effda1d8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L30526)

  **Call shape [`dom_html_object_element_set_archive`](../../docs/core_catalog/bindings/document.lm2#L30526):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_archive(input_object input_archive)
  ```

  **Macro-generated implementation:** [html_object_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-192) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-39) · [LMX adapter: document.lm2:30519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30519)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4fb71d98ea3ce46).

  <a id="reading-method-capi_f4fb71d98ea3ce46"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30537)

  **Call shape [`dom_html_object_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L30537):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_border(input_object input_border)
  ```

  **Macro-generated implementation:** [html_object_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-193) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-45) · [LMX adapter: document.lm2:30530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30530)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_92469c796b6ff96d).

  <a id="reading-method-capi_92469c796b6ff96d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L30559)

  **Call shape [`dom_html_object_element_set_code`](../../docs/core_catalog/bindings/document.lm2#L30559):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_code(input_object input_code)
  ```

  **Macro-generated implementation:** [html_object_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-190) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-27) · [LMX adapter: document.lm2:30552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30552)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7215c826d99e40b).

  <a id="reading-method-capi_a7215c826d99e40b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L30548)

  **Call shape [`dom_html_object_element_set_code_base`](../../docs/core_catalog/bindings/document.lm2#L30548):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_code_base(input_object input_code_base)
  ```

  **Macro-generated implementation:** [html_object_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-194) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-51) · [LMX adapter: document.lm2:30541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30541)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47f2b12cf3e0f2c4).

  <a id="reading-method-capi_47f2b12cf3e0f2c4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L30570)

  **Call shape [`dom_html_object_element_set_code_type`](../../docs/core_catalog/bindings/document.lm2#L30570):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_code_type(input_object input_code_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-195) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-57) · [LMX adapter: document.lm2:30563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30563)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8254ee7065b1c4ce).

  <a id="reading-method-capi_8254ee7065b1c4ce"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L30581)

  **Call shape [`dom_html_object_element_set_data`](../../docs/core_catalog/bindings/document.lm2#L30581):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_data(input_object input_data)
  ```

  **Macro-generated implementation:** [html_object_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-196) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-63) · [LMX adapter: document.lm2:30574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30574)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e40494dda87b8690).

  <a id="reading-method-capi_e40494dda87b8690"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L30503)

  **Call shape [`dom_html_object_element_set_declare`](../../docs/core_catalog/bindings/document.lm2#L30503):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_declare(input_ele input_declare)
  ```

  **C implementation:** [html_object_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-253)

  Source: [html_object_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-69) · [LMX adapter: document.lm2:30496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30496)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_977989ab3a244f45).

  <a id="reading-method-capi_977989ab3a244f45"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30592)

  **Call shape [`dom_html_object_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L30592):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_height(input_object input_height)
  ```

  **Macro-generated implementation:** [html_object_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-197) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-75) · [LMX adapter: document.lm2:30585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30585)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d66c1efe398f7950).

  <a id="reading-method-capi_d66c1efe398f7950"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30874)

  **Call shape [`dom_html_object_element_set_hspace`](../../docs/core_catalog/bindings/document.lm2#L30874):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_hspace(input_object input_hspace)
  ```

  **C implementation:** [html_object_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-211)

  Source: [html_object_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-111) · [LMX adapter: document.lm2:30867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30867)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d43ed3cfdb9b044).

  <a id="reading-method-capi_6d43ed3cfdb9b044"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30603)

  **Call shape [`dom_html_object_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30603):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_name(input_object input_name)
  ```

  **Macro-generated implementation:** [html_object_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-198) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-81) · [LMX adapter: document.lm2:30596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30596)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff4b325b906e02b8).

  <a id="reading-method-capi_ff4b325b906e02b8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L30614)

  **Call shape [`dom_html_object_element_set_standby`](../../docs/core_catalog/bindings/document.lm2#L30614):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_standby(input_object input_standby)
  ```

  **Macro-generated implementation:** [html_object_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-199) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-87) · [LMX adapter: document.lm2:30607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30607)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f72ad3ccabdab38).

  <a id="reading-method-capi_0f72ad3ccabdab38"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30885)

  **Call shape [`dom_html_object_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30885):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_tab_index(input_object input_tab_index)
  ```

  **C implementation:** [html_object_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-239)

  Source: [html_object_element.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-117) · [LMX adapter: document.lm2:30878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30878)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_46c8aed4972cfabc).

  <a id="reading-method-capi_46c8aed4972cfabc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30625)

  **Call shape [`dom_html_object_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30625):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_type(input_object input_type)
  ```

  **Macro-generated implementation:** [html_object_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-200) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-93) · [LMX adapter: document.lm2:30618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30618)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_130cc9f7adec57be).

  <a id="reading-method-capi_130cc9f7adec57be"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30636)

  **Call shape [`dom_html_object_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30636):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_use_map(input_object input_use_map)
  ```

  **Macro-generated implementation:** [html_object_element.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-201) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-99) · [LMX adapter: document.lm2:30629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30629)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6cdd4867e13fad46).

  <a id="reading-method-capi_6cdd4867e13fad46"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30896)

  **Call shape [`dom_html_object_element_set_vspace`](../../docs/core_catalog/bindings/document.lm2#L30896):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_vspace(input_object input_vspace)
  ```

  **C implementation:** [html_object_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-225)

  Source: [html_object_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-123) · [LMX adapter: document.lm2:30889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30889)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e894325f432c4106).

  <a id="reading-method-capi_e894325f432c4106"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30647)

  **Call shape [`dom_html_object_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30647):**

  ```lm2
  document.dom\libdom\dom_html_object_element_set_width(input_object input_width)
  ```

  **Macro-generated implementation:** [html_object_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-202) · [macro body: html_object_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-170)

  Source: [html_object_element.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-105) · [LMX adapter: document.lm2:30640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30640)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_083c827596cc8a08).

  <a id="reading-method-capi_083c827596cc8a08"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31361)

  **Call shape [`dom_html_param_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31361):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-186) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-17) · [LMX adapter: document.lm2:31354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31354)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_686bb1682e00f2a2).

  <a id="reading-method-capi_686bb1682e00f2a2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31372)

  **Call shape [`dom_html_param_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31372):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_type(input_element input_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-187) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-23) · [LMX adapter: document.lm2:31365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31365)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5e9f4f3c793d490).

  <a id="reading-method-capi_c5e9f4f3c793d490"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31339)

  **Call shape [`dom_html_param_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31339):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_value(input_ele input_value)
  ```

  **Macro-generated implementation:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-188) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-29) · [LMX adapter: document.lm2:31332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31332)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff15db6b376d8f6f).

  <a id="reading-method-capi_ff15db6b376d8f6f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L31350)

  **Call shape [`dom_html_param_element_get_value_type`](../../docs/core_catalog/bindings/document.lm2#L31350):**

  ```lm2
  document.dom\libdom\dom_html_param_element_get_value_type(input_ele input_value_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-189) · [macro body: html_param_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-150)

  Source: [html_param_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-35) · [LMX adapter: document.lm2:31343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31343)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7bd58ba8e5fd4af).

  <a id="reading-method-capi_e7bd58ba8e5fd4af"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31327)

  **Call shape [`dom_html_param_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31327):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_name(input_element input_name)
  ```

  **Macro-generated implementation:** [html_param_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-186) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31320)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1fa0071ee2ee6958).

  <a id="reading-method-capi_1fa0071ee2ee6958"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31294)

  **Call shape [`dom_html_param_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31294):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-187) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-26) · [LMX adapter: document.lm2:31287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31287)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4a15f00f5a709c0).

  <a id="reading-method-capi_e4a15f00f5a709c0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31305)

  **Call shape [`dom_html_param_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31305):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_value(input_ele input_value)
  ```

  **Macro-generated implementation:** [html_param_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-188) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-32) · [LMX adapter: document.lm2:31298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31298)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d0c4450e4a2e349).

  <a id="reading-method-capi_2d0c4450e4a2e349"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L31316)

  **Call shape [`dom_html_param_element_set_value_type`](../../docs/core_catalog/bindings/document.lm2#L31316):**

  ```lm2
  document.dom\libdom\dom_html_param_element_set_value_type(input_ele input_value_type)
  ```

  **Macro-generated implementation:** [html_param_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-189) · [macro body: html_param_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_param_element.c&lang=en#line-167)

  Source: [html_param_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_param_element.h&lang=en#line-38) · [LMX adapter: document.lm2:31309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31309)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_248a8758a30142cf).

  <a id="reading-method-capi_248a8758a30142cf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
