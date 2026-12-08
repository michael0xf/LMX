# Forms and input controls

Forms and input controls — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26473) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-forms"></a>
## Forms and input controls

Form controls store values, selection state and availability. Input, select, textarea and button expose their own properties; get reads a property and set changes it.

### Forms and their options

| Arguments | Meaning and use |
| --- | --- |
| `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `col`, `len` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29388)

  **Call shape [`dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29388):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-246) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf7f068a88a7bdf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29399)

  **Call shape [`dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29399):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_action(input_ele input_action)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-247) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_511731d00cf621d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29446)

  Get the form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29446):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_form_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-169)

  Source: [html_form_element.c:162](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L162) · [html_form_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1687bde682a20db7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29410)

  **Call shape [`dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29410):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-248) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb84e603a43c6775).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29460)

  Get the number of form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29460):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_length(input_ele input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_form_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-189)

  Source: [html_form_element.c:182](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L182) · [html_form_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28592d1167b2e5cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29421)

  **Call shape [`dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29421):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_method(input_ele input_method)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-249) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_de9e437feb9669e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29432)

  **Call shape [`dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29432):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_target(input_ele input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-250) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_748cf4e2c7674602).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36533)

  Reset this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36533):**

  ```lm2
  document\dom\libdom\dom_html_form_element_reset(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_form_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-281)

  Source: [html_form_element.c:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L275) · [html_form_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4caa5f9232517cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29332)

  **Call shape [`dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29332):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-246) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c246d2a418376b82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29343)

  **Call shape [`dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29343):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_action(input_ele input_action)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-247) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85ae3ed7f4bade9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29354)

  **Call shape [`dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29354):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-248) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7cbdae01e628c791).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29365)

  **Call shape [`dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29365):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_method(input_ele input_method)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-249) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_149d134424d6c3e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29376)

  **Call shape [`dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29376):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_target(input_ele input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-250) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9abb2c28aa279855).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36540)

  Submit this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36540):**

  ```lm2
  document\dom\libdom\dom_html_form_element_submit(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_form_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-259)

  Source: [html_form_element.c:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L253) · [html_form_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c78042ced323cd5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Input and button

| Arguments | Meaning and use |
| --- | --- |
| `input`, `button`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `form`, `type`, `default_value` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28850)

  **Call shape [`dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28850):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-224) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60208146b16e27cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28826)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28826):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_button_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-99)

  Source: [html_button_element.c:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L92) · [html_button_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4dae1c164648a04e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28838)

  **Call shape [`dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28838):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_form(input_button input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_button_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-243)

  Source: [html_button_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_539bd056c605830e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28861)

  **Call shape [`dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28861):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_name(input_button input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-225) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11e5d54dbb4f8cb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28812)

  **Call shape [`dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28812):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_button_element.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-229)

  Source: [html_button_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08c336c79b821f00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28872)

  **Call shape [`dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28872):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_type(input_button input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_button_element.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-226) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f20f751dc5fc6f32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28883)

  **Call shape [`dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28883):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_value(input_button input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-227) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4949959d8f9c6872).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28778)

  **Call shape [`dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28778):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-224) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b16a01033af5df4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28766)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28766):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_button_element.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-113)

  Source: [html_button_element.c:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L106) · [html_button_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e5d19e4905587996).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28789)

  **Call shape [`dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28789):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_name(input_button input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-225) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5ea35bc137f167ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28895)

  **Call shape [`dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28895):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_button_element.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-236)

  Source: [html_button_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5459ca240bfbbb7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28800)

  **Call shape [`dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28800):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_value(input_button input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-227) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d57456a6152ba3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36552)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36552):**

  ```lm2
  document\dom\libdom\dom_html_input_element_blur(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-469)

  Source: [html_input_element.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L463) · [html_input_element.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55465c380e16d950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_blur](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)

- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36559)

  Click this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36559):**

  ```lm2
  document\dom\libdom\dom_html_input_element_click(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-529)

  Source: [html_input_element.c:523](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L523) · [html_input_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5814ba39534c6c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_click](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)

- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36566)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36566):**

  ```lm2
  document\dom\libdom\dom_html_input_element_focus(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-489)

  Source: [html_input_element.c:483](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L483) · [html_input_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6786063f49a1ee52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_focus](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)

- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30612)

  **Call shape [`dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30612):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-393) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ca57ad5a28fb272).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_accept](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30623)

  **Call shape [`dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30623):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-394) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7153e33a136344b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_access_key](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30634)

  **Call shape [`dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30634):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_align(input_input input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-395) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_390a8211bc3367d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30645)

  **Call shape [`dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30645):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-396) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_18f02fae6dd59242).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_alt](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30549)

  Get the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30549):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-166)

  Source: [html_input_element.c:159](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L159) · [html_input_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_382893322c54de57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)

- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30562)

  Get the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30562):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-239)

  Source: [html_input_element.c:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L232) · [html_input_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d67032cc2a46a01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_default_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)

- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30658)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30658):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-199)

  Source: [html_input_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L192) · [html_input_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fda0491e39f2897).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_default_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)

- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30575)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30575):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-110)

  Source: [html_input_element.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L103) · [html_input_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cd56a0038463e07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_disabled](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)

- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30600)

  **Call shape [`dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30600):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_form(input_input input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-444)

  Source: [html_input_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0d3f24070fdf8bbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_form](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30524)

  **Call shape [`dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30524):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-430)

  Source: [html_input_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8b4940db58b1269).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_max_length](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30669)

  **Call shape [`dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30669):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_name(input_input input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-397) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9c637c65ca4e62b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30588)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30588):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-138)

  Source: [html_input_element.c:131](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L131) · [html_input_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ede9d40d39a46322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_read_only](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)

- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30512)

  **Call shape [`dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30512):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_size(input_input input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-403)

  Source: [html_input_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebd2ef10d7ef2f3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_size](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30680)

  **Call shape [`dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30680):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_src(input_input input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-398) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6c7d45c526673c73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_src](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30535)

  **Call shape [`dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30535):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-416)

  Source: [html_input_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_722e2265af08847f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30691)

  **Call shape [`dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30691):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_type(input_input input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-399) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8455057e974dcab1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_type](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30702)

  **Call shape [`dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30702):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-400) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_401414b6842cf83e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30713)

  **Call shape [`dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30713):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_value(input_input input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-401) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:116](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ef69e3801d2bf568).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_get_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36573)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36573):**

  ```lm2
  document\dom\libdom\dom_html_input_element_select(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-509)

  Source: [html_input_element.c:503](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L503) · [html_input_element.h:124](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0cdcd96195f1c242).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_select](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)

- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30410)

  **Call shape [`dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30410):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-393) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_676c5496b7514b67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_accept](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30421)

  **Call shape [`dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30421):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-394) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36d7faa55b8e6f22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_access_key](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30432)

  **Call shape [`dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30432):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_align(input_input input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-395) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_482d13d40748a60b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_align](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30443)

  **Call shape [`dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30443):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-396) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d966aa62c648f77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_alt](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30359)

  Set the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30359):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-185)

  Source: [html_input_element.c:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L178) · [html_input_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2425e0d08692d18a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)

- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30372)

  Set the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30372):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-254)

  Source: [html_input_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L247) · [html_input_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2ec129e88aa6052e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_default_checked](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)

- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30456)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30456):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-217)

  Source: [html_input_element.c:210](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L210) · [html_input_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8f4bc41b617746d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_default_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)

- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30385)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30385):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-124)

  Source: [html_input_element.c:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L117) · [html_input_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_931ef66083aee89a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_disabled](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)

- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30725)

  **Call shape [`dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30725):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-437)

  Source: [html_input_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4758bbbf1a5d2fb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_max_length](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30467)

  **Call shape [`dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30467):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_name(input_input input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-397) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b902b24ebb479cfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_name](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30398)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30398):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-152)

  Source: [html_input_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L145) · [html_input_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_33674863fbfd973e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_read_only](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)

- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30345)

  **Call shape [`dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30345):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_size(input_input input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-410)

  Source: [html_input_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d638dec61d6b0114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_size](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30478)

  **Call shape [`dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30478):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_src(input_input input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-398) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b69e9358d3491e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_src](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30736)

  **Call shape [`dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30736):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_input_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-423)

  Source: [html_input_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_801c60260a23a4a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_tab_index](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30489)

  **Call shape [`dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30489):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-400) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b16655879bbcc0ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_use_map](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30500)

  **Call shape [`dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30500):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_value(input_input input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-401) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:119](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3eeed90a8ad2a9a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_input_element_set_value](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

### List selection

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name`, `text` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `value`, `form`, `name`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32753)

  Functions

  **Call shape [`dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32753):**

  ```lm2
  document\dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-637)

  Source: [html_select_element.c:636](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L636) · [html_select_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0dbb77b8862760f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32738)

  The collection of OPTION elements of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32738):**

  ```lm2
  document\dom\libdom\dom__html_select_element_get_options(input_ele input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-483)

  Source: [html_select_element.c:476](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L476) · [html_select_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30e61df7138c4ddc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9)

  **Call form `dom_html_opt_group_element_get_form`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [html_opt_group_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31980)

  Get the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31980):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-130)

  Source: [html_option_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L123) · [html_option_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6064da74e61ddc54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31993)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31993):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-281)

  Source: [html_option_element.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L274) · [html_option_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_953bb1c777e43382).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32019)

  Public APIs

  **Call shape [`dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32019):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_form(input_option input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-95)

  Source: [html_option_element.c:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L93) · [html_option_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28613e4d7584f674).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31966)

  Obtain the index of this option in its parent

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31966):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_index(input_option input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-255)

  Source: [html_option_element.c:248](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L248) · [html_option_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5a177184d7d8e78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32033)

  Get the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32033):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_label(input_option input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-309)

  Source: [html_option_element.c:302](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L302) · [html_option_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f37746753c57f07e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32006)

  Get the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32006):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-345)

  Source: [html_option_element.c:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L338) · [html_option_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e42eb4232eee980).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32046)

  Get the text contained in the option

  **Result:** DOM_NO_ERR on success, appropriate error otherwise

  **Call shape [`dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32046):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_text(input_option input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-241)

  Source: [html_option_element.c:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L234) · [html_option_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fc27b625ad228843).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32059)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32059):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_value(input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-373)

  Source: [html_option_element.c:366](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L366) · [html_option_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebb5b5fc905c9d34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31899)

  Set the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31899):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-145)

  Source: [html_option_element.c:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L138) · [html_option_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_df040ba60c044e13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31912)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31912):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-295)

  Source: [html_option_element.c:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L288) · [html_option_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd1ee1bc775e5e4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31939)

  Set the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31939):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_label(input_option input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-327)

  Source: [html_option_element.c:320](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L320) · [html_option_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4eee432c9262df7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31925)

  Set the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31925):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-359)

  Source: [html_option_element.c:352](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L352) · [html_option_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19b85361600d53a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31952)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31952):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_value(input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_option_element.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-402)

  Source: [html_option_element.c:395](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L395) · [html_option_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e97334399bfadd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32089)

  Get the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32089):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_get_length(input_col input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_options_collection.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-97)

  Source: [html_options_collection.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L90) · [html_options_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9cd26c0e24f905c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32119)

  Get the node with certain index

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32119):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_options_collection.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-128)

  Source: [html_options_collection.c:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L120) · [html_options_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efc58562932d9a07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32075)

  Get the node in the collection according name

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32075):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_options_collection.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-142)

  Source: [html_options_collection.c:134](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L134) · [html_options_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_01728e8500111ac8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36583)

  Claim a reference on this collection

  **Call shape [`dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36583):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_ref(input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_options_collection.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-219)

  Source: [html_options_collection.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L214) · [html_options_collection.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d182eee94abb5bfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32103)

  Set the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32103):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_set_length(input_col input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_options_collection.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-110)

  Source: [html_options_collection.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L103) · [html_options_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f4baafd8a6c2be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36589)

  Relese a reference on this collection

  **Call shape [`dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36589):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_unref(input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_options_collection.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-232)

  Source: [html_options_collection.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L227) · [html_options_collection.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c8e692e399103c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36783)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36783):**

  ```lm2
  document\dom\libdom\dom_html_select_element_blur(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-693)

  Source: [html_select_element.c:687](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L687) · [html_select_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ae2fef6cdc3bf79b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36790)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36790):**

  ```lm2
  document\dom\libdom\dom_html_select_element_focus(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-713)

  Source: [html_select_element.c:707](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L707) · [html_select_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bff1061d97c5f181).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32657)

  Whether this element is disabled

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32657):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-497)

  Source: [html_select_element.c:490](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L490) · [html_select_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f6e2d958cf0e1ec0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32684)

  Get the form associated with a select

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32684):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-465)

  Source: [html_select_element.c:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L458) · [html_select_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2700b8990220d450).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32767)

  Get the number of options in this select element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32767):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_length(input_ele input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-423)

  Source: [html_select_element.c:416](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L416) · [html_select_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7dab384888552642).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32670)

  Whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32670):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-525)

  Source: [html_select_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L518) · [html_select_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a40ba97213a57e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32698)

  Get the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32698):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_name(input_ele input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-553)

  Source: [html_select_element.c:546](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L546) · [html_select_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_dbd2c5732153f61c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32617)

  Get the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32617):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-206)

  Source: [html_select_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L199) · [html_select_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2db8606d1ad09627).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32630)

  Get the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32630):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_size(input_ele input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-586)

  Source: [html_select_element.c:579](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L579) · [html_select_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2f7aac0e6793d12e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32643)

  Get the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32643):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-614)

  Source: [html_select_element.c:607](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L607) · [html_select_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c3174129deb0c8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32711)

  Get the type of selection control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32711):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_type(input_ele input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-180)

  Source: [html_select_element.c:173](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L173) · [html_select_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4f5fb370fb547a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32724)

  Get the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32724):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_value(input_ele input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-303)

  Source: [html_select_element.c:296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L296) · [html_select_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7b009e187169dd64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32515)

  **Call shape [`dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32515):**

  ```lm2
  document\dom\libdom\dom_html_select_element_remove(input_ele input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-650)

  Source: [html_select_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1c90ccabe7672af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32563)

  Set the disabled status of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32563):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-511)

  Source: [html_select_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L504) · [html_select_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_313f2d68462bba87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32781)

  Set the number of options in this select element

  **Result:** DOM_NOT_SUPPORTED_ERR.

  todo: how to deal with set the len of the children option objects?

  **Call shape [`dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32781):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_length(input_ele input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-449)

  Source: [html_select_element.c:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L440) · [html_select_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9459654aa2d4df38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32576)

  Set whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32576):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-539)

  Source: [html_select_element.c:532](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L532) · [html_select_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aca48347373e92de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32590)

  Set the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32590):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_name(input_ele input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-569)

  Source: [html_select_element.c:562](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L562) · [html_select_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_013cd27fd0d87091).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32523)

  Set the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32523):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-264)

  Source: [html_select_element.c:257](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L257) · [html_select_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_687b7f7b915f167a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32536)

  Set the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32536):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_size(input_ele input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-600)

  Source: [html_select_element.c:593](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L593) · [html_select_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d4d14ddae1d214d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32549)

  Set the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32549):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-628)

  Source: [html_select_element.c:621](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L621) · [html_select_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50893561f482bab5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32603)

  Set the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32603):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_value(input_ele input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_select_element.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-363)

  Source: [html_select_element.c:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L356) · [html_select_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63bb3f731f5c16d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Multiline text

| Arguments | Meaning and use |
| --- | --- |
| `text_area`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `default_value`, `form`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36627)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36627):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_blur(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-470)

  Source: [html_text_area_element.c:464](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L464) · [html_text_area_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5834803e39f58b3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36634)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36634):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_focus(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-490)

  Source: [html_text_area_element.c:484](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L484) · [html_text_area_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_58fa931c5f79750b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34208)

  **Call shape [`dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34208):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-388) · [macro body: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-351)

  Source: [html_text_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a4c98494b4f54d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34135)

  **Call shape [`dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34135):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-417)

  Source: [html_text_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5b12ee2bdf69728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34221)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34221):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-171)

  Source: [html_text_area_element.c:164](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L164) · [html_text_area_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e6ccc14cba74d18b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34171)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34171):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-115)

  Source: [html_text_area_element.c:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L108) · [html_text_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_849548b24122d699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34196)

  **Call shape [`dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34196):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-445)

  Source: [html_text_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e0f4f75a52870ea2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34232)

  **Call shape [`dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34232):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-389) · [macro body: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-351)

  Source: [html_text_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2aadcf3288c98bc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34184)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34184):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-143)

  Source: [html_text_area_element.c:136](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L136) · [html_text_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1dffd820ec8353b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34146)

  **Call shape [`dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34146):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-431)

  Source: [html_text_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f87ca8e1ec325103).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34157)

  **Call shape [`dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34157):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-403)

  Source: [html_text_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9a15595e2059bbaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34243)

  **Call shape [`dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34243):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-391)

  Source: [html_text_area_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff68915e4fa87800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34256)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34256):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-221)

  Source: [html_text_area_element.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L214) · [html_text_area_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08a066ac532aea5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36641)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36641):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_select(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-510)

  Source: [html_text_area_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L504) · [html_text_area_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1ba941f6b32a98c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34086)

  **Call shape [`dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34086):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-388) · [macro body: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-368)

  Source: [html_text_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3ced66a9ef5ea515).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34268)

  **Call shape [`dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34268):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-424)

  Source: [html_text_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2671760ae9a61793).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34099)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34099):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-199)

  Source: [html_text_area_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L192) · [html_text_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebf24f00a2147ff0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34061)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34061):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-129)

  Source: [html_text_area_element.c:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L122) · [html_text_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db061440ab21df20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34110)

  **Call shape [`dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34110):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-389) · [macro body: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-368)

  Source: [html_text_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5fd45fda6412908).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34074)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34074):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-157)

  Source: [html_text_area_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L150) · [html_text_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9063d959d5bb97d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34279)

  **Call shape [`dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34279):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-438)

  Source: [html_text_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49fdcdefee9fc2d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34290)

  **Call shape [`dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34290):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-410)

  Source: [html_text_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b867f43a4314063).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34123)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34123):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_text_area_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-254)

  Source: [html_text_area_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L247) · [html_text_area_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1193afdccb8e0d41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Labels, groups and supporting properties

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `form` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `html_for`, `col` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35098)

  **Call shape [`dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35098):**

  ```lm2
  document\dom\libdom\dom_document_get_input_encoding(input_doc input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-323)

  Source: [document.h:323](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L323) · [document.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/document.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e4bf9ae39c65aa6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29202)

  **Call shape [`dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29202):**

  ```lm2
  document\dom\libdom\dom_html_document_get_forms(input_doc input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-160)

  Source: [html_document.h:160](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_758854657d378332).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29252)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29252):**

  ```lm2
  document\dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_fieldset_element.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=en#line-155)

  Source: [html_fieldset_element.c:147](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_fieldset_element.c#L147) · [html_fieldset_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_fieldset_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2be6f0c4f588a55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30774)

  Get the form element which contains this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30774):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_isindex_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-195)

  Source: [html_isindex_element.c:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_isindex_element.c#L188) · [html_isindex_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47daf23bcb4b4c70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30823)

  **Call shape [`dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30823):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-217) · [macro body: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-181)

  Source: [html_label_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8be4cbea49bd8977).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30811)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30811):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_label_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-152)

  Source: [html_label_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_label_element.c#L145) · [html_label_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b42e50bc2d8e7d76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30834)

  **Call shape [`dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30834):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-218) · [macro body: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-181)

  Source: [html_label_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_21dc87df11428144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30786)

  **Call shape [`dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30786):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-217) · [macro body: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-198)

  Source: [html_label_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_726bcc992c9cba30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30797)

  **Call shape [`dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30797):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-218) · [macro body: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-198)

  Source: [html_label_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9665f8ece46a1e88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30871)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30871):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_legend_element.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-96)

  Source: [html_legend_element.c:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_legend_element.c#L89) · [html_legend_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c64015770f9fc4ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31579)

  **Call shape [`dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31579):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_object_element.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-260)

  Source: [html_object_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63617727dbe9cafd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom: dom_html_object_element_get_form](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
