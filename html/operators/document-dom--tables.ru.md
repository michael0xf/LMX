# Таблицы

Таблицы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L35255) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-tables"></a>
## Таблицы

Таблица DOM содержит секции, строки и ячейки. Операции вставки меняют состав, а свойства ячеек и столбцов задают объединение, выравнивание и оформление.

### Таблица и секции

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `table`, `table_section` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50689)
- [`document\dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50690)
- [`document\dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L50732)
- [`document\dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L50733)
- [`document\dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L50734)
- [`document\dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L50735)
- [`document\dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L50736)
- [`document\dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L50737)
- [`document\dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L50738)
- [`document\dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50739)
- [`document\dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50740)
- [`document\dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L50741)
- [`document\dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L50742)
- [`document\dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L50743)
- [`document\dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L50744)
- [`document\dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L50745)
- [`document\dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L50746)
- [`document\dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L50747)
- [`document\dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L50748)
- [`document\dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L50749)
- [`document\dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L50750)
- [`document\dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L50751)
- [`document\dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50752)
- [`document\dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L50753)
- [`document\dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50754)
- [`document\dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50755)
- [`document\dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L50756)
- [`document\dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L50757)
- [`document\dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L50758)
- [`document\dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L50759)
- [`document\dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L50760)
- [`document\dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L50761)
- [`document\dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L50762)
- [`document\dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L50763)
- [`document\dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L50764)
- [`document\dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50765)
- [`document\dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L50781)
- [`document\dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50782)
- [`document\dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L50783)
- [`document\dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50784)
- [`document\dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L50785)
- [`document\dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L50786)
- [`document\dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L50787)
- [`document\dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50788)
- [`document\dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L50789)
- [`document\dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50790)
- [`document\dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L50791)

### Строки

| Аргументы | Назначение и использование |
| --- | --- |
| `table`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `cells`, `cell` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L50766)
- [`document\dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50767)
- [`document\dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50768)
- [`document\dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L50769)
- [`document\dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L50770)
- [`document\dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50771)
- [`document\dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L50772)
- [`document\dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L50773)
- [`document\dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L50774)
- [`document\dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L50775)
- [`document\dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50776)
- [`document\dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50777)
- [`document\dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L50778)
- [`document\dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50779)
- [`document\dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L50780)

### Ячейки

| Аргументы | Назначение и использование |
| --- | --- |
| `table_cell`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L50691)
- [`document\dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50692)
- [`document\dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L50693)
- [`document\dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50694)
- [`document\dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L50695)
- [`document\dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L50696)
- [`document\dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50697)
- [`document\dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L50698)
- [`document\dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L50699)
- [`document\dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L50700)
- [`document\dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L50701)
- [`document\dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L50702)
- [`document\dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L50703)
- [`document\dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L50704)
- [`document\dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50705)
- [`document\dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L50706)
- [`document\dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50707)
- [`document\dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L50708)
- [`document\dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L50709)
- [`document\dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L50710)
- [`document\dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50711)
- [`document\dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L50712)
- [`document\dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L50713)
- [`document\dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L50714)
- [`document\dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L50715)
- [`document\dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L50716)
- [`document\dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L50717)
- [`document\dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L50718)
- [`document\dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50719)

### Столбцы и группы столбцов

| Аргументы | Назначение и использование |
| --- | --- |
| `table_col` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L50720)
- [`document\dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L50721)
- [`document\dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50722)
- [`document\dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L50723)
- [`document\dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L50724)
- [`document\dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L50725)
- [`document\dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L50726)
- [`document\dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L50727)
- [`document\dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L50728)
- [`document\dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L50729)
- [`document\dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L50730)
- [`document\dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L50731)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
