# Forms and input controls

Forms and input controls — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-forms"></a>
## Forms and input controls

Form controls store values, selection state and availability. Input, select, textarea and button expose their own properties; get reads a property and set changes it.

### Forms and their options

- `document\dom\dom_html_form_element_get_accept_charset`
- `document\dom\dom_html_form_element_get_action`
- `document\dom\dom_html_form_element_get_elements`
- `document\dom\dom_html_form_element_get_enctype`
- `document\dom\dom_html_form_element_get_length`
- `document\dom\dom_html_form_element_get_method`
- `document\dom\dom_html_form_element_get_target`
- `document\dom\dom_html_form_element_reset`
- `document\dom\dom_html_form_element_set_accept_charset`
- `document\dom\dom_html_form_element_set_action`
- `document\dom\dom_html_form_element_set_enctype`
- `document\dom\dom_html_form_element_set_method`
- `document\dom\dom_html_form_element_set_target`
- `document\dom\dom_html_form_element_submit`

### Input and button

- `document\dom\dom_html_button_element_get_access_key`
- `document\dom\dom_html_button_element_get_disabled`
- `document\dom\dom_html_button_element_get_form`
- `document\dom\dom_html_button_element_get_name`
- `document\dom\dom_html_button_element_get_tab_index`
- `document\dom\dom_html_button_element_get_type`
- `document\dom\dom_html_button_element_get_value`
- `document\dom\dom_html_button_element_set_access_key`
- `document\dom\dom_html_button_element_set_disabled`
- `document\dom\dom_html_button_element_set_name`
- `document\dom\dom_html_button_element_set_tab_index`
- `document\dom\dom_html_button_element_set_value`
- `document\dom\dom_html_input_element_blur`
- `document\dom\dom_html_input_element_click`
- `document\dom\dom_html_input_element_focus`
- `document\dom\dom_html_input_element_get_accept`
- `document\dom\dom_html_input_element_get_access_key`
- `document\dom\dom_html_input_element_get_align`
- `document\dom\dom_html_input_element_get_alt`
- `document\dom\dom_html_input_element_get_checked`
- `document\dom\dom_html_input_element_get_default_checked`
- `document\dom\dom_html_input_element_get_default_value`
- `document\dom\dom_html_input_element_get_disabled`
- `document\dom\dom_html_input_element_get_form`
- `document\dom\dom_html_input_element_get_max_length`
- `document\dom\dom_html_input_element_get_name`
- `document\dom\dom_html_input_element_get_read_only`
- `document\dom\dom_html_input_element_get_size`
- `document\dom\dom_html_input_element_get_src`
- `document\dom\dom_html_input_element_get_tab_index`
- `document\dom\dom_html_input_element_get_type`
- `document\dom\dom_html_input_element_get_use_map`
- `document\dom\dom_html_input_element_get_value`
- `document\dom\dom_html_input_element_select`
- `document\dom\dom_html_input_element_set_accept`
- `document\dom\dom_html_input_element_set_access_key`
- `document\dom\dom_html_input_element_set_align`
- `document\dom\dom_html_input_element_set_alt`
- `document\dom\dom_html_input_element_set_checked`
- `document\dom\dom_html_input_element_set_default_checked`
- `document\dom\dom_html_input_element_set_default_value`
- `document\dom\dom_html_input_element_set_disabled`
- `document\dom\dom_html_input_element_set_max_length`
- `document\dom\dom_html_input_element_set_name`
- `document\dom\dom_html_input_element_set_read_only`
- `document\dom\dom_html_input_element_set_size`
- `document\dom\dom_html_input_element_set_src`
- `document\dom\dom_html_input_element_set_tab_index`
- `document\dom\dom_html_input_element_set_use_map`
- `document\dom\dom_html_input_element_set_value`

### List selection

- `document\dom\dom__html_select_element_add`
- `document\dom\dom__html_select_element_get_options`
- `document\dom\dom_html_opt_group_element_get_form`
- `document\dom\dom_html_option_element_get_default_selected`
- `document\dom\dom_html_option_element_get_disabled`
- `document\dom\dom_html_option_element_get_form`
- `document\dom\dom_html_option_element_get_index`
- `document\dom\dom_html_option_element_get_label`
- `document\dom\dom_html_option_element_get_selected`
- `document\dom\dom_html_option_element_get_text`
- `document\dom\dom_html_option_element_get_value`
- `document\dom\dom_html_option_element_set_default_selected`
- `document\dom\dom_html_option_element_set_disabled`
- `document\dom\dom_html_option_element_set_label`
- `document\dom\dom_html_option_element_set_selected`
- `document\dom\dom_html_option_element_set_value`
- `document\dom\dom_html_options_collection_get_length`
- `document\dom\dom_html_options_collection_item`
- `document\dom\dom_html_options_collection_named_item`
- `document\dom\dom_html_options_collection_ref`
- `document\dom\dom_html_options_collection_set_length`
- `document\dom\dom_html_options_collection_unref`
- `document\dom\dom_html_select_element_blur`
- `document\dom\dom_html_select_element_focus`
- `document\dom\dom_html_select_element_get_disabled`
- `document\dom\dom_html_select_element_get_form`
- `document\dom\dom_html_select_element_get_length`
- `document\dom\dom_html_select_element_get_multiple`
- `document\dom\dom_html_select_element_get_name`
- `document\dom\dom_html_select_element_get_selected_index`
- `document\dom\dom_html_select_element_get_size`
- `document\dom\dom_html_select_element_get_tab_index`
- `document\dom\dom_html_select_element_get_type`
- `document\dom\dom_html_select_element_get_value`
- `document\dom\dom_html_select_element_remove`
- `document\dom\dom_html_select_element_set_disabled`
- `document\dom\dom_html_select_element_set_length`
- `document\dom\dom_html_select_element_set_multiple`
- `document\dom\dom_html_select_element_set_name`
- `document\dom\dom_html_select_element_set_selected_index`
- `document\dom\dom_html_select_element_set_size`
- `document\dom\dom_html_select_element_set_tab_index`
- `document\dom\dom_html_select_element_set_value`

### Multiline text

- `document\dom\dom_html_text_area_element_blur`
- `document\dom\dom_html_text_area_element_focus`
- `document\dom\dom_html_text_area_element_get_access_key`
- `document\dom\dom_html_text_area_element_get_cols`
- `document\dom\dom_html_text_area_element_get_default_value`
- `document\dom\dom_html_text_area_element_get_disabled`
- `document\dom\dom_html_text_area_element_get_form`
- `document\dom\dom_html_text_area_element_get_name`
- `document\dom\dom_html_text_area_element_get_read_only`
- `document\dom\dom_html_text_area_element_get_rows`
- `document\dom\dom_html_text_area_element_get_tab_index`
- `document\dom\dom_html_text_area_element_get_type`
- `document\dom\dom_html_text_area_element_get_value`
- `document\dom\dom_html_text_area_element_select`
- `document\dom\dom_html_text_area_element_set_access_key`
- `document\dom\dom_html_text_area_element_set_cols`
- `document\dom\dom_html_text_area_element_set_default_value`
- `document\dom\dom_html_text_area_element_set_disabled`
- `document\dom\dom_html_text_area_element_set_name`
- `document\dom\dom_html_text_area_element_set_read_only`
- `document\dom\dom_html_text_area_element_set_rows`
- `document\dom\dom_html_text_area_element_set_tab_index`
- `document\dom\dom_html_text_area_element_set_value`

### Labels, groups and supporting properties

- `document\dom\dom_document_get_input_encoding`
- `document\dom\dom_html_document_get_forms`
- `document\dom\dom_html_field_set_element_get_form`
- `document\dom\dom_html_isindex_element_get_form`
- `document\dom\dom_html_label_element_get_access_key`
- `document\dom\dom_html_label_element_get_form`
- `document\dom\dom_html_label_element_get_html_for`
- `document\dom\dom_html_label_element_set_access_key`
- `document\dom\dom_html_label_element_set_html_for`
- `document\dom\dom_html_legend_element_get_form`
- `document\dom\dom_html_object_element_get_form`

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
