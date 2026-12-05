# Документы и структура страницы

Документы и структура страницы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-document"></a>
## Документы и структура страницы

Документ создаёт принадлежащие ему элементы, текст и атрибуты. Import копирует узел из другого документа, adopt переносит его принадлежность; свойства HTML-документа читаются отдельными методами.

### Создание узлов документа

- `document\dom\dom_document_create_attribute`
- `document\dom\dom_document_create_attribute_ns`
- `document\dom\dom_document_create_cdata_section`
- `document\dom\dom_document_create_comment`
- `document\dom\dom_document_create_document_fragment`
- `document\dom\dom_document_create_element`
- `document\dom\dom_document_create_element_ns`
- `document\dom\dom_document_create_entity_reference`
- `document\dom\dom_document_create_processing_instruction`
- `document\dom\dom_document_create_text_node`

### Поиск, импорт и принадлежность

- `document\dom\dom_document_adopt_node`
- `document\dom\dom_document_get_element_by_id`
- `document\dom\dom_document_get_elements_by_tag_name`
- `document\dom\dom_document_get_elements_by_tag_name_ns`
- `document\dom\dom_document_import_node`
- `document\dom\dom_document_normalize`
- `document\dom\dom_document_rename_node`

### Сведения и свойства документа

- `document\dom\dom_document_get_doctype`
- `document\dom\dom_document_get_document_element`
- `document\dom\dom_document_get_dom_config`
- `document\dom\dom_document_get_implementation`
- `document\dom\dom_document_get_quirks_mode`
- `document\dom\dom_document_get_strict_error_checking`
- `document\dom\dom_document_get_uri`
- `document\dom\dom_document_get_xml_encoding`
- `document\dom\dom_document_get_xml_standalone`
- `document\dom\dom_document_get_xml_version`
- `document\dom\dom_document_set_quirks_mode`
- `document\dom\dom_document_set_strict_error_checking`
- `document\dom\dom_document_set_uri`
- `document\dom\dom_document_set_xml_standalone`
- `document\dom\dom_document_set_xml_version`
- `document\dom\dom_document_type_get_entities`
- `document\dom\dom_document_type_get_internal_subset`
- `document\dom\dom_document_type_get_name`
- `document\dom\dom_document_type_get_notations`
- `document\dom\dom_document_type_get_public_id`
- `document\dom\dom_document_type_get_system_id`
- `document\dom\dom_html_document_close`
- `document\dom\dom_html_document_get_body`
- `document\dom\dom_html_document_get_cookie`
- `document\dom\dom_html_document_get_domain`
- `document\dom\dom_html_document_get_elements_by_name`
- `document\dom\dom_html_document_get_links`
- `document\dom\dom_html_document_get_referrer`
- `document\dom\dom_html_document_get_title`
- `document\dom\dom_html_document_get_url`
- `document\dom\dom_html_document_open`
- `document\dom\dom_html_document_set_body`
- `document\dom\dom_html_document_set_cookie`
- `document\dom\dom_html_document_set_title`
- `document\dom\dom_html_document_write`
- `document\dom\dom_html_document_writeln`

### Служебные элементы страницы

- `document\dom\dom_html_base_element_get_href`
- `document\dom\dom_html_base_element_get_target`
- `document\dom\dom_html_base_element_set_href`
- `document\dom\dom_html_base_element_set_target`
- `document\dom\dom_html_body_element_get_a_link`
- `document\dom\dom_html_body_element_get_background`
- `document\dom\dom_html_body_element_get_bg_color`
- `document\dom\dom_html_body_element_get_link`
- `document\dom\dom_html_body_element_get_text`
- `document\dom\dom_html_body_element_get_v_link`
- `document\dom\dom_html_body_element_set_a_link`
- `document\dom\dom_html_body_element_set_background`
- `document\dom\dom_html_body_element_set_bg_color`
- `document\dom\dom_html_body_element_set_link`
- `document\dom\dom_html_body_element_set_text`
- `document\dom\dom_html_body_element_set_v_link`
- `document\dom\dom_html_element_get_class_name`
- `document\dom\dom_html_element_get_dir`
- `document\dom\dom_html_element_get_id`
- `document\dom\dom_html_element_get_lang`
- `document\dom\dom_html_element_get_tag_type`
- `document\dom\dom_html_element_get_title`
- `document\dom\dom_html_element_set_class_name`
- `document\dom\dom_html_element_set_dir`
- `document\dom\dom_html_element_set_id`
- `document\dom\dom_html_element_set_lang`
- `document\dom\dom_html_element_set_title`
- `document\dom\dom_html_head_element_get_profile`
- `document\dom\dom_html_head_element_set_profile`
- `document\dom\dom_html_html_element_get_version`
- `document\dom\dom_html_html_element_set_version`
- `document\dom\dom_html_meta_element_get_content`
- `document\dom\dom_html_meta_element_get_http_equiv`
- `document\dom\dom_html_meta_element_get_name`
- `document\dom\dom_html_meta_element_get_scheme`
- `document\dom\dom_html_meta_element_set_content`
- `document\dom\dom_html_meta_element_set_http_equiv`
- `document\dom\dom_html_meta_element_set_name`
- `document\dom\dom_html_meta_element_set_scheme`
- `document\dom\dom_html_script_element_get_async`
- `document\dom\dom_html_script_element_get_charset`
- `document\dom\dom_html_script_element_get_defer`
- `document\dom\dom_html_script_element_get_flags`
- `document\dom\dom_html_script_element_get_html_for`
- `document\dom\dom_html_script_element_get_src`
- `document\dom\dom_html_script_element_get_text`
- `document\dom\dom_html_script_element_get_type`
- `document\dom\dom_html_script_element_set_async`
- `document\dom\dom_html_script_element_set_charset`
- `document\dom\dom_html_script_element_set_defer`
- `document\dom\dom_html_script_element_set_flags`
- `document\dom\dom_html_script_element_set_html_for`
- `document\dom\dom_html_script_element_set_src`
- `document\dom\dom_html_script_element_set_text`
- `document\dom\dom_html_script_element_set_type`
- `document\dom\dom_html_style_element_get_disabled`
- `document\dom\dom_html_style_element_get_media`
- `document\dom\dom_html_style_element_get_type`
- `document\dom\dom_html_style_element_set_disabled`
- `document\dom\dom_html_style_element_set_media`
- `document\dom\dom_html_style_element_set_type`
- `document\dom\dom_html_title_element_get_text`
- `document\dom\dom_html_title_element_set_text`
- `document\dom\dom_implementation_create_document`
- `document\dom\dom_implementation_create_document_type`
- `document\dom\dom_implementation_get_feature`
- `document\dom\dom_implementation_has_feature`
- `document\dom\dom_node_compare_document_position`
- `document\dom\dom_node_get_owner_document`

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
