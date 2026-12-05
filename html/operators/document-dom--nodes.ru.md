# Узлы и элементы

Узлы и элементы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-nodes"></a>
## Узлы и элементы

Узел связывает родителя, детей и соседей. Вставка и удаление меняют дерево; операции character data изменяют текст, а атрибуты и пространства имён принадлежат элементам.

### Связи и операции над узлами

| Аргументы | Назначение и использование |
| --- | --- |
| `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `prefix`, `value`, `data`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `list`, `length` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |
| `node`, `new_child`, `old_child`, `other`, `ref_child`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document\dom\dom_node_append_child`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16354)
- [`document\dom\dom_node_clone_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16368)
- [`document\dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16396)
- [`document\dom\dom_node_get_base`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16409)
- [`document\dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16422)
- [`document\dom\dom_node_get_feature`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16435)
- [`document\dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16450)
- [`document\dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16463)
- [`document\dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16476)
- [`document\dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16489)
- [`document\dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16502)
- [`document\dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16515)
- [`document\dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16528)
- [`document\dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16541)
- [`document\dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16567)
- [`document\dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16580)
- [`document\dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16593)
- [`document\dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16606)
- [`document\dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16619)
- [`document\dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16633)
- [`document\dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16646)
- [`document\dom\dom_node_insert_before`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16659)
- [`document\dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16674)
- [`document\dom\dom_node_is_equal`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16688)
- [`document\dom\dom_node_is_same`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16702)
- [`document\dom\dom_node_is_supported`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16716)
- [`document\dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16731)
- [`document\dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16745)
- [`document\dom\dom_node_normalize`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16759)
- [`document\dom\dom_node_ref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16771)
- [`document\dom\dom_node_remove_child`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16783)
- [`document\dom\dom_node_replace_child`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16797)
- [`document\dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16812)
- [`document\dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16825)
- [`document\dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16838)
- [`document\dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16851)
- [`document\dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16867)
- [`document\dom\dom_node_unref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16879)
- [`document\dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16891)
- [`document\dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16904)
- [`document\dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16916)

### Элементы, атрибуты и пространства имён

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `map`, `length`, `classes`, `n_classes` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

- [`document\dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7185)
- [`document\dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7977)
- [`document\dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7991)
- [`document\dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8005)
- [`document\dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8020)
- [`document\dom\dom_element_get_classes`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8035)
- [`document\dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8049)
- [`document\dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8063)
- [`document\dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8078)
- [`document\dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8091)
- [`document\dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8104)
- [`document\dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8118)
- [`document\dom\dom_element_has_class`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8133)
- [`document\dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8147)
- [`document\dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8161)
- [`document\dom\dom_element_parent_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8175)
- [`document\dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8188)
- [`document\dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8201)
- [`document\dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8215)
- [`document\dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8229)
- [`document\dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8243)
- [`document\dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8257)
- [`document\dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8271)
- [`document\dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8286)
- [`document\dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8300)
- [`document\dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L8314)
- [`document\dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16306)
- [`document\dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16319)
- [`document\dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16331)

### Текст, комментарии и символьные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `cdata` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `data`, `result`, `text`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `offset`, `count`, `length` | Позиция и число символов в character data. При insert/delete/replace выбирают участок текста; length получает текущую длину. |

- [`document\dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7339)
- [`document\dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7352)
- [`document\dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7366)
- [`document\dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7379)
- [`document\dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7392)
- [`document\dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7406)
- [`document\dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7421)
- [`document\dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7434)
- [`document\dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L17233)
- [`document\dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L17246)
- [`document\dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L17259)
- [`document\dom\dom_text_split_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L17273)

### Специализированные элементы HTML

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Свойства конкретного HTML-элемента; get читает, set меняет их. При обходе root/mask задают корень и набор узлов, cb/pw — обработчик и его состояние. |

- [`document\dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9325)
- [`document\dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9338)
- [`document\dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9351)
- [`document\dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9364)
- [`document\dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9377)
- [`document\dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9390)
- [`document\dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9559)
- [`document\dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9572)
- [`document\dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9741)
- [`document\dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9754)
- [`document\dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9767)
- [`document\dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9780)
- [`document\dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9858)
- [`document\dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9871)
- [`document\dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9884)
- [`document\dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9897)
- [`document\dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9910)
- [`document\dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9923)
- [`document\dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10338)
- [`document\dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10351)
- [`document\dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10364)
- [`document\dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10377)
- [`document\dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10390)
- [`document\dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10403)
- [`document\dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10895)
- [`document\dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10908)
- [`document\dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10921)
- [`document\dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10934)
- [`document\dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10947)
- [`document\dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10960)
- [`document\dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10973)
- [`document\dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10986)
- [`document\dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10999)
- [`document\dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11012)
- [`document\dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12139)
- [`document\dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12152)
- [`document\dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12230)
- [`document\dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12243)
- [`document\dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12269)
- [`document\dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12282)
- [`document\dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12295)
- [`document\dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12308)
- [`document\dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12321)
- [`document\dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12334)
- [`document\dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12620)
- [`document\dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12633)
- [`document\dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12750)
- [`document\dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12763)
- [`document\dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12776)
- [`document\dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12789)
- [`document\dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13270)
- [`document\dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13283)
- [`document\dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13296)
- [`document\dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13309)
- [`document\dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13322)
- [`document\dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13335)
- [`document\dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13348)
- [`document\dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13374)
- [`document\dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13387)
- [`document\dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13400)
- [`document\dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13660)
- [`document\dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13673)
- [`document\dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13790)
- [`document\dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13803)
- [`document\dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13816)
- [`document\dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13829)
- [`document\dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16086)
- [`document\dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16099)
- [`document\dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16112)
- [`document\dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16125)
- [`document\dom\libdom_treewalk`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L17458)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
