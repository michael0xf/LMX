# Forms and input controls

Forms and input controls — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L31754) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-forms"></a>
## Forms and input controls

Form controls store values, selection state and availability. Input, select, textarea and button expose their own properties; get reads a property and set changes it.

### Forms and their options

| Arguments | Meaning and use |
| --- | --- |
| `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `col`, `len` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L34185)
- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L34217)
- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L34373)
- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L34538)
- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L34714)
- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L34798)
- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L35033)
- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L34108)
- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L34190)
- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L34222)
- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L34543)
- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L34803)
- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L35038)
- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L34113)

### Input and button

| Arguments | Meaning and use |
| --- | --- |
| `input`, `button`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `form`, `type`, `default_value` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L33488)
- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L33504)
- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L33515)
- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L33526)
- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L33542)
- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33553)
- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L33564)
- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L33493)
- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31799)
- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L33531)
- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32548)
- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L33569)
- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L34118)
- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L34123)
- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L34128)
- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L36317)
- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L36333)
- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L36349)
- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L36365)
- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L36381)
- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L36392)
- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L36403)
- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L36419)
- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L36430)
- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L36441)
- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L36452)
- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L36468)
- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L36479)
- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L36490)
- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L36506)
- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L36517)
- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L36528)
- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L36544)
- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L34133)
- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L36322)
- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L36338)
- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L36354)
- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L36370)
- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L31983)
- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L31994)
- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L36408)
- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32005)
- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L32636)
- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L36457)
- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L32016)
- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32647)
- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L36495)
- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32658)
- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L36533)
- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L36549)

### List selection

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name`, `text` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `value`, `form`, `name`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L37476)
- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L34368)
- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L37238)
- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L37265)
- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L37276)
- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L37287)
- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L37298)
- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L37309)
- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L37325)
- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L37336)
- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L37347)
- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L32038)
- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32049)
- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L37314)
- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L32060)
- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L37352)
- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L33642)
- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32825)
- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L33659)
- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L33621)
- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L32559)
- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L33626)
- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L34138)
- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L34143)
- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34522)
- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34617)
- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L34719)
- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L34814)
- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34845)
- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L34692)
- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L34984)
- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L35022)
- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35130)
- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L35192)
- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L32142)
- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31901)
- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L32570)
- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L31928)
- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34850)
- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L32147)
- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32158)
- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32180)
- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L35197)

### Multiline text

| Arguments | Meaning and use |
| --- | --- |
| `text_area`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `default_value`, `form`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L34148)
- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L34153)
- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L38147)
- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L38163)
- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L38174)
- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L38190)
- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L38201)
- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L38212)
- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L38228)
- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L38239)
- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L38250)
- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L38261)
- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L38272)
- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L34158)
- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L38152)
- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L32773)
- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L38179)
- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32082)
- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L38217)
- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L32093)
- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L32784)
- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L32795)
- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L38277)

### Labels, groups and supporting properties

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `form` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `html_for`, `col` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L33920)
- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L33716)
- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34592)
- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34597)
- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L34201)
- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34602)
- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L34660)
- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L34206)
- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L34665)
- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34607)
- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L34612)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
