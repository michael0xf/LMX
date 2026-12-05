# Документы и структура страницы

Документы и структура страницы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L35255) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-document"></a>
## Документы и структура страницы

Документ создаёт принадлежащие ему элементы, текст и атрибуты. Import копирует узел из другого документа, adopt переносит его принадлежность; свойства HTML-документа читаются отдельными методами.

### Создание узлов документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L50157)
- [`document\dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L50158)
- [`document\dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L50159)
- [`document\dom\dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L50160)
- [`document\dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L50161)
- [`document\dom\dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L50162)
- [`document\dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L50163)
- [`document\dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L50164)
- [`document\dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L50165)
- [`document\dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L50166)

### Поиск, импорт и принадлежность

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `node`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document\dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L50156)
- [`document\dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L50170)
- [`document\dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L50171)
- [`document\dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L50172)
- [`document\dom\dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L50181)
- [`document\dom\dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L50182)
- [`document\dom\dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L50183)

### Сведения и свойства документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `text`, `title`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L50167)
- [`document\dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L50168)
- [`document\dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L50169)
- [`document\dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L50173)
- [`document\dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L50175)
- [`document\dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L50176)
- [`document\dom\dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L50177)
- [`document\dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L50178)
- [`document\dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L50179)
- [`document\dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L50180)
- [`document\dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L50184)
- [`document\dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L50185)
- [`document\dom\dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L50186)
- [`document\dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L50187)
- [`document\dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L50188)
- [`document\dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L50189)
- [`document\dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L50190)
- [`document\dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L50191)
- [`document\dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L50192)
- [`document\dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L50193)
- [`document\dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L50194)
- [`document\dom\dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L50343)
- [`document\dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L50346)
- [`document\dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L50347)
- [`document\dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L50348)
- [`document\dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L50349)
- [`document\dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L50352)
- [`document\dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L50353)
- [`document\dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L50354)
- [`document\dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L50355)
- [`document\dom\dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L50356)
- [`document\dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L50357)
- [`document\dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L50358)
- [`document\dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L50359)
- [`document\dom\dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L50360)
- [`document\dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L50361)

### Служебные элементы страницы

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L50292)
- [`document\dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L50293)
- [`document\dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L50294)
- [`document\dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L50295)
- [`document\dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L50302)
- [`document\dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L50303)
- [`document\dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50304)
- [`document\dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L50305)
- [`document\dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L50306)
- [`document\dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L50307)
- [`document\dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L50308)
- [`document\dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L50309)
- [`document\dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50310)
- [`document\dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L50311)
- [`document\dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L50312)
- [`document\dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L50313)
- [`document\dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L50362)
- [`document\dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L50363)
- [`document\dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L50364)
- [`document\dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L50365)
- [`document\dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L50366)
- [`document\dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L50367)
- [`document\dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L50368)
- [`document\dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L50369)
- [`document\dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L50370)
- [`document\dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L50371)
- [`document\dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L50372)
- [`document\dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L50415)
- [`document\dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L50416)
- [`document\dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L50427)
- [`document\dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L50428)
- [`document\dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L50552)
- [`document\dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L50553)
- [`document\dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50554)
- [`document\dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L50555)
- [`document\dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L50556)
- [`document\dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L50557)
- [`document\dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50558)
- [`document\dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L50559)
- [`document\dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L50644)
- [`document\dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L50645)
- [`document\dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L50646)
- [`document\dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L50648)
- [`document\dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L50649)
- [`document\dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L50650)
- [`document\dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L50651)
- [`document\dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50652)
- [`document\dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L50653)
- [`document\dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L50654)
- [`document\dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L50655)
- [`document\dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L50657)
- [`document\dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L50658)
- [`document\dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L50659)
- [`document\dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L50660)
- [`document\dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50661)
- [`document\dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50683)
- [`document\dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L50684)
- [`document\dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50685)
- [`document\dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50686)
- [`document\dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L50687)
- [`document\dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L50688)
- [`document\dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L50815)
- [`document\dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L50816)
- [`document\dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L50829)
- [`document\dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L50830)
- [`document\dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L50831)
- [`document\dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L50832)
- [`document\dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L50839)
- [`document\dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L50852)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
