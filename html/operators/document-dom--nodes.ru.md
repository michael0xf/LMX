# Узлы и элементы

Узлы и элементы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-nodes"></a>
## Узлы и элементы

Узел связывает родителя, детей и соседей. Вставка и удаление меняют дерево; операции character data изменяют текст, а атрибуты и пространства имён принадлежат элементам.

### Связи и операции над узлами

- `document\dom\dom_node_append_child`
- `document\dom\dom_node_clone_node`
- `document\dom\dom_node_get_attributes`
- `document\dom\dom_node_get_base`
- `document\dom\dom_node_get_child_nodes`
- `document\dom\dom_node_get_feature`
- `document\dom\dom_node_get_first_child`
- `document\dom\dom_node_get_last_child`
- `document\dom\dom_node_get_local_name`
- `document\dom\dom_node_get_namespace`
- `document\dom\dom_node_get_next_sibling`
- `document\dom\dom_node_get_node_name`
- `document\dom\dom_node_get_node_type`
- `document\dom\dom_node_get_node_value`
- `document\dom\dom_node_get_parent_node`
- `document\dom\dom_node_get_prefix`
- `document\dom\dom_node_get_previous_sibling`
- `document\dom\dom_node_get_text_content`
- `document\dom\dom_node_get_user_data`
- `document\dom\dom_node_has_attributes`
- `document\dom\dom_node_has_child_nodes`
- `document\dom\dom_node_insert_before`
- `document\dom\dom_node_is_default_namespace`
- `document\dom\dom_node_is_equal`
- `document\dom\dom_node_is_same`
- `document\dom\dom_node_is_supported`
- `document\dom\dom_node_lookup_namespace`
- `document\dom\dom_node_lookup_prefix`
- `document\dom\dom_node_normalize`
- `document\dom\dom_node_ref`
- `document\dom\dom_node_remove_child`
- `document\dom\dom_node_replace_child`
- `document\dom\dom_node_set_node_value`
- `document\dom\dom_node_set_prefix`
- `document\dom\dom_node_set_text_content`
- `document\dom\dom_node_set_user_data`
- `document\dom\dom_node_try_destroy`
- `document\dom\dom_node_unref`
- `document\dom\dom_nodelist_get_length`
- `document\dom\dom_nodelist_ref`
- `document\dom\dom_nodelist_unref`

### Элементы, атрибуты и пространства имён

- `document\dom\dom_attr_get_owner_element`
- `document\dom\dom_element_get_attribute`
- `document\dom\dom_element_get_attribute_node`
- `document\dom\dom_element_get_attribute_node_ns`
- `document\dom\dom_element_get_attribute_ns`
- `document\dom\dom_element_get_classes`
- `document\dom\dom_element_get_elements_by_tag_name`
- `document\dom\dom_element_get_elements_by_tag_name_ns`
- `document\dom\dom_element_get_schema_type_info`
- `document\dom\dom_element_get_tag_name`
- `document\dom\dom_element_has_attribute`
- `document\dom\dom_element_has_attribute_ns`
- `document\dom\dom_element_has_class`
- `document\dom\dom_element_named_ancestor_node`
- `document\dom\dom_element_named_parent_node`
- `document\dom\dom_element_parent_node`
- `document\dom\dom_element_remove_attribute`
- `document\dom\dom_element_remove_attribute_node`
- `document\dom\dom_element_remove_attribute_ns`
- `document\dom\dom_element_set_attribute`
- `document\dom\dom_element_set_attribute_node`
- `document\dom\dom_element_set_attribute_node_ns`
- `document\dom\dom_element_set_attribute_ns`
- `document\dom\dom_element_set_id_attribute`
- `document\dom\dom_element_set_id_attribute_node`
- `document\dom\dom_element_set_id_attribute_ns`
- `document\dom\dom_namednodemap_get_length`
- `document\dom\dom_namednodemap_ref`
- `document\dom\dom_namednodemap_unref`

### Текст, комментарии и символьные данные

- `document\dom\dom_characterdata_append_data`
- `document\dom\dom_characterdata_delete_data`
- `document\dom\dom_characterdata_get_data`
- `document\dom\dom_characterdata_get_length`
- `document\dom\dom_characterdata_insert_data`
- `document\dom\dom_characterdata_replace_data`
- `document\dom\dom_characterdata_set_data`
- `document\dom\dom_characterdata_substring_data`
- `document\dom\dom_text_get_is_element_content_whitespace`
- `document\dom\dom_text_get_whole_text`
- `document\dom\dom_text_replace_whole_text`
- `document\dom\dom_text_split_text`

### Специализированные элементы HTML

- `document\dom\dom_html_base_font_element_get_color`
- `document\dom\dom_html_base_font_element_get_face`
- `document\dom\dom_html_base_font_element_get_size`
- `document\dom\dom_html_base_font_element_set_color`
- `document\dom\dom_html_base_font_element_set_face`
- `document\dom\dom_html_base_font_element_set_size`
- `document\dom\dom_html_br_element_get_clear`
- `document\dom\dom_html_br_element_set_clear`
- `document\dom\dom_html_canvas_element_get_height`
- `document\dom\dom_html_canvas_element_get_width`
- `document\dom\dom_html_canvas_element_set_height`
- `document\dom\dom_html_canvas_element_set_width`
- `document\dom\dom_html_directory_element_get_compact`
- `document\dom\dom_html_directory_element_set_compact`
- `document\dom\dom_html_div_element_get_align`
- `document\dom\dom_html_div_element_set_align`
- `document\dom\dom_html_dlist_element_get_compact`
- `document\dom\dom_html_dlist_element_set_compact`
- `document\dom\dom_html_font_element_get_color`
- `document\dom\dom_html_font_element_get_face`
- `document\dom\dom_html_font_element_get_size`
- `document\dom\dom_html_font_element_set_color`
- `document\dom\dom_html_font_element_set_face`
- `document\dom\dom_html_font_element_set_size`
- `document\dom\dom_html_heading_element_get_align`
- `document\dom\dom_html_heading_element_set_align`
- `document\dom\dom_html_hr_element_get_align`
- `document\dom\dom_html_hr_element_get_no_shade`
- `document\dom\dom_html_hr_element_get_size`
- `document\dom\dom_html_hr_element_get_width`
- `document\dom\dom_html_hr_element_set_align`
- `document\dom\dom_html_hr_element_set_no_shade`
- `document\dom\dom_html_hr_element_set_size`
- `document\dom\dom_html_hr_element_set_width`
- `document\dom\dom_html_isindex_element_get_prompt`
- `document\dom\dom_html_isindex_element_set_prompt`
- `document\dom\dom_html_legend_element_get_access_key`
- `document\dom\dom_html_legend_element_get_align`
- `document\dom\dom_html_legend_element_set_access_key`
- `document\dom\dom_html_legend_element_set_align`
- `document\dom\dom_html_li_element_get_type`
- `document\dom\dom_html_li_element_get_value`
- `document\dom\dom_html_li_element_set_type`
- `document\dom\dom_html_li_element_set_value`
- `document\dom\dom_html_menu_element_get_compact`
- `document\dom\dom_html_menu_element_set_compact`
- `document\dom\dom_html_mod_element_get_cite`
- `document\dom\dom_html_mod_element_get_date_time`
- `document\dom\dom_html_mod_element_set_cite`
- `document\dom\dom_html_mod_element_set_date_time`
- `document\dom\dom_html_olist_element_get_compact`
- `document\dom\dom_html_olist_element_get_start`
- `document\dom\dom_html_olist_element_get_type`
- `document\dom\dom_html_olist_element_set_compact`
- `document\dom\dom_html_olist_element_set_start`
- `document\dom\dom_html_olist_element_set_type`
- `document\dom\dom_html_opt_group_element_get_disabled`
- `document\dom\dom_html_opt_group_element_get_label`
- `document\dom\dom_html_opt_group_element_set_disabled`
- `document\dom\dom_html_opt_group_element_set_label`
- `document\dom\dom_html_paragraph_element_get_align`
- `document\dom\dom_html_paragraph_element_set_align`
- `document\dom\dom_html_pre_element_get_width`
- `document\dom\dom_html_pre_element_set_width`
- `document\dom\dom_html_quote_element_get_cite`
- `document\dom\dom_html_quote_element_set_cite`
- `document\dom\dom_html_u_list_element_get_compact`
- `document\dom\dom_html_u_list_element_get_type`
- `document\dom\dom_html_u_list_element_set_compact`
- `document\dom\dom_html_u_list_element_set_type`
- `document\dom\libdom_treewalk`

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
