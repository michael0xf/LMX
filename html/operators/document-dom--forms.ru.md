# Формы и элементы ввода

Формы и элементы ввода — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-forms"></a>
## Формы и элементы ввода

Элементы формы хранят значение, состояние выбора и доступность. Input, select, textarea и button имеют собственные наборы свойств; get читает свойство, set изменяет его.

### Формы и их параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `action`, `method`, `enctype`, `accept_charset`, `target` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `col`, `len` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom_html_form_element_get_accept_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10416)
- [`document\dom\dom_html_form_element_get_action`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10429)
- [`document\dom\dom_html_form_element_get_elements`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10442)
- [`document\dom\dom_html_form_element_get_enctype`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10455)
- [`document\dom\dom_html_form_element_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10468)
- [`document\dom\dom_html_form_element_get_method`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10481)
- [`document\dom\dom_html_form_element_get_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10494)
- [`document\dom\dom_html_form_element_reset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10507)
- [`document\dom\dom_html_form_element_set_accept_charset`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10519)
- [`document\dom\dom_html_form_element_set_action`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10532)
- [`document\dom\dom_html_form_element_set_enctype`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10545)
- [`document\dom\dom_html_form_element_set_method`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10558)
- [`document\dom\dom_html_form_element_set_target`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10571)
- [`document\dom\dom_html_form_element_submit`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10584)

### Input и button

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `button`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `form`, `type`, `default_value` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `tab_index`, `access_key`, `checked`, `default_checked`, `read_only`, `max_length`, `size` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_button_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9585)
- [`document\dom\dom_html_button_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9598)
- [`document\dom\dom_html_button_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9611)
- [`document\dom\dom_html_button_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9624)
- [`document\dom\dom_html_button_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9637)
- [`document\dom\dom_html_button_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9650)
- [`document\dom\dom_html_button_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9663)
- [`document\dom\dom_html_button_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9676)
- [`document\dom\dom_html_button_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9689)
- [`document\dom\dom_html_button_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9702)
- [`document\dom\dom_html_button_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9715)
- [`document\dom\dom_html_button_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L9728)
- [`document\dom\dom_html_input_element_blur`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11636)
- [`document\dom\dom_html_input_element_click`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11648)
- [`document\dom\dom_html_input_element_focus`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11660)
- [`document\dom\dom_html_input_element_get_accept`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11672)
- [`document\dom\dom_html_input_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11685)
- [`document\dom\dom_html_input_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11698)
- [`document\dom\dom_html_input_element_get_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11711)
- [`document\dom\dom_html_input_element_get_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11724)
- [`document\dom\dom_html_input_element_get_default_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11737)
- [`document\dom\dom_html_input_element_get_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11750)
- [`document\dom\dom_html_input_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11763)
- [`document\dom\dom_html_input_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11776)
- [`document\dom\dom_html_input_element_get_max_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11789)
- [`document\dom\dom_html_input_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11802)
- [`document\dom\dom_html_input_element_get_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11815)
- [`document\dom\dom_html_input_element_get_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11828)
- [`document\dom\dom_html_input_element_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11841)
- [`document\dom\dom_html_input_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11854)
- [`document\dom\dom_html_input_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11867)
- [`document\dom\dom_html_input_element_get_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11880)
- [`document\dom\dom_html_input_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11893)
- [`document\dom\dom_html_input_element_select`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11906)
- [`document\dom\dom_html_input_element_set_accept`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11918)
- [`document\dom\dom_html_input_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11931)
- [`document\dom\dom_html_input_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11944)
- [`document\dom\dom_html_input_element_set_alt`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11957)
- [`document\dom\dom_html_input_element_set_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11970)
- [`document\dom\dom_html_input_element_set_default_checked`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11983)
- [`document\dom\dom_html_input_element_set_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L11996)
- [`document\dom\dom_html_input_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12009)
- [`document\dom\dom_html_input_element_set_max_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12022)
- [`document\dom\dom_html_input_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12035)
- [`document\dom\dom_html_input_element_set_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12048)
- [`document\dom\dom_html_input_element_set_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12061)
- [`document\dom\dom_html_input_element_set_src`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12074)
- [`document\dom\dom_html_input_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12087)
- [`document\dom\dom_html_input_element_set_use_map`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12100)
- [`document\dom\dom_html_input_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12113)

### Выбор из списка

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `node` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name`, `text` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `value`, `form`, `name`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `selected`, `default_selected`, `multiple`, `size`, `tab_index` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `option`, `col`, `index`, `len`, `node`, `select`, `before`, `opt_group` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom__html_select_element_add`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7119)
- [`document\dom\dom__html_select_element_get_options`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7133)
- [`document\dom\dom_html_opt_group_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13361)
- [`document\dom\dom_html_option_element_get_default_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13413)
- [`document\dom\dom_html_option_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13426)
- [`document\dom\dom_html_option_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13439)
- [`document\dom\dom_html_option_element_get_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13452)
- [`document\dom\dom_html_option_element_get_label`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13465)
- [`document\dom\dom_html_option_element_get_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13478)
- [`document\dom\dom_html_option_element_get_text`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13491)
- [`document\dom\dom_html_option_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13504)
- [`document\dom\dom_html_option_element_set_default_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13517)
- [`document\dom\dom_html_option_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13530)
- [`document\dom\dom_html_option_element_set_label`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13543)
- [`document\dom\dom_html_option_element_set_selected`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13556)
- [`document\dom\dom_html_option_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13569)
- [`document\dom\dom_html_options_collection_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13582)
- [`document\dom\dom_html_options_collection_item`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13595)
- [`document\dom\dom_html_options_collection_named_item`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13609)
- [`document\dom\dom_html_options_collection_ref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13623)
- [`document\dom\dom_html_options_collection_set_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13635)
- [`document\dom\dom_html_options_collection_unref`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L13648)
- [`document\dom\dom_html_select_element_blur`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14076)
- [`document\dom\dom_html_select_element_focus`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14088)
- [`document\dom\dom_html_select_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14100)
- [`document\dom\dom_html_select_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14113)
- [`document\dom\dom_html_select_element_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14126)
- [`document\dom\dom_html_select_element_get_multiple`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14139)
- [`document\dom\dom_html_select_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14152)
- [`document\dom\dom_html_select_element_get_selected_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14165)
- [`document\dom\dom_html_select_element_get_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14178)
- [`document\dom\dom_html_select_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14191)
- [`document\dom\dom_html_select_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14204)
- [`document\dom\dom_html_select_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14217)
- [`document\dom\dom_html_select_element_remove`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14230)
- [`document\dom\dom_html_select_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14243)
- [`document\dom\dom_html_select_element_set_length`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14256)
- [`document\dom\dom_html_select_element_set_multiple`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14269)
- [`document\dom\dom_html_select_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14282)
- [`document\dom\dom_html_select_element_set_selected_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14295)
- [`document\dom\dom_html_select_element_set_size`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14308)
- [`document\dom\dom_html_select_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14321)
- [`document\dom\dom_html_select_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14334)

### Многострочный текст

| Аргументы | Назначение и использование |
| --- | --- |
| `text_area`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `value`, `name` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `name`, `value`, `default_value`, `form`, `type` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `disabled`, `read_only`, `rows`, `cols`, `tab_index`, `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |

- [`document\dom\dom_html_text_area_element_blur`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15764)
- [`document\dom\dom_html_text_area_element_focus`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15776)
- [`document\dom\dom_html_text_area_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15788)
- [`document\dom\dom_html_text_area_element_get_cols`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15801)
- [`document\dom\dom_html_text_area_element_get_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15814)
- [`document\dom\dom_html_text_area_element_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15827)
- [`document\dom\dom_html_text_area_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15840)
- [`document\dom\dom_html_text_area_element_get_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15853)
- [`document\dom\dom_html_text_area_element_get_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15866)
- [`document\dom\dom_html_text_area_element_get_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15879)
- [`document\dom\dom_html_text_area_element_get_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15892)
- [`document\dom\dom_html_text_area_element_get_type`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15905)
- [`document\dom\dom_html_text_area_element_get_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15918)
- [`document\dom\dom_html_text_area_element_select`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15931)
- [`document\dom\dom_html_text_area_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15943)
- [`document\dom\dom_html_text_area_element_set_cols`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15956)
- [`document\dom\dom_html_text_area_element_set_default_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15969)
- [`document\dom\dom_html_text_area_element_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15982)
- [`document\dom\dom_html_text_area_element_set_name`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15995)
- [`document\dom\dom_html_text_area_element_set_read_only`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16008)
- [`document\dom\dom_html_text_area_element_set_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16021)
- [`document\dom\dom_html_text_area_element_set_tab_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16034)
- [`document\dom\dom_html_text_area_element_set_value`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L16047)

### Метки, группы и вспомогательные свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `ele`, `doc` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `result` | Имя, пространство имён, текст или значение свойства. Get-методы записывают полученное свойство через параметр результата; set-методы принимают новое значение. |
| `form` | Связь с формой, её адрес/метод/кодировка или строковое значение поля. Default_value и value представляют исходное и текущее значения. |
| `access_key` | Состояние доступности/выбора и ограничения ввода. Checked/selected отражают текущее состояние, default_* — исходное; rows/cols задают размеры текстового поля. |
| `html_for`, `col` | Элемент списка и место его вставки, индекс или возвращаемая коллекция. Html_for связывает label с идентификатором элемента формы. |

- [`document\dom\dom_document_get_input_encoding`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L7700)
- [`document\dom\dom_html_document_get_forms`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10027)
- [`document\dom\dom_html_field_set_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L10325)
- [`document\dom\dom_html_isindex_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12126)
- [`document\dom\dom_html_label_element_get_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12165)
- [`document\dom\dom_html_label_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12178)
- [`document\dom\dom_html_label_element_get_html_for`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12191)
- [`document\dom\dom_html_label_element_set_access_key`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12204)
- [`document\dom\dom_html_label_element_set_html_for`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12217)
- [`document\dom\dom_html_legend_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12256)
- [`document\dom\dom_html_object_element_get_form`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L12919)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
