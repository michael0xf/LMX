# Документы и структура страницы

Документы и структура страницы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L31754) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-document"></a>
## Документы и структура страницы

Документ создаёт принадлежащие ему элементы, текст и атрибуты. Import копирует узел из другого документа, adopt переносит его принадлежность; свойства HTML-документа читаются отдельными методами.

### Создание узлов документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |

- [`document\dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L33811)
- [`document\dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L33842)
- [`document\dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L33754)
- [`document\dom\dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L33759)
- [`document\dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L33895)
- [`document\dom\dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L33962)
- [`document\dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L33847)
- [`document\dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L33816)
- [`document\dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L33987)
- [`document\dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L33764)

### Поиск, импорт и принадлежность

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `node`, `deep` | Узлы вставки, замены и сравнения. Ref_child задаёт место перед существующим ребёнком, deep включает копирование вложенных узлов. |

- [`document\dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L33873)
- [`document\dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L33787)
- [`document\dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L33974)
- [`document\dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L33829)
- [`document\dom\dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L32322)
- [`document\dom\dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L33669)
- [`document\dom\dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L33861)

### Сведения и свойства документа

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result`, `text`, `title`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L33900)
- [`document\dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L33905)
- [`document\dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L33910)
- [`document\dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L33915)
- [`document\dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L33925)
- [`document\dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L33930)
- [`document\dom\dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L33935)
- [`document\dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L33940)
- [`document\dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L33945)
- [`document\dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L33950)
- [`document\dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L32272)
- [`document\dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L31821)
- [`document\dom\dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L34030)
- [`document\dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L31810)
- [`document\dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34052)
- [`document\dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L34063)
- [`document\dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L34068)
- [`document\dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L34073)
- [`document\dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L34078)
- [`document\dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L34083)
- [`document\dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L34088)
- [`document\dom\dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L33674)
- [`document\dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L33690)
- [`document\dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L33737)
- [`document\dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L33775)
- [`document\dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L33799)
- [`document\dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L33726)
- [`document\dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L33884)
- [`document\dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L34014)
- [`document\dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L34041)
- [`document\dom\dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L33679)
- [`document\dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L33695)
- [`document\dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L33742)
- [`document\dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L34019)
- [`document\dom\dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L33998)
- [`document\dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L34003)

### Служебные элементы страницы

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Свойства документа/элемента: body, cookie, адрес, версия, язык и идентификаторы. В паре get/set одно имя обозначает читаемое или устанавливаемое свойство. |

- [`document\dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L35546)
- [`document\dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L36024)
- [`document\dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L35551)
- [`document\dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L36029)
- [`document\dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L34169)
- [`document\dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L34278)
- [`document\dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34294)
- [`document\dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L34730)
- [`document\dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L35059)
- [`document\dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L35161)
- [`document\dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L34174)
- [`document\dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L34283)
- [`document\dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L34299)
- [`document\dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L34735)
- [`document\dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L35064)
- [`document\dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L35166)
- [`document\dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L35417)
- [`document\dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L35461)
- [`document\dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L35578)
- [`document\dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L35594)
- [`document\dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L36072)
- [`document\dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L36056)
- [`document\dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L35422)
- [`document\dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L35466)
- [`document\dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L35583)
- [`document\dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L35599)
- [`document\dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L36061)
- [`document\dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L35855)
- [`document\dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L35860)
- [`document\dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L36088)
- [`document\dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L36093)
- [`document\dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L34447)
- [`document\dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L34676)
- [`document\dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L34835)
- [`document\dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L34953)
- [`document\dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L34452)
- [`document\dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L34681)
- [`document\dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L34840)
- [`document\dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L34958)
- [`document\dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L34255)
- [`document\dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L34320)
- [`document\dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L34506)
- [`document\dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L34581)
- [`document\dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L35562)
- [`document\dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L34995)
- [`document\dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L36040)
- [`document\dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35120)
- [`document\dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L31832)
- [`document\dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L34325)
- [`document\dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L31885)
- [`document\dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L32283)
- [`document\dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L35567)
- [`document\dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L35000)
- [`document\dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L36045)
- [`document\dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35125)
- [`document\dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L34527)
- [`document\dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L34782)
- [`document\dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35135)
- [`document\dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31906)
- [`document\dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L34787)
- [`document\dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35140)
- [`document\dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L35069)
- [`document\dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L35074)
- [`document\dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L32923)
- [`document\dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L37426)
- [`document\dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L36138)
- [`document\dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L36150)
- [`document\dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L36814)
- [`document\dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L36913)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
