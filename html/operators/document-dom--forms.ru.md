# Формы и элементы ввода

Формы и элементы ввода — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L35255) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-forms"></a>
## Формы и элементы ввода

Элементы формы хранят значение, состояние выбора и доступность. Input, select, textarea и button имеют собственные наборы свойств; get читает свойство, set изменяет его.

### Формы и их параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `col`, `len` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L50380)
- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/document.lm2#L50381)
- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/document.lm2#L50382)
- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/document.lm2#L50383)
- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L50384)
- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/document.lm2#L50385)
- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L50386)
- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/document.lm2#L50387)
- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/document.lm2#L50388)
- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/document.lm2#L50389)
- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/document.lm2#L50390)
- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/document.lm2#L50391)
- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L50392)
- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/document.lm2#L50393)

### Input и button

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `button`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `form`, `type`, `default_value` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L50316)
- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50317)
- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50318)
- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50319)
- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50320)
- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50321)
- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L50322)
- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L50323)
- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50324)
- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50325)
- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50326)
- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L50327)
- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/document.lm2#L50474)
- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/document.lm2#L50475)
- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/document.lm2#L50476)
- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/document.lm2#L50477)
- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L50478)
- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50479)
- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/document.lm2#L50480)
- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/document.lm2#L50481)
- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/document.lm2#L50482)
- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L50483)
- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50484)
- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50485)
- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/document.lm2#L50486)
- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50487)
- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L50488)
- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L50489)
- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L50490)
- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50491)
- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50492)
- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/document.lm2#L50493)
- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L50494)
- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/document.lm2#L50495)
- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/document.lm2#L50496)
- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L50497)
- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50498)
- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/document.lm2#L50499)
- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/document.lm2#L50500)
- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/document.lm2#L50501)
- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L50502)
- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50503)
- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/document.lm2#L50504)
- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50505)
- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L50506)
- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L50507)
- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L50508)
- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50509)
- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/document.lm2#L50510)
- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L50511)

### Выбор из списка

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name`, `text` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `value`, `form`, `name`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/document.lm2#L50131)
- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/document.lm2#L50132)
- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50607)
- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/document.lm2#L50611)
- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50612)
- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50613)
- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/document.lm2#L50614)
- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L50615)
- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/document.lm2#L50616)
- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L50617)
- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L50618)
- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/document.lm2#L50619)
- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50620)
- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L50621)
- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/document.lm2#L50622)
- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L50623)
- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L50624)
- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/document.lm2#L50625)
- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L50626)
- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L50627)
- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/document.lm2#L50628)
- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L50629)
- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/document.lm2#L50662)
- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/document.lm2#L50663)
- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50664)
- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50665)
- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/document.lm2#L50666)
- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/document.lm2#L50667)
- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50668)
- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/document.lm2#L50669)
- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L50670)
- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50671)
- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50672)
- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L50673)
- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/document.lm2#L50674)
- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50675)
- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/document.lm2#L50676)
- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/document.lm2#L50677)
- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50678)
- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/document.lm2#L50679)
- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L50680)
- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50681)
- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L50682)

### Многострочный текст

| Аргументы | Назначение и использование |
| --- | --- |
| `text_area`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `default_value`, `form`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/document.lm2#L50792)
- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/document.lm2#L50793)
- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L50794)
- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/document.lm2#L50795)
- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/document.lm2#L50796)
- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L50797)
- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50798)
- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L50799)
- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/document.lm2#L50800)
- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L50801)
- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50802)
- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L50803)
- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L50804)
- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/document.lm2#L50805)
- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L50806)
- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/document.lm2#L50807)
- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/document.lm2#L50808)
- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L50809)
- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L50810)
- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/document.lm2#L50811)
- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/document.lm2#L50812)
- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/document.lm2#L50813)
- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L50814)

### Метки, группы и вспомогательные свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `form` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `html_for`, `col` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/document.lm2#L50174)
- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/document.lm2#L50350)
- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50373)
- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50512)
- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L50515)
- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50516)
- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L50517)
- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L50518)
- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L50519)
- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50522)
- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/document.lm2#L50573)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
