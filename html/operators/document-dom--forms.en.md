# Forms and input controls

Forms and input controls — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-forms"></a>
## Forms and input controls

Form controls store values, selection state and availability. Input, select, textarea and button expose their own properties; get reads a property and set changes it.

### Forms and their options

| Arguments | Meaning and use |
| --- | --- |
| `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `col`, `len` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document.dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28523)

  **Call shape [`dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28523):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
  ```

  **Macro-generated implementation:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-246) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-23) · [LMX adapter: document.lm2:28516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28516)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf7f068a88a7bdf1).

  <a id="reading-method-capi_cf7f068a88a7bdf1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L28534)

  **Call shape [`dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L28534):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_action(input_ele input_action)
  ```

  **Macro-generated implementation:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-247) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-29) · [LMX adapter: document.lm2:28527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28527)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_511731d00cf621d7).

  <a id="reading-method-capi_511731d00cf621d7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L28581)

  Get the form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L28581):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
  ```

  **C implementation:** [html_form_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-169)

  Source: [html_form_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-162) · [html_form_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-18) · [LMX adapter: document.lm2:28572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28572)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1687bde682a20db7).

  <a id="reading-method-capi_1687bde682a20db7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L28545)

  **Call shape [`dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L28545):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
  ```

  **Macro-generated implementation:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-248) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-35) · [LMX adapter: document.lm2:28538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28538)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb84e603a43c6775).

  <a id="reading-method-capi_bb84e603a43c6775"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L28595)

  Get the number of form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L28595):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_length(input_ele input_len)
  ```

  <a id="worked-capi_28592d1167b2e5cd"></a>
  **LMX example · `dom_html_form_element_get_length`**

  Call `dom_html_form_element_get_length` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_form_element_get_length(ele len)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_form_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-189)

  Source: [html_form_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-182) · [html_form_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28586)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28592d1167b2e5cd).

  <a id="reading-method-capi_28592d1167b2e5cd"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L28556)

  **Call shape [`dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L28556):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_method(input_ele input_method)
  ```

  **Macro-generated implementation:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-249) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-41) · [LMX adapter: document.lm2:28549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28549)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_de9e437feb9669e9).

  <a id="reading-method-capi_de9e437feb9669e9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28567)

  **Call shape [`dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28567):**

  ```lm2
  document.dom\libdom\dom_html_form_element_get_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-250) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-47) · [LMX adapter: document.lm2:28560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28560)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_748cf4e2c7674602).

  <a id="reading-method-capi_748cf4e2c7674602"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L35724)

  Reset this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L35724):**

  ```lm2
  document.dom\libdom\dom_html_form_element_reset(input_ele)
  ```

  **C implementation:** [html_form_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-281)

  Source: [html_form_element.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-275) · [html_form_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-54) · [LMX adapter: document.lm2:35717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35717)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4caa5f9232517cf).

  <a id="reading-method-capi_a4caa5f9232517cf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28467)

  **Call shape [`dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28467):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
  ```

  **Macro-generated implementation:** [html_form_element.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-246) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-26) · [LMX adapter: document.lm2:28460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28460)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c246d2a418376b82).

  <a id="reading-method-capi_c246d2a418376b82"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L28478)

  **Call shape [`dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L28478):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_action(input_ele input_action)
  ```

  **Macro-generated implementation:** [html_form_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-247) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-32) · [LMX adapter: document.lm2:28471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28471)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85ae3ed7f4bade9e).

  <a id="reading-method-capi_85ae3ed7f4bade9e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L28489)

  **Call shape [`dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L28489):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
  ```

  **Macro-generated implementation:** [html_form_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-248) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-38) · [LMX adapter: document.lm2:28482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28482)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7cbdae01e628c791).

  <a id="reading-method-capi_7cbdae01e628c791"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L28500)

  **Call shape [`dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L28500):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_method(input_ele input_method)
  ```

  **Macro-generated implementation:** [html_form_element.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-249) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-44) · [LMX adapter: document.lm2:28493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28493)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_149d134424d6c3e6).

  <a id="reading-method-capi_149d134424d6c3e6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28511)

  **Call shape [`dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28511):**

  ```lm2
  document.dom\libdom\dom_html_form_element_set_target(input_ele input_target)
  ```

  **Macro-generated implementation:** [html_form_element.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-250) · [macro body: html_form_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-211)

  Source: [html_form_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-50) · [LMX adapter: document.lm2:28504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28504)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9abb2c28aa279855).

  <a id="reading-method-capi_9abb2c28aa279855"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L35731)

  Submit this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L35731):**

  ```lm2
  document.dom\libdom\dom_html_form_element_submit(input_ele)
  ```

  **C implementation:** [html_form_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-259)

  Source: [html_form_element.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_form_element.c&lang=en#line-253) · [html_form_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_form_element.h&lang=en#line-53) · [LMX adapter: document.lm2:35717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35717)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c78042ced323cd5e).

  <a id="reading-method-capi_c78042ced323cd5e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Input and button

| Arguments | Meaning and use |
| --- | --- |
| `input`, `button`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `form`, `type`, `default_value` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document.dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27985)

  **Call shape [`dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27985):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
  ```

  **Macro-generated implementation:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-224) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-21) · [LMX adapter: document.lm2:27978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27978)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60208146b16e27cc).

  <a id="reading-method-capi_60208146b16e27cc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L27961)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L27961):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
  ```

  **C implementation:** [html_button_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-99)

  Source: [html_button_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-92) · [html_button_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-27) · [LMX adapter: document.lm2:27952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27952)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4dae1c164648a04e).

  <a id="reading-method-capi_4dae1c164648a04e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L27973)

  **Call shape [`dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L27973):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_form(input_button input_form)
  ```

  **C implementation:** [html_button_element.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-243)

  Source: [html_button_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-18) · [LMX adapter: document.lm2:27966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27966)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_539bd056c605830e).

  <a id="reading-method-capi_539bd056c605830e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27996)

  **Call shape [`dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27996):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_name(input_button input_name)
  ```

  **Macro-generated implementation:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-225) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-33) · [LMX adapter: document.lm2:27989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27989)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11e5d54dbb4f8cb7).

  <a id="reading-method-capi_11e5d54dbb4f8cb7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27947)

  **Call shape [`dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27947):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
  ```

  **C implementation:** [html_button_element.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-229)

  Source: [html_button_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-39) · [LMX adapter: document.lm2:27940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27940)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08c336c79b821f00).

  <a id="reading-method-capi_08c336c79b821f00"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28007)

  **Call shape [`dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L28007):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_type(input_button input_type)
  ```

  **Macro-generated implementation:** [html_button_element.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-226) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-45) · [LMX adapter: document.lm2:28000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28000)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f20f751dc5fc6f32).

  <a id="reading-method-capi_f20f751dc5fc6f32"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28018)

  **Call shape [`dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L28018):**

  ```lm2
  document.dom\libdom\dom_html_button_element_get_value(input_button input_value)
  ```

  **Macro-generated implementation:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-227) · [macro body: html_button_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-187)

  Source: [html_button_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-48) · [LMX adapter: document.lm2:28011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28011)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4949959d8f9c6872).

  <a id="reading-method-capi_4949959d8f9c6872"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27913)

  **Call shape [`dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27913):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
  ```

  **Macro-generated implementation:** [html_button_element.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-224) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-24) · [LMX adapter: document.lm2:27906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27906)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b16a01033af5df4).

  <a id="reading-method-capi_4b16a01033af5df4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L27901)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L27901):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
  ```

  **C implementation:** [html_button_element.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-113)

  Source: [html_button_element.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-106) · [html_button_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-30) · [LMX adapter: document.lm2:27892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27892)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e5d19e4905587996).

  <a id="reading-method-capi_e5d19e4905587996"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27924)

  **Call shape [`dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27924):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_name(input_button input_name)
  ```

  **Macro-generated implementation:** [html_button_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-225) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-36) · [LMX adapter: document.lm2:27917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27917)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5ea35bc137f167ca).

  <a id="reading-method-capi_5ea35bc137f167ca"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28030)

  **Call shape [`dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L28030):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
  ```

  **C implementation:** [html_button_element.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-236)

  Source: [html_button_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-42) · [LMX adapter: document.lm2:28023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28023)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5459ca240bfbbb7e).

  <a id="reading-method-capi_5459ca240bfbbb7e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L27935)

  **Call shape [`dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L27935):**

  ```lm2
  document.dom\libdom\dom_html_button_element_set_value(input_button input_value)
  ```

  **Macro-generated implementation:** [html_button_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-227) · [macro body: html_button_element.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_button_element.c&lang=en#line-204)

  Source: [html_button_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_button_element.h&lang=en#line-51) · [LMX adapter: document.lm2:27928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27928)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d57456a6152ba3e).

  <a id="reading-method-capi_8d57456a6152ba3e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35743)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35743):**

  ```lm2
  document.dom\libdom\dom_html_input_element_blur(input_ele)
  ```

  **C implementation:** [html_input_element.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-469)

  Source: [html_input_element.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-463) · [html_input_element.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-122) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35736)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55465c380e16d950).

  <a id="reading-method-capi_55465c380e16d950"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L35750)

  Click this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L35750):**

  ```lm2
  document.dom\libdom\dom_html_input_element_click(input_ele)
  ```

  **C implementation:** [html_input_element.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-529)

  Source: [html_input_element.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-523) · [html_input_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-125) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35736)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5814ba39534c6c3).

  <a id="reading-method-capi_f5814ba39534c6c3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35757)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35757):**

  ```lm2
  document.dom\libdom\dom_html_input_element_focus(input_ele)
  ```

  **C implementation:** [html_input_element.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-489)

  Source: [html_input_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-483) · [html_input_element.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-123) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35736)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6786063f49a1ee52).

  <a id="reading-method-capi_6786063f49a1ee52"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L29751)

  **Call shape [`dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L29751):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
  ```

  **Macro-generated implementation:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-393) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-35) · [LMX adapter: document.lm2:29744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29744)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ca57ad5a28fb272).

  <a id="reading-method-capi_7ca57ad5a28fb272"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29762)

  **Call shape [`dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29762):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
  ```

  **Macro-generated implementation:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-394) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-41) · [LMX adapter: document.lm2:29755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29755)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7153e33a136344b7).

  <a id="reading-method-capi_7153e33a136344b7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29773)

  **Call shape [`dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29773):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_align(input_input input_align)
  ```

  **Macro-generated implementation:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-395) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-47) · [LMX adapter: document.lm2:29766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29766)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_390a8211bc3367d0).

  <a id="reading-method-capi_390a8211bc3367d0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29784)

  **Call shape [`dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29784):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
  ```

  **Macro-generated implementation:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-396) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-53) · [LMX adapter: document.lm2:29777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29777)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_18f02fae6dd59242).

  <a id="reading-method-capi_18f02fae6dd59242"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L29688)

  Get the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L29688):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
  ```

  **C implementation:** [html_input_element.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-166)

  Source: [html_input_element.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-159) · [html_input_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-59) · [LMX adapter: document.lm2:29679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29679)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_382893322c54de57).

  <a id="reading-method-capi_382893322c54de57"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29701)

  Get the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29701):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
  ```

  **C implementation:** [html_input_element.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-239)

  Source: [html_input_element.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-232) · [html_input_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-26) · [LMX adapter: document.lm2:29692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29692)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d67032cc2a46a01).

  <a id="reading-method-capi_6d67032cc2a46a01"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L29797)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L29797):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
  ```

  **C implementation:** [html_input_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-199)

  Source: [html_input_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-192) · [html_input_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29788)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fda0491e39f2897).

  <a id="reading-method-capi_7fda0491e39f2897"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29714)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29714):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
  ```

  **C implementation:** [html_input_element.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-110)

  Source: [html_input_element.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-103) · [html_input_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-65) · [LMX adapter: document.lm2:29705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29705)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cd56a0038463e07).

  <a id="reading-method-capi_2cd56a0038463e07"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29739)

  **Call shape [`dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29739):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_form(input_input input_form)
  ```

  **C implementation:** [html_input_element.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-444)

  Source: [html_input_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-32) · [LMX adapter: document.lm2:29732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29732)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0d3f24070fdf8bbb).

  <a id="reading-method-capi_0d3f24070fdf8bbb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L29663)

  **Call shape [`dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L29663):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
  ```

  **C implementation:** [html_input_element.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-430)

  Source: [html_input_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-71) · [LMX adapter: document.lm2:29656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29656)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8b4940db58b1269).

  <a id="reading-method-capi_b8b4940db58b1269"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29808)

  **Call shape [`dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29808):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_name(input_input input_name)
  ```

  **Macro-generated implementation:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-397) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-77) · [LMX adapter: document.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29801)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9c637c65ca4e62b).

  <a id="reading-method-capi_e9c637c65ca4e62b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L29727)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L29727):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
  ```

  **C implementation:** [html_input_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-138)

  Source: [html_input_element.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-131) · [html_input_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-83) · [LMX adapter: document.lm2:29718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29718)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ede9d40d39a46322).

  <a id="reading-method-capi_ede9d40d39a46322"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29651)

  **Call shape [`dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29651):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_size(input_input input_size)
  ```

  **C implementation:** [html_input_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-403)

  Source: [html_input_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-89) · [LMX adapter: document.lm2:29644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29644)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebd2ef10d7ef2f3d).

  <a id="reading-method-capi_ebd2ef10d7ef2f3d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29819)

  **Call shape [`dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29819):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_src(input_input input_src)
  ```

  **Macro-generated implementation:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-398) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-95) · [LMX adapter: document.lm2:29812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29812)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6c7d45c526673c73).

  <a id="reading-method-capi_6c7d45c526673c73"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29674)

  **Call shape [`dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29674):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
  ```

  **C implementation:** [html_input_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-416)

  Source: [html_input_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-101) · [LMX adapter: document.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29667)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_722e2265af08847f).

  <a id="reading-method-capi_722e2265af08847f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29830)

  **Call shape [`dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29830):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_type(input_input input_type)
  ```

  **Macro-generated implementation:** [html_input_element.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-399) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-107) · [LMX adapter: document.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8455057e974dcab1).

  <a id="reading-method-capi_8455057e974dcab1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29841)

  **Call shape [`dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29841):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
  ```

  **Macro-generated implementation:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-400) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-110) · [LMX adapter: document.lm2:29834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29834)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_401414b6842cf83e).

  <a id="reading-method-capi_401414b6842cf83e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29852)

  **Call shape [`dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29852):**

  ```lm2
  document.dom\libdom\dom_html_input_element_get_value(input_input input_value)
  ```

  **Macro-generated implementation:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-401) · [macro body: html_input_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-356)

  Source: [html_input_element.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-116) · [LMX adapter: document.lm2:29845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29845)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ef69e3801d2bf568).

  <a id="reading-method-capi_ef69e3801d2bf568"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L35764)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L35764):**

  ```lm2
  document.dom\libdom\dom_html_input_element_select(input_ele)
  ```

  **C implementation:** [html_input_element.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-509)

  Source: [html_input_element.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-503) · [html_input_element.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-124) · [LMX adapter: document.lm2:35736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35736)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0cdcd96195f1c242).

  <a id="reading-method-capi_0cdcd96195f1c242"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L29549)

  **Call shape [`dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L29549):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
  ```

  **Macro-generated implementation:** [html_input_element.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-393) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-38) · [LMX adapter: document.lm2:29542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29542)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_676c5496b7514b67).

  <a id="reading-method-capi_676c5496b7514b67"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29560)

  **Call shape [`dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29560):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
  ```

  **Macro-generated implementation:** [html_input_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-394) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-44) · [LMX adapter: document.lm2:29553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29553)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36d7faa55b8e6f22).

  <a id="reading-method-capi_36d7faa55b8e6f22"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29571)

  **Call shape [`dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29571):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_align(input_input input_align)
  ```

  **Macro-generated implementation:** [html_input_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-395) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-50) · [LMX adapter: document.lm2:29564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29564)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_482d13d40748a60b).

  <a id="reading-method-capi_482d13d40748a60b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29582)

  **Call shape [`dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29582):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
  ```

  **Macro-generated implementation:** [html_input_element.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-396) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-56) · [LMX adapter: document.lm2:29575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29575)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d966aa62c648f77).

  <a id="reading-method-capi_6d966aa62c648f77"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L29498)

  Set the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L29498):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
  ```

  **C implementation:** [html_input_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-185)

  Source: [html_input_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-178) · [html_input_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-62) · [LMX adapter: document.lm2:29489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29489)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2425e0d08692d18a).

  <a id="reading-method-capi_2425e0d08692d18a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29511)

  Set the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29511):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
  ```

  **C implementation:** [html_input_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-254)

  Source: [html_input_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-247) · [html_input_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-29) · [LMX adapter: document.lm2:29502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29502)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2ec129e88aa6052e).

  <a id="reading-method-capi_2ec129e88aa6052e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L29595)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L29595):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
  ```

  **C implementation:** [html_input_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-217)

  Source: [html_input_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-210) · [html_input_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-23) · [LMX adapter: document.lm2:29586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29586)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8f4bc41b617746d9).

  <a id="reading-method-capi_8f4bc41b617746d9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29524)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29524):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
  ```

  **C implementation:** [html_input_element.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-124)

  Source: [html_input_element.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-117) · [html_input_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-68) · [LMX adapter: document.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_931ef66083aee89a).

  <a id="reading-method-capi_931ef66083aee89a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L29864)

  **Call shape [`dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L29864):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
  ```

  **C implementation:** [html_input_element.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-437)

  Source: [html_input_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-74) · [LMX adapter: document.lm2:29857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29857)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4758bbbf1a5d2fb2).

  <a id="reading-method-capi_4758bbbf1a5d2fb2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29606)

  **Call shape [`dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29606):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_name(input_input input_name)
  ```

  **Macro-generated implementation:** [html_input_element.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-397) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-80) · [LMX adapter: document.lm2:29599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29599)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b902b24ebb479cfd).

  <a id="reading-method-capi_b902b24ebb479cfd"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L29537)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L29537):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
  ```

  **C implementation:** [html_input_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-152)

  Source: [html_input_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-145) · [html_input_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-86) · [LMX adapter: document.lm2:29528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29528)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_33674863fbfd973e).

  <a id="reading-method-capi_33674863fbfd973e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29484)

  **Call shape [`dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29484):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_size(input_input input_size)
  ```

  <a id="worked-capi_d638dec61d6b0114"></a>
  **LMX example · `dom_html_input_element_set_size`**

  Call `dom_html_input_element_set_size` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_input_element_set_size(input size)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_input_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-410)

  Source: [html_input_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-92) · [LMX adapter: document.lm2:29477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29477)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d638dec61d6b0114).

  <a id="reading-method-capi_d638dec61d6b0114"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29617)

  **Call shape [`dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29617):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_src(input_input input_src)
  ```

  **Macro-generated implementation:** [html_input_element.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-398) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-98) · [LMX adapter: document.lm2:29610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29610)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b69e9358d3491e7).

  <a id="reading-method-capi_8b69e9358d3491e7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29875)

  **Call shape [`dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29875):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
  ```

  **C implementation:** [html_input_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-423)

  Source: [html_input_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-104) · [LMX adapter: document.lm2:29868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29868)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_801c60260a23a4a3).

  <a id="reading-method-capi_801c60260a23a4a3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29628)

  **Call shape [`dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29628):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
  ```

  **Macro-generated implementation:** [html_input_element.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-400) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-113) · [LMX adapter: document.lm2:29621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29621)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b16655879bbcc0ce).

  <a id="reading-method-capi_b16655879bbcc0ce"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29639)

  **Call shape [`dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29639):**

  ```lm2
  document.dom\libdom\dom_html_input_element_set_value(input_input input_value)
  ```

  **Macro-generated implementation:** [html_input_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-401) · [macro body: html_input_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_input_element.c&lang=en#line-373)

  Source: [html_input_element.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_input_element.h&lang=en#line-119) · [LMX adapter: document.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29632)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3eeed90a8ad2a9a5).

  <a id="reading-method-capi_3eeed90a8ad2a9a5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### List selection

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name`, `text` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `value`, `form`, `name`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document.dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L31892)

  Functions

  **Call shape [`dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L31892):**

  ```lm2
  document.dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
  ```

  **C implementation:** [html_select_element.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-637)

  Source: [html_select_element.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-636) · [html_select_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-75) · [LMX adapter: document.lm2:31882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31882)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0dbb77b8862760f5).

  <a id="reading-method-capi_0dbb77b8862760f5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L31877)

  The collection of OPTION elements of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L31877):**

  ```lm2
  document.dom\libdom\dom__html_select_element_get_options(input_ele input_col)
  ```

  **C implementation:** [html_select_element.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-483)

  Source: [html_select_element.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-476) · [html_select_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-43) · [LMX adapter: document.lm2:31868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31868)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30e61df7138c4ddc).

  <a id="reading-method-capi_30e61df7138c4ddc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9)

  **Call form `dom_html_opt_group_element_get_form`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [html_opt_group_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-18) · [LMX description: netsurf_extra_libdom.lmx:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libdom.lmx&lang=en#line-927)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9).

  <a id="reading-method-capi_ddccbd493f1616c9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31119)

  Get the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31119):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
  ```

  **C implementation:** [html_option_element.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-130)

  Source: [html_option_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-123) · [html_option_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-21) · [LMX adapter: document.lm2:31110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31110)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6064da74e61ddc54).

  <a id="reading-method-capi_6064da74e61ddc54"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31132)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31132):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
  ```

  **C implementation:** [html_option_element.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-281)

  Source: [html_option_element.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-274) · [html_option_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-33) · [LMX adapter: document.lm2:31123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31123)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_953bb1c777e43382).

  <a id="reading-method-capi_953bb1c777e43382"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31158)

  Public APIs

  **Call shape [`dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31158):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_form(input_option input_form)
  ```

  **C implementation:** [html_option_element.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-95)

  Source: [html_option_element.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-93) · [html_option_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-18) · [LMX adapter: document.lm2:31150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31150)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28613e4d7584f674).

  <a id="reading-method-capi_28613e4d7584f674"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31105)

  Obtain the index of this option in its parent

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L31105):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_index(input_option input_index)
  ```

  **C implementation:** [html_option_element.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-255)

  Source: [html_option_element.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-248) · [html_option_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-30) · [LMX adapter: document.lm2:31096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31096)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5a177184d7d8e78).

  <a id="reading-method-capi_c5a177184d7d8e78"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31172)

  Get the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31172):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_label(input_option input_label)
  ```

  **C implementation:** [html_option_element.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-309)

  Source: [html_option_element.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-302) · [html_option_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-39) · [LMX adapter: document.lm2:31163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31163)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f37746753c57f07e).

  <a id="reading-method-capi_f37746753c57f07e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L31145)

  Get the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L31145):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
  ```

  **C implementation:** [html_option_element.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-345)

  Source: [html_option_element.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-338) · [html_option_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-45) · [LMX adapter: document.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31136)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e42eb4232eee980).

  <a id="reading-method-capi_6e42eb4232eee980"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31185)

  Get the text contained in the option

  **Result:** DOM_NO_ERR on success, appropriate error otherwise

  **Call shape [`dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31185):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_text(input_option input_text)
  ```

  **C implementation:** [html_option_element.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-241)

  Source: [html_option_element.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-234) · [html_option_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-27) · [LMX adapter: document.lm2:31176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31176)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fc27b625ad228843).

  <a id="reading-method-capi_fc27b625ad228843"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31198)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31198):**

  ```lm2
  document.dom\libdom\dom_html_option_element_get_value(input_option input_value)
  ```

  **C implementation:** [html_option_element.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-373)

  Source: [html_option_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-366) · [html_option_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-51) · [LMX adapter: document.lm2:31189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31189)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebb5b5fc905c9d34).

  <a id="reading-method-capi_ebb5b5fc905c9d34"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31038)

  Set the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L31038):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
  ```

  **C implementation:** [html_option_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-145)

  Source: [html_option_element.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-138) · [html_option_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-24) · [LMX adapter: document.lm2:31029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31029)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_df040ba60c044e13).

  <a id="reading-method-capi_df040ba60c044e13"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31051)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31051):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
  ```

  **C implementation:** [html_option_element.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-295)

  Source: [html_option_element.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-288) · [html_option_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-36) · [LMX adapter: document.lm2:31042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31042)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd1ee1bc775e5e4f).

  <a id="reading-method-capi_fd1ee1bc775e5e4f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31078)

  Set the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L31078):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_label(input_option input_label)
  ```

  **C implementation:** [html_option_element.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-327)

  Source: [html_option_element.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-320) · [html_option_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-42) · [LMX adapter: document.lm2:31069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31069)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4eee432c9262df7).

  <a id="reading-method-capi_a4eee432c9262df7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31064)

  Set the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L31064):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
  ```

  **C implementation:** [html_option_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-359)

  Source: [html_option_element.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-352) · [html_option_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-48) · [LMX adapter: document.lm2:31055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31055)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19b85361600d53a0).

  <a id="reading-method-capi_19b85361600d53a0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31091)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31091):**

  ```lm2
  document.dom\libdom\dom_html_option_element_set_value(input_option input_value)
  ```

  **C implementation:** [html_option_element.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-402)

  Source: [html_option_element.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_option_element.c&lang=en#line-395) · [html_option_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_option_element.h&lang=en#line-54) · [LMX adapter: document.lm2:31082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31082)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e97334399bfadd4).

  <a id="reading-method-capi_3e97334399bfadd4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L31228)

  Get the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L31228):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_get_length(input_col input_len)
  ```

  **C implementation:** [html_options_collection.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-97)

  Source: [html_options_collection.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-90) · [html_options_collection.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-18) · [LMX adapter: document.lm2:31219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31219)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9cd26c0e24f905c).

  <a id="reading-method-capi_b9cd26c0e24f905c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L31258)

  Get the node with certain index

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L31258):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
  ```

  **C implementation:** [html_options_collection.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-128)

  Source: [html_options_collection.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-120) · [html_options_collection.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-22) · [LMX adapter: document.lm2:31247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31247)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efc58562932d9a07).

  <a id="reading-method-capi_efc58562932d9a07"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L31214)

  Get the node in the collection according name

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L31214):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
  ```

  **C implementation:** [html_options_collection.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-142)

  Source: [html_options_collection.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-134) · [html_options_collection.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-25) · [LMX adapter: document.lm2:31203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_01728e8500111ac8).

  <a id="reading-method-capi_01728e8500111ac8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L35774)

  Claim a reference on this collection

  **Call shape [`dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L35774):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_ref(input_col)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  col  The collection object

  </details>

  **C implementation:** [html_options_collection.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-219)

  Source: [html_options_collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-214) · [html_options_collection.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-29) · [LMX adapter: document.lm2:35769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35769)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d182eee94abb5bfe).

  <a id="reading-method-capi_d182eee94abb5bfe"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L31242)

  Set the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L31242):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_set_length(input_col input_len)
  ```

  **C implementation:** [html_options_collection.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-110)

  Source: [html_options_collection.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-103) · [html_options_collection.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-20) · [LMX adapter: document.lm2:31233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31233)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f4baafd8a6c2be).

  <a id="reading-method-capi_f2f4baafd8a6c2be"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L35780)

  Relese a reference on this collection

  **Call shape [`dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L35780):**

  ```lm2
  document.dom\libdom\dom_html_options_collection_unref(input_col)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  col  The collection object

  </details>

  **C implementation:** [html_options_collection.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-232)

  Source: [html_options_collection.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_options_collection.c&lang=en#line-227) · [html_options_collection.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_options_collection.h&lang=en#line-30) · [LMX adapter: document.lm2:35769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35769)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c8e692e399103c1).

  <a id="reading-method-capi_1c8e692e399103c1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35974)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35974):**

  ```lm2
  document.dom\libdom\dom_html_select_element_blur(input_ele)
  ```

  **C implementation:** [html_select_element.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-693)

  Source: [html_select_element.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-687) · [html_select_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-84) · [LMX adapter: document.lm2:35967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35967)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ae2fef6cdc3bf79b).

  <a id="reading-method-capi_ae2fef6cdc3bf79b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35981)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35981):**

  ```lm2
  document.dom\libdom\dom_html_select_element_focus(input_ele)
  ```

  **C implementation:** [html_select_element.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-713)

  Source: [html_select_element.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-707) · [html_select_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-85) · [LMX adapter: document.lm2:35967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35967)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bff1061d97c5f181).

  <a id="reading-method-capi_bff1061d97c5f181"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31796)

  Whether this element is disabled

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31796):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_select_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-497)

  Source: [html_select_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-490) · [html_select_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-50) · [LMX adapter: document.lm2:31787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31787)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f6e2d958cf0e1ec0).

  <a id="reading-method-capi_f6e2d958cf0e1ec0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31823)

  Get the form associated with a select

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31823):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_select_element.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-465)

  Source: [html_select_element.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-458) · [html_select_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-40) · [LMX adapter: document.lm2:31814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31814)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2700b8990220d450).

  <a id="reading-method-capi_2700b8990220d450"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L31906)

  Get the number of options in this select element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L31906):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_length(input_ele input_len)
  ```

  **C implementation:** [html_select_element.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-423)

  Source: [html_select_element.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-416) · [html_select_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-35) · [LMX adapter: document.lm2:31897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31897)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7dab384888552642).

  <a id="reading-method-capi_7dab384888552642"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L31809)

  Whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L31809):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
  ```

  **C implementation:** [html_select_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-525)

  Source: [html_select_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-518) · [html_select_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-55) · [LMX adapter: document.lm2:31800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31800)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a40ba97213a57e3).

  <a id="reading-method-capi_8a40ba97213a57e3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31837)

  Get the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31837):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_name(input_ele input_name)
  ```

  **C implementation:** [html_select_element.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-553)

  Source: [html_select_element.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-546) · [html_select_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-60) · [LMX adapter: document.lm2:31828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31828)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_dbd2c5732153f61c).

  <a id="reading-method-capi_dbd2c5732153f61c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31756)

  Get the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31756):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
  ```

  **C implementation:** [html_select_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-206)

  Source: [html_select_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-199) · [html_select_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-25) · [LMX adapter: document.lm2:31747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31747)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2db8606d1ad09627).

  <a id="reading-method-capi_2db8606d1ad09627"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L31769)

  Get the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L31769):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_size(input_ele input_size)
  ```

  **C implementation:** [html_select_element.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-586)

  Source: [html_select_element.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-579) · [html_select_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-65) · [LMX adapter: document.lm2:31760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31760)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2f7aac0e6793d12e).

  <a id="reading-method-capi_2f7aac0e6793d12e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31782)

  Get the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31782):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
  ```

  **C implementation:** [html_select_element.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-614)

  Source: [html_select_element.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-607) · [html_select_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-70) · [LMX adapter: document.lm2:31773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31773)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c3174129deb0c8f).

  <a id="reading-method-capi_9c3174129deb0c8f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31850)

  Get the type of selection control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31850):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_type(input_ele input_type)
  ```

  **C implementation:** [html_select_element.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-180)

  Source: [html_select_element.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-173) · [html_select_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-22) · [LMX adapter: document.lm2:31841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31841)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4f5fb370fb547a6).

  <a id="reading-method-capi_e4f5fb370fb547a6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31863)

  Get the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31863):**

  ```lm2
  document.dom\libdom\dom_html_select_element_get_value(input_ele input_value)
  ```

  **C implementation:** [html_select_element.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-303)

  Source: [html_select_element.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-296) · [html_select_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-30) · [LMX adapter: document.lm2:31854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31854)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7b009e187169dd64).

  <a id="reading-method-capi_7b009e187169dd64"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L31654)

  **Call shape [`dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L31654):**

  ```lm2
  document.dom\libdom\dom_html_select_element_remove(input_ele input_index)
  ```

  **C implementation:** [html_select_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-650)

  Source: [html_select_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-82) · [LMX adapter: document.lm2:31647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31647)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1c90ccabe7672af).

  <a id="reading-method-capi_f1c90ccabe7672af"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31702)

  Set the disabled status of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31702):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_select_element.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-511)

  Source: [html_select_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-504) · [html_select_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-52) · [LMX adapter: document.lm2:31693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31693)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_313f2d68462bba87).

  <a id="reading-method-capi_313f2d68462bba87"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L31920)

  Set the number of options in this select element

  **Result:** DOM_NOT_SUPPORTED_ERR.

  todo: how to deal with set the len of the children option objects?

  **Call shape [`dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L31920):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_length(input_ele input_len)
  ```

  **C implementation:** [html_select_element.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-449)

  Source: [html_select_element.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-440) · [html_select_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-37) · [LMX adapter: document.lm2:31911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31911)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9459654aa2d4df38).

  <a id="reading-method-capi_9459654aa2d4df38"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L31715)

  Set whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L31715):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
  ```

  **C implementation:** [html_select_element.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-539)

  Source: [html_select_element.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-532) · [html_select_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-57) · [LMX adapter: document.lm2:31706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31706)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aca48347373e92de).

  <a id="reading-method-capi_aca48347373e92de"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31729)

  Set the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31729):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_name(input_ele input_name)
  ```

  **C implementation:** [html_select_element.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-569)

  Source: [html_select_element.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-562) · [html_select_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-62) · [LMX adapter: document.lm2:31720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31720)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_013cd27fd0d87091).

  <a id="reading-method-capi_013cd27fd0d87091"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31662)

  Set the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31662):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
  ```

  **C implementation:** [html_select_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-264)

  Source: [html_select_element.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-257) · [html_select_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-27) · [LMX adapter: document.lm2:31647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31647)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_687b7f7b915f167a).

  <a id="reading-method-capi_687b7f7b915f167a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L31675)

  Set the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L31675):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_size(input_ele input_size)
  ```

  <a id="worked-capi_3d4d14ddae1d214d"></a>
  **LMX example · `dom_html_select_element_set_size`**

  Call `dom_html_select_element_set_size` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_select_element_set_size(ele size)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_select_element.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-600)

  Source: [html_select_element.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-593) · [html_select_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-67) · [LMX adapter: document.lm2:31666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31666)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d4d14ddae1d214d).

  <a id="reading-method-capi_3d4d14ddae1d214d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31688)

  Set the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31688):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
  ```

  **C implementation:** [html_select_element.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-628)

  Source: [html_select_element.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-621) · [html_select_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-72) · [LMX adapter: document.lm2:31679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31679)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50893561f482bab5).

  <a id="reading-method-capi_50893561f482bab5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31742)

  Set the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31742):**

  ```lm2
  document.dom\libdom\dom_html_select_element_set_value(input_ele input_value)
  ```

  **C implementation:** [html_select_element.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-363)

  Source: [html_select_element.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_select_element.c&lang=en#line-356) · [html_select_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_select_element.h&lang=en#line-32) · [LMX adapter: document.lm2:31733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31733)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63bb3f731f5c16d9).

  <a id="reading-method-capi_63bb3f731f5c16d9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Multiline text

| Arguments | Meaning and use |
| --- | --- |
| `text_area`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `default_value`, `form`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document.dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35818)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L35818):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_blur(input_ele)
  ```

  **C implementation:** [html_text_area_element.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-470)

  Source: [html_text_area_element.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-464) · [html_text_area_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-78) · [LMX adapter: document.lm2:35811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35811)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5834803e39f58b3d).

  <a id="reading-method-capi_5834803e39f58b3d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35825)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L35825):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_focus(input_ele)
  ```

  **C implementation:** [html_text_area_element.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-490)

  Source: [html_text_area_element.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-484) · [html_text_area_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-79) · [LMX adapter: document.lm2:35811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35811)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_58fa931c5f79750b).

  <a id="reading-method-capi_58fa931c5f79750b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33347)

  **Call shape [`dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33347):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-388) · [macro body: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-351)

  Source: [html_text_area_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-27) · [LMX adapter: document.lm2:33340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33340)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a4c98494b4f54d1).

  <a id="reading-method-capi_3a4c98494b4f54d1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L33274)

  **Call shape [`dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L33274):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
  ```

  **C implementation:** [html_text_area_element.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-417)

  Source: [html_text_area_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-39) · [LMX adapter: document.lm2:33267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33267)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5b12ee2bdf69728).

  <a id="reading-method-capi_c5b12ee2bdf69728"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L33360)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L33360):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
  ```

  **C implementation:** [html_text_area_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-171)

  Source: [html_text_area_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-164) · [html_text_area_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-18) · [LMX adapter: document.lm2:33351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33351)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e6ccc14cba74d18b).

  <a id="reading-method-capi_e6ccc14cba74d18b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L33310)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L33310):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
  ```

  **C implementation:** [html_text_area_element.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-115)

  Source: [html_text_area_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-108) · [html_text_area_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-33) · [LMX adapter: document.lm2:33301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33301)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_849548b24122d699).

  <a id="reading-method-capi_849548b24122d699"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L33335)

  **Call shape [`dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L33335):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
  ```

  **C implementation:** [html_text_area_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-445)

  Source: [html_text_area_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-24) · [LMX adapter: document.lm2:33328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33328)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e0f4f75a52870ea2).

  <a id="reading-method-capi_e0f4f75a52870ea2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33371)

  **Call shape [`dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33371):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-389) · [macro body: html_text_area_element.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-351)

  Source: [html_text_area_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-51) · [LMX adapter: document.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33364)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2aadcf3288c98bc1).

  <a id="reading-method-capi_2aadcf3288c98bc1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L33323)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L33323):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
  ```

  **C implementation:** [html_text_area_element.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-143)

  Source: [html_text_area_element.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-136) · [html_text_area_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-57) · [LMX adapter: document.lm2:33314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33314)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1dffd820ec8353b1).

  <a id="reading-method-capi_1dffd820ec8353b1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33285)

  **Call shape [`dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33285):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
  ```

  <a id="worked-capi_f87ca8e1ec325103"></a>
  **LMX example · `dom_html_text_area_element_get_rows`**

  Call `dom_html_text_area_element_get_rows` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_text_area_element_get_rows(text_area rows)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_text_area_element.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-431)

  Source: [html_text_area_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-45) · [LMX adapter: document.lm2:33278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33278)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f87ca8e1ec325103).

  <a id="reading-method-capi_f87ca8e1ec325103"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33296)

  **Call shape [`dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33296):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
  ```

  **C implementation:** [html_text_area_element.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-403)

  Source: [html_text_area_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-63) · [LMX adapter: document.lm2:33289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33289)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9a15595e2059bbaa).

  <a id="reading-method-capi_9a15595e2059bbaa"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33382)

  **Call shape [`dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33382):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
  ```

  **C implementation:** [html_text_area_element.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-391)

  Source: [html_text_area_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-69) · [LMX adapter: document.lm2:33375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33375)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff68915e4fa87800).

  <a id="reading-method-capi_ff68915e4fa87800"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L33395)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L33395):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
  ```

  **C implementation:** [html_text_area_element.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-221)

  Source: [html_text_area_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-214) · [html_text_area_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-72) · [LMX adapter: document.lm2:33386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33386)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08a066ac532aea5a).

  <a id="reading-method-capi_08a066ac532aea5a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L35832)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L35832):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_select(input_ele)
  ```

  **C implementation:** [html_text_area_element.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-510)

  Source: [html_text_area_element.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-504) · [html_text_area_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-80) · [LMX adapter: document.lm2:35811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35811)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1ba941f6b32a98c).

  <a id="reading-method-capi_d1ba941f6b32a98c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L33225)

  **Call shape [`dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L33225):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-388) · [macro body: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-368)

  Source: [html_text_area_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-30) · [LMX adapter: document.lm2:33218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33218)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3ced66a9ef5ea515).

  <a id="reading-method-capi_3ced66a9ef5ea515"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L33407)

  **Call shape [`dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L33407):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
  ```

  **C implementation:** [html_text_area_element.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-424)

  Source: [html_text_area_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-42) · [LMX adapter: document.lm2:33400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33400)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2671760ae9a61793).

  <a id="reading-method-capi_2671760ae9a61793"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L33238)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L33238):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
  ```

  **C implementation:** [html_text_area_element.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-199)

  Source: [html_text_area_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-192) · [html_text_area_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-21) · [LMX adapter: document.lm2:33229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33229)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebf24f00a2147ff0).

  <a id="reading-method-capi_ebf24f00a2147ff0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L33200)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L33200):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
  ```

  **C implementation:** [html_text_area_element.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-129)

  Source: [html_text_area_element.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-122) · [html_text_area_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-36) · [LMX adapter: document.lm2:33191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33191)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db061440ab21df20).

  <a id="reading-method-capi_db061440ab21df20"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33249)

  **Call shape [`dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33249):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
  ```

  **Macro-generated implementation:** [html_text_area_element.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-389) · [macro body: html_text_area_element.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-368)

  Source: [html_text_area_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-54) · [LMX adapter: document.lm2:33242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33242)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5fd45fda6412908).

  <a id="reading-method-capi_f5fd45fda6412908"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L33213)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L33213):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
  ```

  **C implementation:** [html_text_area_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-157)

  Source: [html_text_area_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-150) · [html_text_area_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-60) · [LMX adapter: document.lm2:33204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33204)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9063d959d5bb97d8).

  <a id="reading-method-capi_9063d959d5bb97d8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L33418)

  **Call shape [`dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L33418):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
  ```

  **C implementation:** [html_text_area_element.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-438)

  Source: [html_text_area_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-48) · [LMX adapter: document.lm2:33411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33411)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49fdcdefee9fc2d4).

  <a id="reading-method-capi_49fdcdefee9fc2d4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33429)

  **Call shape [`dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33429):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
  ```

  **C implementation:** [html_text_area_element.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-410)

  Source: [html_text_area_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-66) · [LMX adapter: document.lm2:33422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33422)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b867f43a4314063).

  <a id="reading-method-capi_2b867f43a4314063"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L33262)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L33262):**

  ```lm2
  document.dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
  ```

  **C implementation:** [html_text_area_element.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-254)

  Source: [html_text_area_element.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_text_area_element.c&lang=en#line-247) · [html_text_area_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_text_area_element.h&lang=en#line-75) · [LMX adapter: document.lm2:33253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33253)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1193afdccb8e0d41).

  <a id="reading-method-capi_1193afdccb8e0d41"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Labels, groups and supporting properties

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `form` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `html_for`, `col` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document.dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L34252)

  **Call shape [`dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L34252):**

  ```lm2
  document.dom\libdom\dom_document_get_input_encoding(input_doc input_result)
  ```

  **Implementation in header:** [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-323) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  Source: [document.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-323) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e4bf9ae39c65aa6).

  <a id="reading-method-capi_6e4bf9ae39c65aa6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L28337)

  **Call shape [`dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L28337):**

  ```lm2
  document.dom\libdom\dom_html_document_get_forms(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-160) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  Source: [html_document.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-160) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_758854657d378332).

  <a id="reading-method-capi_758854657d378332"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28387)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28387):**

  ```lm2
  document.dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_fieldset_element.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=en#line-155)

  Source: [html_fieldset_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_fieldset_element.c&lang=en#line-147) · [html_fieldset_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_fieldset_element.h&lang=en#line-21) · [LMX adapter: document.lm2:28378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28378)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2be6f0c4f588a55).

  <a id="reading-method-capi_f2be6f0c4f588a55"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29913)

  Get the form element which contains this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29913):**

  ```lm2
  document.dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_isindex_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-195)

  Source: [html_isindex_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-188) · [html_isindex_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=en#line-23) · [LMX adapter: document.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29904)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47daf23bcb4b4c70).

  <a id="reading-method-capi_47daf23bcb4b4c70"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29962)

  **Call shape [`dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29962):**

  ```lm2
  document.dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
  ```

  **Macro-generated implementation:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-217) · [macro body: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-181)

  Source: [html_label_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-19) · [LMX adapter: document.lm2:29955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29955)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8be4cbea49bd8977).

  <a id="reading-method-capi_8be4cbea49bd8977"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29950)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29950):**

  ```lm2
  document.dom\libdom\dom_html_label_element_get_form(input_ele input_form)
  ```

  <a id="worked-capi_b42e50bc2d8e7d76"></a>
  **LMX example · `dom_html_label_element_get_form`**

  Call `dom_html_label_element_get_form` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_label_element_get_form(ele form)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_label_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-152)

  Source: [html_label_element.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-145) · [html_label_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-29) · [LMX adapter: document.lm2:29941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29941)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b42e50bc2d8e7d76).

  <a id="reading-method-capi_b42e50bc2d8e7d76"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L29973)

  **Call shape [`dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L29973):**

  ```lm2
  document.dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
  ```

  **Macro-generated implementation:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-218) · [macro body: html_label_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-181)

  Source: [html_label_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-24) · [LMX adapter: document.lm2:29966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29966)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_21dc87df11428144).

  <a id="reading-method-capi_21dc87df11428144"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29925)

  **Call shape [`dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29925):**

  ```lm2
  document.dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
  ```

  **Macro-generated implementation:** [html_label_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-217) · [macro body: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-198)

  Source: [html_label_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-21) · [LMX adapter: document.lm2:29918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29918)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_726bcc992c9cba30).

  <a id="reading-method-capi_726bcc992c9cba30"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L29936)

  **Call shape [`dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L29936):**

  ```lm2
  document.dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
  ```

  **Macro-generated implementation:** [html_label_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-218) · [macro body: html_label_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_label_element.c&lang=en#line-198)

  Source: [html_label_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_label_element.h&lang=en#line-26) · [LMX adapter: document.lm2:29929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29929)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9665f8ece46a1e88).

  <a id="reading-method-capi_9665f8ece46a1e88"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30010)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30010):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_legend_element.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-96)

  Source: [html_legend_element.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-89) · [html_legend_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-19) · [LMX adapter: document.lm2:30001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30001)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c64015770f9fc4ec).

  <a id="reading-method-capi_c64015770f9fc4ec"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30718)

  **Call shape [`dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30718):**

  ```lm2
  document.dom\libdom\dom_html_object_element_get_form(input_ele input_form)
  ```

  **C implementation:** [html_object_element.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_object_element.c&lang=en#line-260)

  Source: [html_object_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_object_element.h&lang=en#line-21) · [LMX adapter: document.lm2:30711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30711)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63617727dbe9cafd).

  <a id="reading-method-capi_63617727dbe9cafd"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
