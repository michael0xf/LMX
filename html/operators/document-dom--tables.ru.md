# Таблицы

Таблицы — библиотека LibDOM.

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\dom`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibDOM | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов. |

<a id="purpose-tables"></a>
## Таблицы

Таблица DOM содержит секции, строки и ячейки. Операции вставки меняют состав, а свойства ячеек и столбцов задают объединение, выравнивание и оформление.

### Таблица и секции

| Аргументы | Назначение и использование |
| --- | --- |
| `element`, `table`, `table_section` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14425)
- [`document\dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14438)
- [`document\dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14984)
- [`document\dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14997)
- [`document\dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15010)
- [`document\dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15023)
- [`document\dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15035)
- [`document\dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15048)
- [`document\dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15060)
- [`document\dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15072)
- [`document\dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15085)
- [`document\dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15098)
- [`document\dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15111)
- [`document\dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15124)
- [`document\dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15137)
- [`document\dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15150)
- [`document\dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15163)
- [`document\dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15176)
- [`document\dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15189)
- [`document\dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15202)
- [`document\dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15215)
- [`document\dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15228)
- [`document\dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15241)
- [`document\dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15254)
- [`document\dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15268)
- [`document\dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15281)
- [`document\dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15294)
- [`document\dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15307)
- [`document\dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15320)
- [`document\dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15333)
- [`document\dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15346)
- [`document\dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15359)
- [`document\dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15372)
- [`document\dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15385)
- [`document\dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15398)
- [`document\dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15411)
- [`document\dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15620)
- [`document\dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15633)
- [`document\dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15646)
- [`document\dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15659)
- [`document\dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15672)
- [`document\dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15685)
- [`document\dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15698)
- [`document\dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15712)
- [`document\dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15725)
- [`document\dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15738)
- [`document\dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15751)

### Строки

| Аргументы | Назначение и использование |
| --- | --- |
| `table`, `element` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `index`, `cells`, `cell` | Позиция вставляемой/удаляемой строки или ячейки и получаемый узел/коллекция. Caption, t_head и t_foot задают соответствующие секции таблицы. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15424)
- [`document\dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15437)
- [`document\dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15450)
- [`document\dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15463)
- [`document\dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15476)
- [`document\dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15489)
- [`document\dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15502)
- [`document\dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15515)
- [`document\dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15528)
- [`document\dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15541)
- [`document\dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15555)
- [`document\dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15568)
- [`document\dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15581)
- [`document\dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15594)
- [`document\dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L15607)

### Ячейки

| Аргументы | Назначение и использование |
| --- | --- |
| `table_cell`, `ele` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14451)
- [`document\dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14464)
- [`document\dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14477)
- [`document\dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14490)
- [`document\dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14503)
- [`document\dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14516)
- [`document\dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14529)
- [`document\dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14542)
- [`document\dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14555)
- [`document\dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14568)
- [`document\dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14581)
- [`document\dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14594)
- [`document\dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14607)
- [`document\dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14620)
- [`document\dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14633)
- [`document\dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14646)
- [`document\dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14659)
- [`document\dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14672)
- [`document\dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14685)
- [`document\dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14698)
- [`document\dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14711)
- [`document\dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14724)
- [`document\dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14737)
- [`document\dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14750)
- [`document\dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14763)
- [`document\dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14776)
- [`document\dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14789)
- [`document\dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14802)
- [`document\dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14815)

### Столбцы и группы столбцов

| Аргументы | Назначение и использование |
| --- | --- |
| `table_col` | Документ, узел или специализированный элемент DOM, чьё содержимое/свойство обрабатывается. Объект определяет доступный набор операций. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Выравнивание, размеры, объединение и оформление ячеек/столбцов. В get/set-парах эти параметры возвращают или задают одноимённое свойство DOM. |

- [`document\dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14828)
- [`document\dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14841)
- [`document\dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14854)
- [`document\dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14867)
- [`document\dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14880)
- [`document\dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14893)
- [`document\dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14906)
- [`document\dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14919)
- [`document\dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14932)
- [`document\dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14945)
- [`document\dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14958)
- [`document\dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3#L14971)

[Все группы операторов](../operators.ru.md) · [Дерево документа DOM](document-dom.ru.md)
