# Документы и структура страницы

Документы и структура страницы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-document"></a>
## Документы и структура страницы

Документ создаёт принадлежащие ему элементы, текст и атрибуты. Import копирует узел из другого документа, adopt переносит его принадлежность; свойства HTML-документа читаются отдельными методами.

### Создание узлов документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7463)
- [`document\dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7477)
- [`document\dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7492)
- [`document\dom\dom_document_create_comment`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7506)
- [`document\dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7520)
- [`document\dom\dom_document_create_element`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7533)
- [`document\dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7547)
- [`document\dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7562)
- [`document\dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7576)
- [`document\dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7591)

### Поиск, импорт и принадлежность

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `node`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document\dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7449)
- [`document\dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7644)
- [`document\dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7658)
- [`document\dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7672)
- [`document\dom\dom_document_import_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7791)
- [`document\dom\dom_document_normalize`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7806)
- [`document\dom\dom_document_rename_node`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7818)

### Сведения и свойства документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `text`, `title`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7605)
- [`document\dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7618)
- [`document\dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7631)
- [`document\dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7687)
- [`document\dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7713)
- [`document\dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7726)
- [`document\dom\dom_document_get_uri`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7739)
- [`document\dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7752)
- [`document\dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7765)
- [`document\dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7778)
- [`document\dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7834)
- [`document\dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7847)
- [`document\dom\dom_document_set_uri`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7860)
- [`document\dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7873)
- [`document\dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7886)
- [`document\dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7899)
- [`document\dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7912)
- [`document\dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7925)
- [`document\dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7938)
- [`document\dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7951)
- [`document\dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7964)
- [`document\dom\dom_html_document_close`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9936)
- [`document\dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9974)
- [`document\dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9987)
- [`document\dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10000)
- [`document\dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10013)
- [`document\dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10053)
- [`document\dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10066)
- [`document\dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10079)
- [`document\dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10092)
- [`document\dom\dom_html_document_open`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10105)
- [`document\dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10117)
- [`document\dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10130)
- [`document\dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10143)
- [`document\dom\dom_html_document_write`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10156)
- [`document\dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10169)

### Служебные элементы страницы

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9273)
- [`document\dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9286)
- [`document\dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9299)
- [`document\dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9312)
- [`document\dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9403)
- [`document\dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9416)
- [`document\dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9429)
- [`document\dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9442)
- [`document\dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9455)
- [`document\dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9468)
- [`document\dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9481)
- [`document\dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9494)
- [`document\dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9507)
- [`document\dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9520)
- [`document\dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9533)
- [`document\dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9546)
- [`document\dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10182)
- [`document\dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10195)
- [`document\dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10208)
- [`document\dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10221)
- [`document\dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10234)
- [`document\dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10247)
- [`document\dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10260)
- [`document\dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10273)
- [`document\dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10286)
- [`document\dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10299)
- [`document\dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10312)
- [`document\dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10869)
- [`document\dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10882)
- [`document\dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11025)
- [`document\dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11038)
- [`document\dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12646)
- [`document\dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12659)
- [`document\dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12672)
- [`document\dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12685)
- [`document\dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12698)
- [`document\dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12711)
- [`document\dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12724)
- [`document\dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12737)
- [`document\dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13842)
- [`document\dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13855)
- [`document\dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13868)
- [`document\dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13894)
- [`document\dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13907)
- [`document\dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13920)
- [`document\dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13933)
- [`document\dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13946)
- [`document\dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13959)
- [`document\dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13972)
- [`document\dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13985)
- [`document\dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14011)
- [`document\dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14024)
- [`document\dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14037)
- [`document\dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14050)
- [`document\dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14063)
- [`document\dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14347)
- [`document\dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14360)
- [`document\dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14373)
- [`document\dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14386)
- [`document\dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14399)
- [`document\dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14412)
- [`document\dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16060)
- [`document\dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16073)
- [`document\dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16245)
- [`document\dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16263)
- [`document\dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16278)
- [`document\dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16292)
- [`document\dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16382)
- [`document\dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16554)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
