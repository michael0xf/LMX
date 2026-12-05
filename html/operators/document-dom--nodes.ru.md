# Узлы и элементы

Узлы и элементы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L31754) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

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

- [`document\dom\dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L36790)
- [`document\dom\dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L32106)
- [`document\dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L36858)
- [`document\dom\dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L36863)
- [`document\dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36868)
- [`document\dom\dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L36718)
- [`document\dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L36873)
- [`document\dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L36878)
- [`document\dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L36883)
- [`document\dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L36888)
- [`document\dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L36893)
- [`document\dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L36898)
- [`document\dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L36903)
- [`document\dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L36908)
- [`document\dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L36918)
- [`document\dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L36923)
- [`document\dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L36928)
- [`document\dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L36933)
- [`document\dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L36735)
- [`document\dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L36938)
- [`document\dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36943)
- [`document\dom\dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L36778)
- [`document\dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L36747)
- [`document\dom\dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L36819)
- [`document\dom\dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L36824)
- [`document\dom\dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L36723)
- [`document\dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L36847)
- [`document\dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L36752)
- [`document\dom\dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L36679)
- [`document\dom\dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L36684)
- [`document\dom\dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L36802)
- [`document\dom\dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L36765)
- [`document\dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L36954)
- [`document\dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L36835)
- [`document\dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L36705)
- [`document\dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L32384)
- [`document\dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L36689)
- [`document\dom\dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L36694)
- [`document\dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36585)
- [`document\dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L36559)
- [`document\dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L36564)

### Элементы, атрибуты и пространства имён

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `attr` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `map`, `length`, `classes`, `n_classes` | Коллекция, индекс/имя элемента и место для её длины. Classes с n_classes представляет массив имён классов элемента. |

- [`document\dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L33446)
- [`document\dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L35767)
- [`document\dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35745)
- [`document\dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L35797)
- [`document\dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35820)
- [`document\dom\dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L35434)
- [`document\dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35750)
- [`document\dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L35802)
- [`document\dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L35871)
- [`document\dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35662)
- [`document\dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L35755)
- [`document\dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35807)
- [`document\dom\dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L35721)
- [`document\dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L35709)
- [`document\dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L35733)
- [`document\dom\dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L35844)
- [`document\dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L35667)
- [`document\dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35348)
- [`document\dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35784)
- [`document\dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L35772)
- [`document\dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L35353)
- [`document\dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L35358)
- [`document\dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35833)
- [`document\dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L32308)
- [`document\dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L32296)
- [`document\dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L32336)
- [`document\dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L36669)
- [`document\dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L36653)
- [`document\dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L36658)

### Текст, комментарии и символьные данные

| Аргументы | Назначение и использование |
| --- | --- |
| `cdata` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `data`, `result`, `text`, `content` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `offset`, `count`, `length` | Позиция и число символов в character data. При insert/delete/replace выбирают участок текста; length получает текущую длину. |

- [`document\dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L33580)
- [`document\dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L32862)
- [`document\dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L33585)
- [`document\dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L33601)
- [`document\dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L32808)
- [`document\dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L32876)
- [`document\dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L33590)
- [`document\dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L32881)
- [`document\dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L38300)
- [`document\dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L38305)
- [`document\dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L38289)
- [`document\dom\dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L32849)

### Специализированные элементы HTML

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Свойства конкретного HTML-элемента; get читает, set меняет их. При обходе root/mask задают корень и набор узлов, cb/pw — обработчик и его состояние. |

- [`document\dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L35445)
- [`document\dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L35488)
- [`document\dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L35929)
- [`document\dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L35450)
- [`document\dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L35493)
- [`document\dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L32581)
- [`document\dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L34352)
- [`document\dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L34357)
- [`document\dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L37088)
- [`document\dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L37206)
- [`document\dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32669)
- [`document\dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32713)
- [`document\dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L34416)
- [`document\dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31843)
- [`document\dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L35276)
- [`document\dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L35281)
- [`document\dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L34421)
- [`document\dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31848)
- [`document\dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L34384)
- [`document\dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L34565)
- [`document\dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L34969)
- [`document\dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L34389)
- [`document\dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L34570)
- [`document\dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L34974)
- [`document\dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L35286)
- [`document\dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L35291)
- [`document\dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L35296)
- [`document\dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L34883)
- [`document\dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L35934)
- [`document\dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L35224)
- [`document\dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L35301)
- [`document\dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L31961)
- [`document\dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L34979)
- [`document\dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L35229)
- [`document\dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L34905)
- [`document\dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L34910)
- [`document\dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L35260)
- [`document\dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L35316)
- [`document\dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L35265)
- [`document\dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34233)
- [`document\dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35085)
- [`document\dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L35177)
- [`document\dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35090)
- [`document\dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L32191)
- [`document\dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L34426)
- [`document\dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31853)
- [`document\dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L34336)
- [`document\dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L34479)
- [`document\dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L34341)
- [`document\dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L34484)
- [`document\dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L34431)
- [`document\dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L35011)
- [`document\dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35105)
- [`document\dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31858)
- [`document\dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L32169)
- [`document\dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35110)
- [`document\dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L37227)
- [`document\dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L37249)
- [`document\dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32027)
- [`document\dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L37254)
- [`document\dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L35321)
- [`document\dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L35326)
- [`document\dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L36114)
- [`document\dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32223)
- [`document\dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L35401)
- [`document\dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L35406)
- [`document\dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L34436)
- [`document\dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35145)
- [`document\dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31863)
- [`document\dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35150)
- [`document\dom\libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L31776)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
