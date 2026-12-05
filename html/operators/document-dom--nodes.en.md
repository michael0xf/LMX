# Nodes and elements

Nodes and elements — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L35255) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-nodes"></a>
## Nodes and elements

A node links parents, children and siblings. Insertion and removal change the tree; character-data operations edit text, while attributes and namespaces belong to elements.

### Node relationships and operations

| Arguments | Meaning and use |
| --- | --- |
| `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `namespace`, `prefix`, `value`, `data`, `content` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `list`, `length` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |
| `node`, `new_child`, `old_child`, `other`, `ref_child`, `deep` | Nodes for insertion, replacement and comparison. Ref_child selects the position before an existing child; deep includes descendants in a copy. |

- [`document\dom\dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L50837)
- [`document\dom\dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L50838)
- [`document\dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L50840)
- [`document\dom\dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L50841)
- [`document\dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L50842)
- [`document\dom\dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L50843)
- [`document\dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L50844)
- [`document\dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L50845)
- [`document\dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L50846)
- [`document\dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L50847)
- [`document\dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L50848)
- [`document\dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L50849)
- [`document\dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L50850)
- [`document\dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L50851)
- [`document\dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L50853)
- [`document\dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L50854)
- [`document\dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L50855)
- [`document\dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L50856)
- [`document\dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L50857)
- [`document\dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L50858)
- [`document\dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L50859)
- [`document\dom\dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L50860)
- [`document\dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L50861)
- [`document\dom\dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L50862)
- [`document\dom\dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L50863)
- [`document\dom\dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L50864)
- [`document\dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L50865)
- [`document\dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L50866)
- [`document\dom\dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L50867)
- [`document\dom\dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L50868)
- [`document\dom\dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L50869)
- [`document\dom\dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L50870)
- [`document\dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L50871)
- [`document\dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L50872)
- [`document\dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L50873)
- [`document\dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L50874)
- [`document\dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L50875)
- [`document\dom\dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L50876)
- [`document\dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L50877)
- [`document\dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L50878)
- [`document\dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L50879)

### Elements, attributes and namespaces

| Arguments | Meaning and use |
| --- | --- |
| `element`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `map`, `length`, `classes`, `n_classes` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |

- [`document\dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L50136)
- [`document\dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L50195)
- [`document\dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L50196)
- [`document\dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L50197)
- [`document\dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L50198)
- [`document\dom\dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L50199)
- [`document\dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L50200)
- [`document\dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L50201)
- [`document\dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L50202)
- [`document\dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L50203)
- [`document\dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L50204)
- [`document\dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L50205)
- [`document\dom\dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L50206)
- [`document\dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L50207)
- [`document\dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L50208)
- [`document\dom\dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L50209)
- [`document\dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L50210)
- [`document\dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L50211)
- [`document\dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L50212)
- [`document\dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L50213)
- [`document\dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L50214)
- [`document\dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L50215)
- [`document\dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L50216)
- [`document\dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L50217)
- [`document\dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L50218)
- [`document\dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L50219)
- [`document\dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L50833)
- [`document\dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L50834)
- [`document\dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L50835)

### Text, comments and character data

| Arguments | Meaning and use |
| --- | --- |
| `cdata` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `data`, `result`, `text`, `content` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `offset`, `count`, `length` | A position and character count in character data. Insert/delete/replace selects a text range; length receives the current length. |

- [`document\dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L50148)
- [`document\dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L50149)
- [`document\dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L50150)
- [`document\dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L50151)
- [`document\dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L50152)
- [`document\dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L50153)
- [`document\dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L50154)
- [`document\dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L50155)
- [`document\dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L50903)
- [`document\dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L50904)
- [`document\dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L50905)
- [`document\dom\dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L50906)

### Specialized HTML elements

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `element`, `object` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Properties of the specific HTML element; get reads and set changes them. During traversal, root/mask selects the root and node set, and cb/pw supplies a handler and state. |

- [`document\dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L50296)
- [`document\dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L50297)
- [`document\dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L50298)
- [`document\dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L50299)
- [`document\dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L50300)
- [`document\dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L50301)
- [`document\dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L50314)
- [`document\dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L50315)
- [`document\dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L50328)
- [`document\dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50329)
- [`document\dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L50330)
- [`document\dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50331)
- [`document\dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L50337)
- [`document\dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L50338)
- [`document\dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50339)
- [`document\dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50340)
- [`document\dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L50341)
- [`document\dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L50342)
- [`document\dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L50374)
- [`document\dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L50375)
- [`document\dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L50376)
- [`document\dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L50377)
- [`document\dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L50378)
- [`document\dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L50379)
- [`document\dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50417)
- [`document\dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50418)
- [`document\dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50419)
- [`document\dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L50420)
- [`document\dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L50421)
- [`document\dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50422)
- [`document\dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50423)
- [`document\dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L50424)
- [`document\dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L50425)
- [`document\dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50426)
- [`document\dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L50513)
- [`document\dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L50514)
- [`document\dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L50520)
- [`document\dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50521)
- [`document\dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L50523)
- [`document\dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50524)
- [`document\dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50525)
- [`document\dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L50526)
- [`document\dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50527)
- [`document\dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L50528)
- [`document\dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L50550)
- [`document\dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L50551)
- [`document\dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L50560)
- [`document\dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L50561)
- [`document\dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L50562)
- [`document\dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L50563)
- [`document\dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L50600)
- [`document\dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L50601)
- [`document\dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50602)
- [`document\dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L50603)
- [`document\dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L50604)
- [`document\dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50605)
- [`document\dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50606)
- [`document\dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L50608)
- [`document\dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50609)
- [`document\dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L50610)
- [`document\dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50630)
- [`document\dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50631)
- [`document\dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50640)
- [`document\dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50641)
- [`document\dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L50642)
- [`document\dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L50643)
- [`document\dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L50817)
- [`document\dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50818)
- [`document\dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L50819)
- [`document\dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50820)
- [`document\dom\libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L50920)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
