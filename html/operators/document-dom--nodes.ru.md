# Узлы и элементы

Узлы и элементы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L35255) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

### Элементы, атрибуты и пространства имён

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `map`, `length`, `classes`, `n_classes` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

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

### Текст, комментарии и символьные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `cdata` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `data`, `result`, `text`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `offset`, `count`, `length` | Позиция и число символов в character data. При insert/delete/replace выбирают участок текста; length получает текущую длину. |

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

### Специализированные элементы HTML

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Свойства конкретного HTML-элемента; get читает, set меняет их. При обходе root/mask задают корень и набор узлов, cb/pw — обработчик и его состояние. |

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

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
