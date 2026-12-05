# Forms and input controls

Forms and input controls — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-forms"></a>
## Forms and input controls

Form controls store values, selection state and availability. Input, select, textarea and button expose their own properties; get reads a property and set changes it.

### Forms and their options

| Arguments | Meaning and use |
| --- | --- |
| `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `col`, `len` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10416)
- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10429)
- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10442)
- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10455)
- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10468)
- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10481)
- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10494)
- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10507)
- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10519)
- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10532)
- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10545)
- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10558)
- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10571)
- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10584)

### Input and button

| Arguments | Meaning and use |
| --- | --- |
| `input`, `button`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `form`, `type`, `default_value` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9585)
- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9598)
- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9611)
- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9624)
- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9637)
- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9650)
- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9663)
- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9676)
- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9689)
- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9702)
- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9715)
- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9728)
- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11636)
- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11648)
- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11660)
- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11672)
- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11685)
- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11698)
- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11711)
- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11724)
- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11737)
- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11750)
- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11763)
- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11776)
- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11789)
- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11802)
- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11815)
- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11828)
- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11841)
- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11854)
- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11867)
- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11880)
- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11893)
- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11906)
- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11918)
- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11931)
- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11944)
- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11957)
- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11970)
- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11983)
- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11996)
- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12009)
- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12022)
- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12035)
- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12048)
- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12061)
- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12074)
- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12087)
- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12100)
- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12113)

### List selection

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name`, `text` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `value`, `form`, `name`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7119)
- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7133)
- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13361)
- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13413)
- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13426)
- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13439)
- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13452)
- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13465)
- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13478)
- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13491)
- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13504)
- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13517)
- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13530)
- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13543)
- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13556)
- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13569)
- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13582)
- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13595)
- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13609)
- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13623)
- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13635)
- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13648)
- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14076)
- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14088)
- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14100)
- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14113)
- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14126)
- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14139)
- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14152)
- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14165)
- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14178)
- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14191)
- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14204)
- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14217)
- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14230)
- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14243)
- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14256)
- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14269)
- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14282)
- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14295)
- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14308)
- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14321)
- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14334)

### Multiline text

| Arguments | Meaning and use |
| --- | --- |
| `text_area`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `value`, `default_value`, `form`, `type` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15764)
- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15776)
- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15788)
- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15801)
- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15814)
- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15827)
- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15840)
- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15853)
- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15866)
- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15879)
- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15892)
- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15905)
- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15918)
- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15931)
- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15943)
- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15956)
- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15969)
- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15982)
- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15995)
- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16008)
- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16021)
- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16034)
- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16047)

### Labels, groups and supporting properties

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `form` | The associated form, its target/method/encoding or a field’s string value. Default_value and value represent the initial and current values. |
| `access_key` | Availability/selection state and input limits. Checked/selected is current state, default_* is initial state, and rows/cols controls text-field dimensions. |
| `html_for`, `col` | A list item and insertion position, index or returned collection. Html_for links a label to a form-control ID. |

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7700)
- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10027)
- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10325)
- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12126)
- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12165)
- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12178)
- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12191)
- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12204)
- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12217)
- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12256)
- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12919)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
