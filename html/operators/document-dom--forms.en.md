# Forms and input controls

Forms and input controls — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26587) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-forms"></a>
## Forms and input controls

Form controls store values, selection state and availability. Input, select, textarea and button expose their own properties; get reads a property and set changes it.

### Forms and their options

| Arguments | Meaning and use |
| --- | --- |
| `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `col`, `len` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29484)

  **Call shape [`dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29484):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
  ```

  **Macro-generated implementation:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-246) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-23) · [LMX adapter: document.lm2:29477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29477)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf7f068a88a7bdf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29495)

  **Call shape [`dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L29495):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_action(input_ele input_action)
  ```

  **Macro-generated implementation:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-247) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-29) · [LMX adapter: document.lm2:29488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29488)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_511731d00cf621d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29542)

  Get the form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L29542):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
  ```

  **C implementation:** [html_form_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-169)

  Source: [html_form_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-162) · [html_form_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-18) · [LMX adapter: document.lm2:29533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29533)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1687bde682a20db7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29506)

  **Call shape [`dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L29506):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
  ```

  **Macro-generated implementation:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-248) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-35) · [LMX adapter: document.lm2:29499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29499)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb84e603a43c6775).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29556)

  Get the number of form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L29556):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_length(input_ele input_len)
  ```

  <a id="worked-capi_28592d1167b2e5cd"></a>
  **LMX example · `dom_html_form_element_get_length`**

  Call `dom_html_form_element_get_length` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_form_element_get_length(ele len)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_form_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-189)

  Source: [html_form_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-182) · [html_form_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29547)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28592d1167b2e5cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29517)

  **Call shape [`dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L29517):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_method(input_ele input_method)
  ```

  **Macro-generated implementation:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-249) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-41) · [LMX adapter: document.lm2:29510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29510)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_de9e437feb9669e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29528)

  **Call shape [`dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L29528):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-250) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-47) · [LMX adapter: document.lm2:29521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29521)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_748cf4e2c7674602).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36720)

  Reset this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L36720):**

  ```lm2
  document\dom\libdom\dom_html_form_element_reset(input_ele)
  ```

  **C implementation:** [html_form_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-281)

  Source: [html_form_element.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-275) · [html_form_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-54) · [LMX adapter: document.lm2:36713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36713)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4caa5f9232517cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29428)

  **Call shape [`dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L29428):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
  ```

  **Macro-generated implementation:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-246) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-26) · [LMX adapter: document.lm2:29421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29421)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c246d2a418376b82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29439)

  **Call shape [`dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L29439):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_action(input_ele input_action)
  ```

  **Macro-generated implementation:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-247) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-32) · [LMX adapter: document.lm2:29432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29432)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85ae3ed7f4bade9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29450)

  **Call shape [`dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L29450):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
  ```

  **Macro-generated implementation:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-248) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-38) · [LMX adapter: document.lm2:29443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7cbdae01e628c791).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29461)

  **Call shape [`dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L29461):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_method(input_ele input_method)
  ```

  **Macro-generated implementation:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-249) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-44) · [LMX adapter: document.lm2:29454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29454)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_149d134424d6c3e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29472)

  **Call shape [`dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L29472):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-250) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-50) · [LMX adapter: document.lm2:29465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29465)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9abb2c28aa279855).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36727)

  Submit this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L36727):**

  ```lm2
  document\dom\libdom\dom_html_form_element_submit(input_ele)
  ```

  **C implementation:** [html_form_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-259)

  Source: [html_form_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-253) · [html_form_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-53) · [LMX adapter: document.lm2:36713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36713)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c78042ced323cd5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Input and button

| Arguments | Meaning and use |
| --- | --- |
| `input`, `button`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `form`, `type`, `default_value` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28946)

  **Call shape [`dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L28946):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
  ```

  **Macro-generated implementation:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-224) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-21) · [LMX adapter: document.lm2:28939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28939)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60208146b16e27cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28922)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L28922):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
  ```

  **C implementation:** [html_button_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-99)

  Source: [html_button_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-92) · [html_button_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-27) · [LMX adapter: document.lm2:28913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28913)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4dae1c164648a04e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28934)

  **Call shape [`dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28934):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_form(input_button input_form)
  ```

  **C implementation:** [html_button_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-243)

  Source: [html_button_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-18) · [LMX adapter: document.lm2:28927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28927)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_539bd056c605830e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28957)

  **Call shape [`dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L28957):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_name(input_button input_name)
  ```

  **Macro-generated implementation:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-225) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-33) · [LMX adapter: document.lm2:28950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28950)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11e5d54dbb4f8cb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28908)

  **Call shape [`dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28908):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
  ```

  **C implementation:** [html_button_element.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-229)

  Source: [html_button_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-39) · [LMX adapter: document.lm2:28901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28901)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08c336c79b821f00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28968)

  **Call shape [`dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28968):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_type(input_button input_type)
  ```

  **Macro-generated implementation:** [html_button_element.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-226) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-45) · [LMX adapter: document.lm2:28961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28961)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f20f751dc5fc6f32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28979)

  **Call shape [`dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28979):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_value(input_button input_value)
  ```

  **Macro-generated implementation:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-227) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-48) · [LMX adapter: document.lm2:28972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28972)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4949959d8f9c6872).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28874)

  **Call shape [`dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L28874):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
  ```

  **Macro-generated implementation:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-224) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-24) · [LMX adapter: document.lm2:28867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28867)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b16a01033af5df4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28862)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L28862):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
  ```

  **C implementation:** [html_button_element.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-113)

  Source: [html_button_element.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-106) · [html_button_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-30) · [LMX adapter: document.lm2:28853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28853)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e5d19e4905587996).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28885)

  **Call shape [`dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L28885):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_name(input_button input_name)
  ```

  **Macro-generated implementation:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-225) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-36) · [LMX adapter: document.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28878)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5ea35bc137f167ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28991)

  **Call shape [`dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28991):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
  ```

  **C implementation:** [html_button_element.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-236)

  Source: [html_button_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-42) · [LMX adapter: document.lm2:28984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28984)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5459ca240bfbbb7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28896)

  **Call shape [`dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L28896):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_value(input_button input_value)
  ```

  **Macro-generated implementation:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-227) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-51) · [LMX adapter: document.lm2:28889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28889)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d57456a6152ba3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36739)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36739):**

  ```lm2
  document\dom\libdom\dom_html_input_element_blur(input_ele)
  ```

  **C implementation:** [html_input_element.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-469)

  Source: [html_input_element.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-463) · [html_input_element.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-122) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55465c380e16d950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:122 (libdom: dom_html_input_element_blur)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-122) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36746)

  Click this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L36746):**

  ```lm2
  document\dom\libdom\dom_html_input_element_click(input_ele)
  ```

  **C implementation:** [html_input_element.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-529)

  Source: [html_input_element.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-523) · [html_input_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-125) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5814ba39534c6c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:125 (libdom: dom_html_input_element_click)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-125) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36753)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36753):**

  ```lm2
  document\dom\libdom\dom_html_input_element_focus(input_ele)
  ```

  **C implementation:** [html_input_element.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-489)

  Source: [html_input_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-483) · [html_input_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-123) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6786063f49a1ee52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:123 (libdom: dom_html_input_element_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-123) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30712)

  **Call shape [`dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L30712):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
  ```

  **Macro-generated implementation:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-393) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-35) · [LMX adapter: document.lm2:30705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30705)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ca57ad5a28fb272).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:35 (libdom: dom_html_input_element_get_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-35) · [LMX adapter: document.lm2:30705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30705)

- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30723)

  **Call shape [`dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30723):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
  ```

  **Macro-generated implementation:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-394) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-41) · [LMX adapter: document.lm2:30716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30716)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7153e33a136344b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:41 (libdom: dom_html_input_element_get_access_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-41) · [LMX adapter: document.lm2:30716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30716)

- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30734)

  **Call shape [`dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30734):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_align(input_input input_align)
  ```

  **Macro-generated implementation:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-395) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-47) · [LMX adapter: document.lm2:30727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30727)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_390a8211bc3367d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:47 (libdom: dom_html_input_element_get_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-47) · [LMX adapter: document.lm2:30727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30727)

- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30745)

  **Call shape [`dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L30745):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
  ```

  **Macro-generated implementation:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-396) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-53) · [LMX adapter: document.lm2:30738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30738)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_18f02fae6dd59242).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:53 (libdom: dom_html_input_element_get_alt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-53) · [LMX adapter: document.lm2:30738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30738)

- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30649)

  Get the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L30649):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
  ```

  **C implementation:** [html_input_element.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-166)

  Source: [html_input_element.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-159) · [html_input_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-59) · [LMX adapter: document.lm2:30640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30640)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_382893322c54de57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:59 (libdom: dom_html_input_element_get_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-59) · [LMX adapter: document.lm2:30640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30640)

- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30662)

  Get the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30662):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
  ```

  **C implementation:** [html_input_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-239)

  Source: [html_input_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-232) · [html_input_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30653)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d67032cc2a46a01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:26 (libdom: dom_html_input_element_get_default_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30653)

- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30758)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L30758):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
  ```

  **C implementation:** [html_input_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-199)

  Source: [html_input_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-192) · [html_input_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30749)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fda0491e39f2897).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:20 (libdom: dom_html_input_element_get_default_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30749)

- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30675)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30675):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
  ```

  **C implementation:** [html_input_element.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-110)

  Source: [html_input_element.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-103) · [html_input_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-65) · [LMX adapter: document.lm2:30666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30666)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cd56a0038463e07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:65 (libdom: dom_html_input_element_get_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-65) · [LMX adapter: document.lm2:30666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30666)

- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30700)

  **Call shape [`dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30700):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_form(input_input input_form)
  ```

  **C implementation:** [html_input_element.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-444)

  Source: [html_input_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-32) · [LMX adapter: document.lm2:30693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30693)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0d3f24070fdf8bbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:32 (libdom: dom_html_input_element_get_form)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-32) · [LMX adapter: document.lm2:30693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30693)

- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30624)

  **Call shape [`dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L30624):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
  ```

  **C implementation:** [html_input_element.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-430)

  Source: [html_input_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-71) · [LMX adapter: document.lm2:30617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30617)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8b4940db58b1269).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:71 (libdom: dom_html_input_element_get_max_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-71) · [LMX adapter: document.lm2:30617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30617)

- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30769)

  **Call shape [`dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30769):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_name(input_input input_name)
  ```

  **Macro-generated implementation:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-397) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-77) · [LMX adapter: document.lm2:30762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30762)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9c637c65ca4e62b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:77 (libdom: dom_html_input_element_get_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-77) · [LMX adapter: document.lm2:30762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30762)

- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30688)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L30688):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
  ```

  **C implementation:** [html_input_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-138)

  Source: [html_input_element.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-131) · [html_input_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-83) · [LMX adapter: document.lm2:30679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30679)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ede9d40d39a46322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:83 (libdom: dom_html_input_element_get_read_only)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-83) · [LMX adapter: document.lm2:30679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30679)

- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30612)

  **Call shape [`dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30612):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_size(input_input input_size)
  ```

  **C implementation:** [html_input_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-403)

  Source: [html_input_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-89) · [LMX adapter: document.lm2:30605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30605)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebd2ef10d7ef2f3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:89 (libdom: dom_html_input_element_get_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-89) · [LMX adapter: document.lm2:30605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30605)

- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30780)

  **Call shape [`dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L30780):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_src(input_input input_src)
  ```

  **Macro-generated implementation:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-398) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-95) · [LMX adapter: document.lm2:30773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30773)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6c7d45c526673c73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:95 (libdom: dom_html_input_element_get_src)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-95) · [LMX adapter: document.lm2:30773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30773)

- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30635)

  **Call shape [`dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30635):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
  ```

  **C implementation:** [html_input_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-416)

  Source: [html_input_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-101) · [LMX adapter: document.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30628)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_722e2265af08847f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:101 (libdom: dom_html_input_element_get_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-101) · [LMX adapter: document.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30628)

- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30791)

  **Call shape [`dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30791):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_type(input_input input_type)
  ```

  **Macro-generated implementation:** [html_input_element.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-399) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-107) · [LMX adapter: document.lm2:30784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30784)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8455057e974dcab1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:107 (libdom: dom_html_input_element_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-107) · [LMX adapter: document.lm2:30784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30784)

- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30802)

  **Call shape [`dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L30802):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
  ```

  **Macro-generated implementation:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-400) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-110) · [LMX adapter: document.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30795)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_401414b6842cf83e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:110 (libdom: dom_html_input_element_get_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-110) · [LMX adapter: document.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30795)

- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30813)

  **Call shape [`dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30813):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_value(input_input input_value)
  ```

  **Macro-generated implementation:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-401) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-116) · [LMX adapter: document.lm2:30806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30806)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ef69e3801d2bf568).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:116 (libdom: dom_html_input_element_get_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-116) · [LMX adapter: document.lm2:30806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30806)

- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36760)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L36760):**

  ```lm2
  document\dom\libdom\dom_html_input_element_select(input_ele)
  ```

  **C implementation:** [html_input_element.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-509)

  Source: [html_input_element.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-503) · [html_input_element.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-124) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0cdcd96195f1c242).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:124 (libdom: dom_html_input_element_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-124) · [LMX adapter: document.lm2:36732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36732)

- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30510)

  **Call shape [`dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L30510):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
  ```

  **Macro-generated implementation:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-393) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-38) · [LMX adapter: document.lm2:30503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30503)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_676c5496b7514b67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:38 (libdom: dom_html_input_element_set_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-38) · [LMX adapter: document.lm2:30503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30503)

- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30521)

  **Call shape [`dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30521):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
  ```

  **Macro-generated implementation:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-394) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-44) · [LMX adapter: document.lm2:30514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30514)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36d7faa55b8e6f22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:44 (libdom: dom_html_input_element_set_access_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-44) · [LMX adapter: document.lm2:30514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30514)

- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30532)

  **Call shape [`dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30532):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_align(input_input input_align)
  ```

  **Macro-generated implementation:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-395) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-50) · [LMX adapter: document.lm2:30525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30525)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_482d13d40748a60b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:50 (libdom: dom_html_input_element_set_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-50) · [LMX adapter: document.lm2:30525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30525)

- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30543)

  **Call shape [`dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L30543):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
  ```

  **Macro-generated implementation:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-396) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-56) · [LMX adapter: document.lm2:30536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30536)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d966aa62c648f77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:56 (libdom: dom_html_input_element_set_alt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-56) · [LMX adapter: document.lm2:30536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30536)

- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30459)

  Set the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L30459):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
  ```

  **C implementation:** [html_input_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-185)

  Source: [html_input_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-178) · [html_input_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-62) · [LMX adapter: document.lm2:30450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30450)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2425e0d08692d18a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:62 (libdom: dom_html_input_element_set_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-62) · [LMX adapter: document.lm2:30450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30450)

- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30472)

  Set the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L30472):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
  ```

  **C implementation:** [html_input_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-254)

  Source: [html_input_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-247) · [html_input_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-29) · [LMX adapter: document.lm2:30463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30463)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2ec129e88aa6052e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:29 (libdom: dom_html_input_element_set_default_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-29) · [LMX adapter: document.lm2:30463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30463)

- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30556)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L30556):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
  ```

  **C implementation:** [html_input_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-217)

  Source: [html_input_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-210) · [html_input_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30547)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8f4bc41b617746d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:23 (libdom: dom_html_input_element_set_default_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30547)

- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30485)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30485):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
  ```

  **C implementation:** [html_input_element.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-124)

  Source: [html_input_element.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-117) · [html_input_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-68) · [LMX adapter: document.lm2:30476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30476)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_931ef66083aee89a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:68 (libdom: dom_html_input_element_set_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-68) · [LMX adapter: document.lm2:30476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30476)

- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30825)

  **Call shape [`dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L30825):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
  ```

  **C implementation:** [html_input_element.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-437)

  Source: [html_input_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-74) · [LMX adapter: document.lm2:30818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30818)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4758bbbf1a5d2fb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:74 (libdom: dom_html_input_element_set_max_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-74) · [LMX adapter: document.lm2:30818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30818)

- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30567)

  **Call shape [`dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30567):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_name(input_input input_name)
  ```

  **Macro-generated implementation:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-397) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-80) · [LMX adapter: document.lm2:30560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30560)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b902b24ebb479cfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:80 (libdom: dom_html_input_element_set_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-80) · [LMX adapter: document.lm2:30560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30560)

- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30498)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L30498):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
  ```

  **C implementation:** [html_input_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-152)

  Source: [html_input_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-145) · [html_input_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-86) · [LMX adapter: document.lm2:30489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30489)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_33674863fbfd973e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:86 (libdom: dom_html_input_element_set_read_only)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-86) · [LMX adapter: document.lm2:30489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30489)

- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30445)

  **Call shape [`dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30445):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_size(input_input input_size)
  ```

  <a id="worked-capi_d638dec61d6b0114"></a>
  **LMX example · `dom_html_input_element_set_size`**

  Call `dom_html_input_element_set_size` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_input_element_set_size(input size)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_input_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-410)

  Source: [html_input_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-92) · [LMX adapter: document.lm2:30438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30438)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d638dec61d6b0114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:92 (libdom: dom_html_input_element_set_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-92) · [LMX adapter: document.lm2:30438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30438)

- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30578)

  **Call shape [`dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L30578):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_src(input_input input_src)
  ```

  **Macro-generated implementation:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-398) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-98) · [LMX adapter: document.lm2:30571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30571)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b69e9358d3491e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:98 (libdom: dom_html_input_element_set_src)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-98) · [LMX adapter: document.lm2:30571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30571)

- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30836)

  **Call shape [`dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L30836):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
  ```

  **C implementation:** [html_input_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-423)

  Source: [html_input_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-104) · [LMX adapter: document.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30829)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_801c60260a23a4a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:104 (libdom: dom_html_input_element_set_tab_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-104) · [LMX adapter: document.lm2:30829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30829)

- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30589)

  **Call shape [`dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L30589):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
  ```

  **Macro-generated implementation:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-400) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-113) · [LMX adapter: document.lm2:30582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30582)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b16655879bbcc0ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:113 (libdom: dom_html_input_element_set_use_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-113) · [LMX adapter: document.lm2:30582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30582)

- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30600)

  **Call shape [`dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30600):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_value(input_input input_value)
  ```

  **Macro-generated implementation:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-401) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-119) · [LMX adapter: document.lm2:30593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30593)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3eeed90a8ad2a9a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_input_element.h:119 (libdom: dom_html_input_element_set_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-119) · [LMX adapter: document.lm2:30593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30593)

### List selection

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name`, `text` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `value`, `form`, `name`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32854)

  Functions

  **Call shape [`dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L32854):**

  ```lm2
  document\dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
  ```

  **C implementation:** [html_select_element.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-637)

  Source: [html_select_element.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-636) · [html_select_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-75) · [LMX adapter: document.lm2:32843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32843)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0dbb77b8862760f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32838)

  The collection of OPTION elements of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L32838):**

  ```lm2
  document\dom\libdom\dom__html_select_element_get_options(input_ele input_col)
  ```

  **C implementation:** [html_select_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-483)

  Source: [html_select_element.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-476) · [html_select_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-43) · [LMX adapter: document.lm2:32829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32829)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30e61df7138c4ddc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9)

  **Call form `dom_html_opt_group_element_get_form`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [html_opt_group_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-18) · [LMX description: netsurf_extra_libdom.lmx:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libdom.lmx&lang=en#line-927)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L32080)

  Get the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L32080):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
  ```

  **C implementation:** [html_option_element.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-130)

  Source: [html_option_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-123) · [html_option_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-21) · [LMX adapter: document.lm2:32071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32071)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6064da74e61ddc54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32093)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32093):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
  ```

  **C implementation:** [html_option_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-281)

  Source: [html_option_element.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-274) · [html_option_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-33) · [LMX adapter: document.lm2:32084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32084)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_953bb1c777e43382).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32119)

  Public APIs

  **Call shape [`dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32119):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_form(input_option input_form)
  ```

  **C implementation:** [html_option_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-95)

  Source: [html_option_element.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-93) · [html_option_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-18) · [LMX adapter: document.lm2:32111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32111)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28613e4d7584f674).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L32066)

  Obtain the index of this option in its parent

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L32066):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_index(input_option input_index)
  ```

  **C implementation:** [html_option_element.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-255)

  Source: [html_option_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-248) · [html_option_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32057)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5a177184d7d8e78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32133)

  Get the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32133):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_label(input_option input_label)
  ```

  **C implementation:** [html_option_element.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-309)

  Source: [html_option_element.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-302) · [html_option_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-39) · [LMX adapter: document.lm2:32124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32124)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f37746753c57f07e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32106)

  Get the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L32106):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
  ```

  **C implementation:** [html_option_element.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-345)

  Source: [html_option_element.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-338) · [html_option_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-45) · [LMX adapter: document.lm2:32097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32097)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e42eb4232eee980).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32146)

  Get the text contained in the option

  **Result:** DOM_NO_ERR on success, appropriate error otherwise

  **Call shape [`dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32146):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_text(input_option input_text)
  ```

  **C implementation:** [html_option_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-241)

  Source: [html_option_element.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-234) · [html_option_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32137)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fc27b625ad228843).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32159)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32159):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_value(input_option input_value)
  ```

  **C implementation:** [html_option_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-373)

  Source: [html_option_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-366) · [html_option_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-51) · [LMX adapter: document.lm2:32150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32150)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebb5b5fc905c9d34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31999)

  Set the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31999):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
  ```

  **C implementation:** [html_option_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-145)

  Source: [html_option_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-138) · [html_option_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-24) · [LMX adapter: document.lm2:31990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31990)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_df040ba60c044e13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32012)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32012):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
  ```

  **C implementation:** [html_option_element.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-295)

  Source: [html_option_element.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-288) · [html_option_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-36) · [LMX adapter: document.lm2:32003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32003)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd1ee1bc775e5e4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L32039)

  Set the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L32039):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_label(input_option input_label)
  ```

  **C implementation:** [html_option_element.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-327)

  Source: [html_option_element.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-320) · [html_option_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-42) · [LMX adapter: document.lm2:32030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32030)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4eee432c9262df7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L32025)

  Set the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L32025):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
  ```

  **C implementation:** [html_option_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-359)

  Source: [html_option_element.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-352) · [html_option_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-48) · [LMX adapter: document.lm2:32016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32016)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19b85361600d53a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32052)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32052):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_value(input_option input_value)
  ```

  **C implementation:** [html_option_element.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-402)

  Source: [html_option_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-395) · [html_option_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-54) · [LMX adapter: document.lm2:32043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32043)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e97334399bfadd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32189)

  Get the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L32189):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_get_length(input_col input_len)
  ```

  **C implementation:** [html_options_collection.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-97)

  Source: [html_options_collection.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-90) · [html_options_collection.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-18) · [LMX adapter: document.lm2:32180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32180)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9cd26c0e24f905c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32219)

  Get the node with certain index

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32219):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
  ```

  **C implementation:** [html_options_collection.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-128)

  Source: [html_options_collection.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-120) · [html_options_collection.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-22) · [LMX adapter: document.lm2:32208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32208)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efc58562932d9a07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32175)

  Get the node in the collection according name

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L32175):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
  ```

  **C implementation:** [html_options_collection.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-142)

  Source: [html_options_collection.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-134) · [html_options_collection.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-25) · [LMX adapter: document.lm2:32164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_01728e8500111ac8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36770)

  Claim a reference on this collection

  **Call shape [`dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36770):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_ref(input_col)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  col  The collection object

  </details>

  **C implementation:** [html_options_collection.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-219)

  Source: [html_options_collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-214) · [html_options_collection.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-29) · [LMX adapter: document.lm2:36765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36765)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d182eee94abb5bfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32203)

  Set the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32203):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_set_length(input_col input_len)
  ```

  **C implementation:** [html_options_collection.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-110)

  Source: [html_options_collection.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-103) · [html_options_collection.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-20) · [LMX adapter: document.lm2:32194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32194)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f4baafd8a6c2be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36776)

  Relese a reference on this collection

  **Call shape [`dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36776):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_unref(input_col)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  col  The collection object

  </details>

  **C implementation:** [html_options_collection.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-232)

  Source: [html_options_collection.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-227) · [html_options_collection.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-30) · [LMX adapter: document.lm2:36765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36765)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c8e692e399103c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36970)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36970):**

  ```lm2
  document\dom\libdom\dom_html_select_element_blur(input_ele)
  ```

  **C implementation:** [html_select_element.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-693)

  Source: [html_select_element.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-687) · [html_select_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-84) · [LMX adapter: document.lm2:36963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36963)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ae2fef6cdc3bf79b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36977)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36977):**

  ```lm2
  document\dom\libdom\dom_html_select_element_focus(input_ele)
  ```

  **C implementation:** [html_select_element.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-713)

  Source: [html_select_element.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-707) · [html_select_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-85) · [LMX adapter: document.lm2:36963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36963)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bff1061d97c5f181).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32757)

  Whether this element is disabled

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32757):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_select_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-497)

  Source: [html_select_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-490) · [html_select_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-50) · [LMX adapter: document.lm2:32748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32748)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f6e2d958cf0e1ec0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32784)

  Get the form associated with a select

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L32784):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_select_element.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-465)

  Source: [html_select_element.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-458) · [html_select_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-40) · [LMX adapter: document.lm2:32775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32775)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2700b8990220d450).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32868)

  Get the number of options in this select element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L32868):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_length(input_ele input_len)
  ```

  **C implementation:** [html_select_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-423)

  Source: [html_select_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-416) · [html_select_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-35) · [LMX adapter: document.lm2:32859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32859)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7dab384888552642).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32770)

  Whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L32770):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
  ```

  **C implementation:** [html_select_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-525)

  Source: [html_select_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-518) · [html_select_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-55) · [LMX adapter: document.lm2:32761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32761)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a40ba97213a57e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32798)

  Get the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L32798):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_name(input_ele input_name)
  ```

  **C implementation:** [html_select_element.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-553)

  Source: [html_select_element.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-546) · [html_select_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-60) · [LMX adapter: document.lm2:32789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32789)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_dbd2c5732153f61c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32717)

  Get the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32717):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
  ```

  **C implementation:** [html_select_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-206)

  Source: [html_select_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-199) · [html_select_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-25) · [LMX adapter: document.lm2:32708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32708)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2db8606d1ad09627).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32730)

  Get the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L32730):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_size(input_ele input_size)
  ```

  **C implementation:** [html_select_element.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-586)

  Source: [html_select_element.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-579) · [html_select_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-65) · [LMX adapter: document.lm2:32721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32721)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2f7aac0e6793d12e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32743)

  Get the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32743):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
  ```

  **C implementation:** [html_select_element.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-614)

  Source: [html_select_element.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-607) · [html_select_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-70) · [LMX adapter: document.lm2:32734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32734)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c3174129deb0c8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32811)

  Get the type of selection control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32811):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_type(input_ele input_type)
  ```

  **C implementation:** [html_select_element.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-180)

  Source: [html_select_element.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-173) · [html_select_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-22) · [LMX adapter: document.lm2:32802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32802)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4f5fb370fb547a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32824)

  Get the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L32824):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_value(input_ele input_value)
  ```

  **C implementation:** [html_select_element.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-303)

  Source: [html_select_element.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-296) · [html_select_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32815)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7b009e187169dd64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32615)

  **Call shape [`dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32615):**

  ```lm2
  document\dom\libdom\dom_html_select_element_remove(input_ele input_index)
  ```

  **C implementation:** [html_select_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-650)

  Source: [html_select_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-82) · [LMX adapter: document.lm2:32608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32608)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1c90ccabe7672af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32663)

  Set the disabled status of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32663):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_select_element.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-511)

  Source: [html_select_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-504) · [html_select_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-52) · [LMX adapter: document.lm2:32654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32654)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_313f2d68462bba87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32882)

  Set the number of options in this select element

  **Result:** DOM_NOT_SUPPORTED_ERR.

  todo: how to deal with set the len of the children option objects?

  **Call shape [`dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32882):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_length(input_ele input_len)
  ```

  **C implementation:** [html_select_element.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-449)

  Source: [html_select_element.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-440) · [html_select_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-37) · [LMX adapter: document.lm2:32873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32873)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9459654aa2d4df38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32676)

  Set whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L32676):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
  ```

  **C implementation:** [html_select_element.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-539)

  Source: [html_select_element.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-532) · [html_select_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-57) · [LMX adapter: document.lm2:32667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32667)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aca48347373e92de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32690)

  Set the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L32690):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_name(input_ele input_name)
  ```

  **C implementation:** [html_select_element.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-569)

  Source: [html_select_element.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-562) · [html_select_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-62) · [LMX adapter: document.lm2:32681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32681)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_013cd27fd0d87091).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32623)

  Set the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32623):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
  ```

  **C implementation:** [html_select_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-264)

  Source: [html_select_element.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-257) · [html_select_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32608)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_687b7f7b915f167a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32636)

  Set the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32636):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_size(input_ele input_size)
  ```

  <a id="worked-capi_3d4d14ddae1d214d"></a>
  **LMX example · `dom_html_select_element_set_size`**

  Call `dom_html_select_element_set_size` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_select_element_set_size(ele size)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_select_element.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-600)

  Source: [html_select_element.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-593) · [html_select_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-67) · [LMX adapter: document.lm2:32627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32627)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d4d14ddae1d214d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32649)

  Set the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32649):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
  ```

  **C implementation:** [html_select_element.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-628)

  Source: [html_select_element.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-621) · [html_select_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-72) · [LMX adapter: document.lm2:32640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32640)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50893561f482bab5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32703)

  Set the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32703):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_value(input_ele input_value)
  ```

  **C implementation:** [html_select_element.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-363)

  Source: [html_select_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-356) · [html_select_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-32) · [LMX adapter: document.lm2:32694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32694)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63bb3f731f5c16d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Multiline text

| Arguments | Meaning and use |
| --- | --- |
| `text_area`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `default_value`, `form`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36814)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L36814):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_blur(input_ele)
  ```

  **C implementation:** [html_text_area_element.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-470)

  Source: [html_text_area_element.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-464) · [html_text_area_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-78) · [LMX adapter: document.lm2:36807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36807)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5834803e39f58b3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36821)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L36821):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_focus(input_ele)
  ```

  **C implementation:** [html_text_area_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-490)

  Source: [html_text_area_element.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-484) · [html_text_area_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-79) · [LMX adapter: document.lm2:36807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36807)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_58fa931c5f79750b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34309)

  **Call shape [`dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34309):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-388) · [macro body: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-351)

  Source: [html_text_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-27) · [LMX adapter: document.lm2:34302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34302)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a4c98494b4f54d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34236)

  **Call shape [`dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L34236):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
  ```

  **C implementation:** [html_text_area_element.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-417)

  Source: [html_text_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-39) · [LMX adapter: document.lm2:34229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34229)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5b12ee2bdf69728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34322)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L34322):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
  ```

  **C implementation:** [html_text_area_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-171)

  Source: [html_text_area_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-164) · [html_text_area_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-18) · [LMX adapter: document.lm2:34313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34313)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e6ccc14cba74d18b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34272)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34272):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
  ```

  **C implementation:** [html_text_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-115)

  Source: [html_text_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-108) · [html_text_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-33) · [LMX adapter: document.lm2:34263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34263)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_849548b24122d699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34297)

  **Call shape [`dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34297):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
  ```

  **C implementation:** [html_text_area_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-445)

  Source: [html_text_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-24) · [LMX adapter: document.lm2:34290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34290)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e0f4f75a52870ea2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34333)

  **Call shape [`dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34333):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-389) · [macro body: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-351)

  Source: [html_text_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-51) · [LMX adapter: document.lm2:34326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34326)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2aadcf3288c98bc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34285)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L34285):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
  ```

  **C implementation:** [html_text_area_element.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-143)

  Source: [html_text_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-136) · [html_text_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-57) · [LMX adapter: document.lm2:34276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34276)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1dffd820ec8353b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34247)

  **Call shape [`dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34247):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
  ```

  <a id="worked-capi_f87ca8e1ec325103"></a>
  **LMX example · `dom_html_text_area_element_get_rows`**

  Call `dom_html_text_area_element_get_rows` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_text_area_element_get_rows(text_area rows)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_text_area_element.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-431)

  Source: [html_text_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-45) · [LMX adapter: document.lm2:34240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34240)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f87ca8e1ec325103).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34258)

  **Call shape [`dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34258):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
  ```

  **C implementation:** [html_text_area_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-403)

  Source: [html_text_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-63) · [LMX adapter: document.lm2:34251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34251)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9a15595e2059bbaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34344)

  **Call shape [`dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L34344):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
  ```

  **C implementation:** [html_text_area_element.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-391)

  Source: [html_text_area_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-69) · [LMX adapter: document.lm2:34337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34337)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff68915e4fa87800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34357)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L34357):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
  ```

  **C implementation:** [html_text_area_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-221)

  Source: [html_text_area_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-214) · [html_text_area_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-72) · [LMX adapter: document.lm2:34348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34348)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08a066ac532aea5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36828)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L36828):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_select(input_ele)
  ```

  **C implementation:** [html_text_area_element.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-510)

  Source: [html_text_area_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-504) · [html_text_area_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-80) · [LMX adapter: document.lm2:36807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36807)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1ba941f6b32a98c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34187)

  **Call shape [`dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34187):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-388) · [macro body: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-368)

  Source: [html_text_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-30) · [LMX adapter: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34180)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3ced66a9ef5ea515).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34369)

  **Call shape [`dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L34369):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
  ```

  **C implementation:** [html_text_area_element.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-424)

  Source: [html_text_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-42) · [LMX adapter: document.lm2:34362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34362)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2671760ae9a61793).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34200)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L34200):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
  ```

  **C implementation:** [html_text_area_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-199)

  Source: [html_text_area_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-192) · [html_text_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-21) · [LMX adapter: document.lm2:34191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34191)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebf24f00a2147ff0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34162)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L34162):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
  ```

  **C implementation:** [html_text_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-129)

  Source: [html_text_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-122) · [html_text_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-36) · [LMX adapter: document.lm2:34153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34153)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db061440ab21df20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34211)

  **Call shape [`dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34211):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-389) · [macro body: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-368)

  Source: [html_text_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-54) · [LMX adapter: document.lm2:34204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34204)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5fd45fda6412908).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34175)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L34175):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
  ```

  **C implementation:** [html_text_area_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-157)

  Source: [html_text_area_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-150) · [html_text_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-60) · [LMX adapter: document.lm2:34166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34166)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9063d959d5bb97d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34380)

  **Call shape [`dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L34380):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
  ```

  **C implementation:** [html_text_area_element.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-438)

  Source: [html_text_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-48) · [LMX adapter: document.lm2:34373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34373)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49fdcdefee9fc2d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34391)

  **Call shape [`dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L34391):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
  ```

  **C implementation:** [html_text_area_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-410)

  Source: [html_text_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-66) · [LMX adapter: document.lm2:34384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34384)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b867f43a4314063).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34224)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L34224):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
  ```

  **C implementation:** [html_text_area_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-254)

  Source: [html_text_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-247) · [html_text_area_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-75) · [LMX adapter: document.lm2:34215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34215)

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

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35226)

  **Call shape [`dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L35226):**

  ```lm2
  document\dom\libdom\dom_document_get_input_encoding(input_doc input_result)
  ```

  **Implementation in header:** [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-323) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  Source: [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-323) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e4bf9ae39c65aa6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29298)

  **Call shape [`dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L29298):**

  ```lm2
  document\dom\libdom\dom_html_document_get_forms(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-160) · [LMX adapter: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29279)

  Source: [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-160) · [LMX adapter: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29279)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_758854657d378332).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29348)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29348):**

  ```lm2
  document\dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_fieldset_element.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=en#line-155)

  Source: [html_fieldset_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=en#line-147) · [html_fieldset_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_fieldset_element.h&lang=en#line-21) · [LMX adapter: document.lm2:29339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29339)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2be6f0c4f588a55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30874)

  Get the form element which contains this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30874):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_isindex_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-195)

  Source: [html_isindex_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-188) · [html_isindex_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30865)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47daf23bcb4b4c70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30923)

  **Call shape [`dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30923):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
  ```

  **Macro-generated implementation:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-217) · [macro body: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-181)

  Source: [html_label_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-19) · [LMX adapter: document.lm2:30916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30916)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8be4cbea49bd8977).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30911)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30911):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_form(input_ele input_form)
  ```

  <a id="worked-capi_b42e50bc2d8e7d76"></a>
  **LMX example · `dom_html_label_element_get_form`**

  Call `dom_html_label_element_get_form` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_label_element_get_form(ele form)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_label_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-152)

  Source: [html_label_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-145) · [html_label_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-29) · [LMX adapter: document.lm2:30902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30902)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b42e50bc2d8e7d76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30934)

  **Call shape [`dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L30934):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
  ```

  **Macro-generated implementation:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-218) · [macro body: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-181)

  Source: [html_label_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-24) · [LMX adapter: document.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30927)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_21dc87df11428144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30886)

  **Call shape [`dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L30886):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
  ```

  **Macro-generated implementation:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-217) · [macro body: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-198)

  Source: [html_label_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-21) · [LMX adapter: document.lm2:30879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30879)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_726bcc992c9cba30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30897)

  **Call shape [`dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L30897):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
  ```

  **Macro-generated implementation:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-218) · [macro body: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-198)

  Source: [html_label_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30890)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9665f8ece46a1e88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30971)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30971):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_legend_element.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-96)

  Source: [html_legend_element.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-89) · [html_legend_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-19) · [LMX adapter: document.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30962)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c64015770f9fc4ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31679)

  **Call shape [`dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31679):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_object_element.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-260)

  Source: [html_object_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-21) · [LMX adapter: document.lm2:31672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31672)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63617727dbe9cafd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: html_object_element.h:21 (libdom: dom_html_object_element_get_form)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-21) · [LMX adapter: document.lm2:31672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31672)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
