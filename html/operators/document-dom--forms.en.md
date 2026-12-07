# Forms and input controls

Forms and input controls — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L24451) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-forms"></a>
## Forms and input controls

Form controls store values, selection state and availability. Input, select, textarea and button expose their own properties; get reads a property and set changes it.

### Forms and their options

| Arguments | Meaning and use |
| --- | --- |
| `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `col`, `len` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28249)

  **Call shape [`dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28249):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_accept_charset(input_ele input_accept_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf7f068a88a7bdf1).

- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L28260)

  **Call shape [`dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L28260):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_action(input_ele input_action)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_511731d00cf621d7).

- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L28167)

  Get the form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L28167):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_elements(input_ele input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.c:162](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L162) · [html_form_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1687bde682a20db7).

- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L28271)

  **Call shape [`dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L28271):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_enctype(input_ele input_enctype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb84e603a43c6775).

- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L28237)

  Get the number of form controls under this form element

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L28237):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_length(input_ele input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.c:182](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L182) · [html_form_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28592d1167b2e5cd).

- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L28282)

  **Call shape [`dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L28282):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_method(input_ele input_method)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_de9e437feb9669e9).

- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28293)

  **Call shape [`dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28293):**

  ```lm2
  document\dom\libdom\dom_html_form_element_get_target(input_ele input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_748cf4e2c7674602).

- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L33578)

  Reset this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L33578):**

  ```lm2
  document\dom\libdom\dom_html_form_element_reset(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.c:275](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L275) · [html_form_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4caa5f9232517cf).

- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28179)

  **Call shape [`dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L28179):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_accept_charset(input_ele input_accept_charset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c246d2a418376b82).

- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L28190)

  **Call shape [`dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L28190):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_action(input_ele input_action)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85ae3ed7f4bade9e).

- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L28201)

  **Call shape [`dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L28201):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_enctype(input_ele input_enctype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7cbdae01e628c791).

- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L28212)

  **Call shape [`dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L28212):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_method(input_ele input_method)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_149d134424d6c3e6).

- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28223)

  **Call shape [`dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28223):**

  ```lm2
  document\dom\libdom\dom_html_form_element_set_target(input_ele input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9abb2c28aa279855).

- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L33585)

  Submit this form

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L33585):**

  ```lm2
  document\dom\libdom\dom_html_form_element_submit(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_form_element.c:253](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_form_element.c#L253) · [html_form_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_form_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c78042ced323cd5e).

### Input and button

| Arguments | Meaning and use |
| --- | --- |
| `input`, `button`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `form`, `type`, `default_value` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27695)

  **Call shape [`dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L27695):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_access_key(input_button input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_60208146b16e27cc).

- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L27625)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L27625):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_disabled(input_button input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.c:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L92) · [html_button_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4dae1c164648a04e).

- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L27683)

  **Call shape [`dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L27683):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_form(input_button input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_539bd056c605830e).

- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27706)

  **Call shape [`dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L27706):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_name(input_button input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_11e5d54dbb4f8cb7).

- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27671)

  **Call shape [`dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27671):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_tab_index(input_button input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08c336c79b821f00).

- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L27717)

  **Call shape [`dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L27717):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_type(input_button input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f20f751dc5fc6f32).

- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L27728)

  **Call shape [`dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L27728):**

  ```lm2
  document\dom\libdom\dom_html_button_element_get_value(input_button input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4949959d8f9c6872).

- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27637)

  **Call shape [`dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L27637):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_access_key(input_button input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b16a01033af5df4).

- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L27599)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L27599):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_disabled(input_button input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.c:106](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_button_element.c#L106) · [html_button_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e5d19e4905587996).

- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27648)

  **Call shape [`dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L27648):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_name(input_button input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5ea35bc137f167ca).

- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27611)

  **Call shape [`dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L27611):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_tab_index(input_button input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5459ca240bfbbb7e).

- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L27659)

  **Call shape [`dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L27659):**

  ```lm2
  document\dom\libdom\dom_html_button_element_set_value(input_button input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_button_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_button_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d57456a6152ba3e).

- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L33597)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L33597):**

  ```lm2
  document\dom\libdom\dom_html_input_element_blur(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L463) · [html_input_element.h:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55465c380e16d950).

- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L33604)

  Click this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L33604):**

  ```lm2
  document\dom\libdom\dom_html_input_element_click(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:523](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L523) · [html_input_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5814ba39534c6c3).

- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L33611)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L33611):**

  ```lm2
  document\dom\libdom\dom_html_input_element_focus(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:483](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L483) · [html_input_element.h:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6786063f49a1ee52).

- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L29467)

  **Call shape [`dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L29467):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_accept(input_input input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ca57ad5a28fb272).

- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29478)

  **Call shape [`dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29478):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_access_key(input_input input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7153e33a136344b7).

- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29489)

  **Call shape [`dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29489):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_align(input_input input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_390a8211bc3367d0).

- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29500)

  **Call shape [`dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L29500):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_alt(input_input input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_18f02fae6dd59242).

- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L29267)

  Get the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L29267):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_checked(input_input input_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:159](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L159) · [html_input_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_382893322c54de57).

- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29280)

  Get the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29280):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_checked(input_input input_default_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:232](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L232) · [html_input_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d67032cc2a46a01).

- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L29513)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L29513):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_default_value(input_input input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L192) · [html_input_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7fda0491e39f2897).

- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29293)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29293):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_disabled(input_input input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L103) · [html_input_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cd56a0038463e07).

- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29455)

  **Call shape [`dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29455):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_form(input_input input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0d3f24070fdf8bbb).

- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L29432)

  **Call shape [`dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L29432):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_max_length(input_input input_max_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8b4940db58b1269).

- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29524)

  **Call shape [`dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L29524):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_name(input_input input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9c637c65ca4e62b).

- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L29306)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L29306):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_read_only(input_input input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:131](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L131) · [html_input_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ede9d40d39a46322).

- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29420)

  **Call shape [`dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29420):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_size(input_input input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebd2ef10d7ef2f3d).

- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29535)

  **Call shape [`dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L29535):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_src(input_input input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6c7d45c526673c73).

- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29443)

  **Call shape [`dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29443):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_tab_index(input_input input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_722e2265af08847f).

- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29546)

  **Call shape [`dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L29546):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_type(input_input input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8455057e974dcab1).

- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29557)

  **Call shape [`dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L29557):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_use_map(input_input input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:110](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_401414b6842cf83e).

- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29568)

  **Call shape [`dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L29568):**

  ```lm2
  document\dom\libdom\dom_html_input_element_get_value(input_input input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:116](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ef69e3801d2bf568).

- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L33618)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L33618):**

  ```lm2
  document\dom\libdom\dom_html_input_element_select(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:503](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L503) · [html_input_element.h:124](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0cdcd96195f1c242).

- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L29318)

  **Call shape [`dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L29318):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_accept(input_input input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_676c5496b7514b67).

- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29329)

  **Call shape [`dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29329):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_access_key(input_input input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36d7faa55b8e6f22).

- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29340)

  **Call shape [`dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29340):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_align(input_input input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_482d13d40748a60b).

- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29351)

  **Call shape [`dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L29351):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_alt(input_input input_alt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d966aa62c648f77).

- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L29179)

  Set the checked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L29179):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_checked(input_input input_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:178](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L178) · [html_input_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2425e0d08692d18a).

- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29192)

  Set the defaultChecked property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L29192):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_checked(input_input input_default_checked)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L247) · [html_input_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2ec129e88aa6052e).

- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L29364)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L29364):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_default_value(input_input input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:210](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L210) · [html_input_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8f4bc41b617746d9).

- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29205)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29205):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_disabled(input_input input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:117](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L117) · [html_input_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_931ef66083aee89a).

- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L29242)

  **Call shape [`dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L29242):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_max_length(input_input input_max_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4758bbbf1a5d2fb2).

- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29375)

  **Call shape [`dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L29375):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_name(input_input input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b902b24ebb479cfd).

- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L29218)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L29218):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_read_only(input_input input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_input_element.c#L145) · [html_input_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_33674863fbfd973e).

- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29230)

  **Call shape [`dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29230):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_size(input_input input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d638dec61d6b0114).

- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29386)

  **Call shape [`dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L29386):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_src(input_input input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b69e9358d3491e7).

- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29253)

  **Call shape [`dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L29253):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_tab_index(input_input input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_801c60260a23a4a3).

- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29397)

  **Call shape [`dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L29397):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_use_map(input_input input_use_map)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b16655879bbcc0ce).

- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29408)

  **Call shape [`dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L29408):**

  ```lm2
  document\dom\libdom\dom_html_input_element_set_value(input_input input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_input_element.h:119](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_input_element.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3eeed90a8ad2a9a5).

### List selection

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name`, `text` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `value`, `form`, `name`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L31422)

  Functions

  **Call shape [`dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L31422):**

  ```lm2
  document\dom\libdom\dom__html_select_element_add(input_select input_ele input_before)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:636](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L636) · [html_select_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0dbb77b8862760f5).

- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L31436)

  The collection of OPTION elements of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L31436):**

  ```lm2
  document\dom\libdom\dom__html_select_element_get_options(input_ele input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:476](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L476) · [html_select_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30e61df7138c4ddc).

- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9)

  **Call form `dom_html_opt_group_element_get_form`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [html_opt_group_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_opt_group_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddccbd493f1616c9).

- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L30770)

  Get the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L30770):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_default_selected(input_option input_default_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L123) · [html_option_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6064da74e61ddc54).

- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30783)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L30783):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_disabled(input_option input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:274](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L274) · [html_option_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_953bb1c777e43382).

- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30850)

  Public APIs

  **Call shape [`dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30850):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_form(input_option input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L93) · [html_option_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_28613e4d7584f674).

- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L30837)

  Obtain the index of this option in its parent

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L30837):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_index(input_option input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:248](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L248) · [html_option_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5a177184d7d8e78).

- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L30864)

  Get the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L30864):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_label(input_option input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:302](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L302) · [html_option_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f37746753c57f07e).

- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L30796)

  Get the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L30796):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_selected(input_option input_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:338](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L338) · [html_option_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e42eb4232eee980).

- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L30877)

  Get the text contained in the option

  **Result:** DOM_NO_ERR on success, appropriate error otherwise

  **Call shape [`dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L30877):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_text(input_option input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:234](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L234) · [html_option_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fc27b625ad228843).

- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30890)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30890):**

  ```lm2
  document\dom\libdom\dom_html_option_element_get_value(input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:366](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L366) · [html_option_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebb5b5fc905c9d34).

- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L30730)

  Set the defaultSelected property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L30730):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_default_selected(input_option input_default_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L138) · [html_option_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_df040ba60c044e13).

- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30743)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30743):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_disabled(input_option input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:288](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L288) · [html_option_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fd1ee1bc775e5e4f).

- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30810)

  Set the label property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30810):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_label(input_option input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:320](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L320) · [html_option_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a4eee432c9262df7).

- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L30756)

  Set the selected property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L30756):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_selected(input_option input_selected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:352](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L352) · [html_option_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19b85361600d53a0).

- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30823)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30823):**

  ```lm2
  document\dom\libdom\dom_html_option_element_set_value(input_option input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_option_element.c:395](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_option_element.c#L395) · [html_option_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_option_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e97334399bfadd4).

- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L30950)

  Get the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L30950):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_get_length(input_col input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_options_collection.c:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L90) · [html_options_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b9cd26c0e24f905c).

- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L30920)

  Get the node with certain index

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L30920):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_item(input_col input_index input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_options_collection.c:120](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L120) · [html_options_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efc58562932d9a07).

- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L30936)

  Get the node in the collection according name

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L30936):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_named_item(input_col input_name input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_options_collection.c:134](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L134) · [html_options_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_01728e8500111ac8).

- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L33628)

  Claim a reference on this collection

  **Call shape [`dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L33628):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_ref(input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_options_collection.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L214) · [html_options_collection.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d182eee94abb5bfe).

- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L30904)

  Set the length of this dom_html_options_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L30904):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_set_length(input_col input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_options_collection.c:103](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L103) · [html_options_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f4baafd8a6c2be).

- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L33634)

  Relese a reference on this collection

  **Call shape [`dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L33634):**

  ```lm2
  document\dom\libdom\dom_html_options_collection_unref(input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_options_collection.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_options_collection.c#L227) · [html_options_collection.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_options_collection.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1c8e692e399103c1).

- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L24514)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L24514):**

  ```lm2
  document\dom\libdom\dom_html_select_element_blur(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:687](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L687) · [html_select_element.h:84](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ae2fef6cdc3bf79b).

- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L24521)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L24521):**

  ```lm2
  document\dom\libdom\dom_html_select_element_focus(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:707](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L707) · [html_select_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bff1061d97c5f181).

- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31464)

  Whether this element is disabled

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31464):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_disabled(input_ele input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:490](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L490) · [html_select_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f6e2d958cf0e1ec0).

- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31572)

  Get the form associated with a select

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L31572):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:458](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L458) · [html_select_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2700b8990220d450).

- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L31558)

  Get the number of options in this select element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L31558):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_length(input_ele input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:416](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L416) · [html_select_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7dab384888552642).

- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L31477)

  Whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L31477):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_multiple(input_ele input_multiple)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L518) · [html_select_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a40ba97213a57e3).

- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31586)

  Get the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31586):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_name(input_ele input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:546](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L546) · [html_select_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_dbd2c5732153f61c).

- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31518)

  Get the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31518):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_selected_index(input_ele input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:199](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L199) · [html_select_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2db8606d1ad09627).

- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L31531)

  Get the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L31531):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_size(input_ele input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:579](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L579) · [html_select_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2f7aac0e6793d12e).

- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31544)

  Get the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31544):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_tab_index(input_ele input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:607](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L607) · [html_select_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9c3174129deb0c8f).

- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31599)

  Get the type of selection control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31599):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_type(input_ele input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:173](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L173) · [html_select_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e4f5fb370fb547a6).

- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31612)

  Get the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31612):**

  ```lm2
  document\dom\libdom\dom_html_select_element_get_value(input_ele input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:296](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L296) · [html_select_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7b009e187169dd64).

- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L31373)

  **Call shape [`dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L31373):**

  ```lm2
  document\dom\libdom\dom_html_select_element_remove(input_ele input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f1c90ccabe7672af).

- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31348)

  Set the disabled status of this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31348):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_disabled(input_ele input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L504) · [html_select_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_313f2d68462bba87).

- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L31450)

  Set the number of options in this select element

  **Result:** DOM_NOT_SUPPORTED_ERR.

  todo: how to deal with set the len of the children option objects?

  **Call shape [`dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L31450):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_length(input_ele input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:440](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L440) · [html_select_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9459654aa2d4df38).

- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L31361)

  Set whether this element can be multiple selected

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L31361):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_multiple(input_ele input_multiple)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:532](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L532) · [html_select_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aca48347373e92de).

- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31491)

  Set the name property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31491):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_name(input_ele input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:562](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L562) · [html_select_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_013cd27fd0d87091).

- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31381)

  Set the ordinal index of the selected option

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L31381):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_selected_index(input_ele input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:257](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L257) · [html_select_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_687b7f7b915f167a).

- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L31394)

  Set the size property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L31394):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_size(input_ele input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:593](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L593) · [html_select_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d4d14ddae1d214d).

- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31407)

  Set the tabindex property

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L31407):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_tab_index(input_ele input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:621](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L621) · [html_select_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50893561f482bab5).

- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31504)

  Set the value of this form control

  **Result:** DOM_NO_ERR on success, appropriate error otherwise.

  **Call shape [`dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31504):**

  ```lm2
  document\dom\libdom\dom_html_select_element_set_value(input_ele input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_select_element.c:356](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_select_element.c#L356) · [html_select_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_select_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63bb3f731f5c16d9).

### Multiline text

| Arguments | Meaning and use |
| --- | --- |
| `text_area`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `default_value`, `form`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L33672)

  Blur this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L33672):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_blur(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:464](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L464) · [html_text_area_element.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5834803e39f58b3d).

- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L33679)

  Focus this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L33679):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_focus(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:484](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L484) · [html_text_area_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_58fa931c5f79750b).

- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33073)

  **Call shape [`dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33073):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_access_key(input_text_area input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a4c98494b4f54d1).

- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L33027)

  **Call shape [`dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L33027):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_cols(input_text_area input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c5b12ee2bdf69728).

- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L33086)

  Get the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L33086):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_default_value(input_text_area input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:164](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L164) · [html_text_area_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e6ccc14cba74d18b).

- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32953)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32953):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_disabled(input_text_area input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:108](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L108) · [html_text_area_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_849548b24122d699).

- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L33061)

  **Call shape [`dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L33061):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_form(input_text_area input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e0f4f75a52870ea2).

- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33097)

  **Call shape [`dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33097):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_name(input_text_area input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2aadcf3288c98bc1).

- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L32966)

  Get the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L32966):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_read_only(input_text_area input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:136](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L136) · [html_text_area_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1dffd820ec8353b1).

- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33038)

  **Call shape [`dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33038):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_rows(input_text_area input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f87ca8e1ec325103).

- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33049)

  **Call shape [`dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33049):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_tab_index(input_text_area input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9a15595e2059bbaa).

- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33108)

  **Call shape [`dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33108):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_type(input_text_area input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:69](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff68915e4fa87800).

- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L33121)

  Get the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L33121):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_get_value(input_text_area input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:214](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L214) · [html_text_area_element.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08a066ac532aea5a).

- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L33686)

  Select this control

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L33686):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_select(input_ele)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:504](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L504) · [html_text_area_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1ba941f6b32a98c).

- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L32978)

  **Call shape [`dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L32978):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_access_key(input_text_area input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3ced66a9ef5ea515).

- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L32917)

  **Call shape [`dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L32917):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_cols(input_text_area input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2671760ae9a61793).

- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L32991)

  Set the defaultValue property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L32991):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_default_value(input_text_area input_default_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:192](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L192) · [html_text_area_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebf24f00a2147ff0).

- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32892)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32892):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_disabled(input_text_area input_disabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:122](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L122) · [html_text_area_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db061440ab21df20).

- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33002)

  **Call shape [`dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33002):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_name(input_text_area input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f5fd45fda6412908).

- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L32905)

  Set the readOnly property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L32905):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_read_only(input_text_area input_read_only)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:150](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L150) · [html_text_area_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9063d959d5bb97d8).

- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L32928)

  **Call shape [`dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L32928):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_rows(input_text_area input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_49fdcdefee9fc2d4).

- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32939)

  **Call shape [`dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32939):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_tab_index(input_text_area input_tab_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.h:66](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b867f43a4314063).

- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L33015)

  Set the value property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L33015):**

  ```lm2
  document\dom\libdom\dom_html_text_area_element_set_value(input_text_area input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_text_area_element.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_text_area_element.c#L247) · [html_text_area_element.h:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_text_area_element.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1193afdccb8e0d41).

### Labels, groups and supporting properties

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `form` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `html_for`, `col` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L25291)

  **Call shape [`dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L25291):**

  ```lm2
  document\dom\libdom\dom_document_get_input_encoding(input_doc input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [document.h:323](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/document.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6e4bf9ae39c65aa6).

- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L27925)

  **Call shape [`dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L27925):**

  ```lm2
  document\dom\libdom\dom_html_document_get_forms(input_doc input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_document.h:160](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_document.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_758854657d378332).

- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28085)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L28085):**

  ```lm2
  document\dom\libdom\dom_html_field_set_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_fieldset_element.c:147](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_fieldset_element.c#L147) · [html_fieldset_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_fieldset_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2be6f0c4f588a55).

- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29582)

  Get the form element which contains this element

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29582):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_isindex_element.c:188](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_isindex_element.c#L188) · [html_isindex_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_isindex_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_47daf23bcb4b4c70).

- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29655)

  **Call shape [`dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L29655):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_access_key(input_ele input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_label_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8be4cbea49bd8977).

- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29643)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29643):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_label_element.c:145](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_label_element.c#L145) · [html_label_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b42e50bc2d8e7d76).

- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L29666)

  **Call shape [`dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L29666):**

  ```lm2
  document\dom\libdom\dom_html_label_element_get_html_for(input_ele input_html_for)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_label_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_21dc87df11428144).

- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29618)

  **Call shape [`dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29618):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_access_key(input_ele input_access_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_label_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_726bcc992c9cba30).

- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L29629)

  **Call shape [`dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L29629):**

  ```lm2
  document\dom\libdom\dom_html_label_element_set_html_for(input_ele input_html_for)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_label_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_label_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9665f8ece46a1e88).

- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29703)

  Get the dom_html_form_element object

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L29703):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_legend_element.c:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_legend_element.c#L89) · [html_legend_element.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_legend_element.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c64015770f9fc4ec).

- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30444)

  **Call shape [`dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L30444):**

  ```lm2
  document\dom\libdom\dom_html_object_element_get_form(input_ele input_form)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [html_object_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_object_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63617727dbe9cafd).

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
