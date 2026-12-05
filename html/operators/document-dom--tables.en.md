# Tables

Tables — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-tables"></a>
## Tables

A DOM table contains sections, rows and cells. Insertion changes its structure; cell and column properties describe spanning, alignment and presentation.

### Tables and sections

- `document\dom\dom_html_table_caption_element_get_align`
- `document\dom\dom_html_table_caption_element_set_align`
- `document\dom\dom_html_table_element_create_caption`
- `document\dom\dom_html_table_element_create_t_foot`
- `document\dom\dom_html_table_element_create_t_head`
- `document\dom\dom_html_table_element_delete_caption`
- `document\dom\dom_html_table_element_delete_row`
- `document\dom\dom_html_table_element_delete_t_foot`
- `document\dom\dom_html_table_element_delete_t_head`
- `document\dom\dom_html_table_element_get_align`
- `document\dom\dom_html_table_element_get_bg_color`
- `document\dom\dom_html_table_element_get_border`
- `document\dom\dom_html_table_element_get_caption`
- `document\dom\dom_html_table_element_get_cell_padding`
- `document\dom\dom_html_table_element_get_cell_spacing`
- `document\dom\dom_html_table_element_get_frame`
- `document\dom\dom_html_table_element_get_rows`
- `document\dom\dom_html_table_element_get_rules`
- `document\dom\dom_html_table_element_get_summary`
- `document\dom\dom_html_table_element_get_t_bodies`
- `document\dom\dom_html_table_element_get_t_foot`
- `document\dom\dom_html_table_element_get_t_head`
- `document\dom\dom_html_table_element_get_width`
- `document\dom\dom_html_table_element_insert_row`
- `document\dom\dom_html_table_element_set_align`
- `document\dom\dom_html_table_element_set_bg_color`
- `document\dom\dom_html_table_element_set_border`
- `document\dom\dom_html_table_element_set_caption`
- `document\dom\dom_html_table_element_set_cell_padding`
- `document\dom\dom_html_table_element_set_cell_spacing`
- `document\dom\dom_html_table_element_set_frame`
- `document\dom\dom_html_table_element_set_rules`
- `document\dom\dom_html_table_element_set_summary`
- `document\dom\dom_html_table_element_set_t_foot`
- `document\dom\dom_html_table_element_set_t_head`
- `document\dom\dom_html_table_element_set_width`
- `document\dom\dom_html_table_section_element_delete_row`
- `document\dom\dom_html_table_section_element_get_align`
- `document\dom\dom_html_table_section_element_get_ch`
- `document\dom\dom_html_table_section_element_get_ch_off`
- `document\dom\dom_html_table_section_element_get_rows`
- `document\dom\dom_html_table_section_element_get_v_align`
- `document\dom\dom_html_table_section_element_insert_row`
- `document\dom\dom_html_table_section_element_set_align`
- `document\dom\dom_html_table_section_element_set_ch`
- `document\dom\dom_html_table_section_element_set_ch_off`
- `document\dom\dom_html_table_section_element_set_v_align`

### Rows

- `document\dom\dom_html_table_row_element_delete_cell`
- `document\dom\dom_html_table_row_element_get_align`
- `document\dom\dom_html_table_row_element_get_bg_color`
- `document\dom\dom_html_table_row_element_get_cells`
- `document\dom\dom_html_table_row_element_get_ch`
- `document\dom\dom_html_table_row_element_get_ch_off`
- `document\dom\dom_html_table_row_element_get_row_index`
- `document\dom\dom_html_table_row_element_get_section_row_index`
- `document\dom\dom_html_table_row_element_get_v_align`
- `document\dom\dom_html_table_row_element_insert_cell`
- `document\dom\dom_html_table_row_element_set_align`
- `document\dom\dom_html_table_row_element_set_bg_color`
- `document\dom\dom_html_table_row_element_set_ch`
- `document\dom\dom_html_table_row_element_set_ch_off`
- `document\dom\dom_html_table_row_element_set_v_align`

### Cells

- `document\dom\dom_html_table_cell_element_get_abbr`
- `document\dom\dom_html_table_cell_element_get_align`
- `document\dom\dom_html_table_cell_element_get_axis`
- `document\dom\dom_html_table_cell_element_get_bg_color`
- `document\dom\dom_html_table_cell_element_get_cell_index`
- `document\dom\dom_html_table_cell_element_get_ch`
- `document\dom\dom_html_table_cell_element_get_ch_off`
- `document\dom\dom_html_table_cell_element_get_col_span`
- `document\dom\dom_html_table_cell_element_get_headers`
- `document\dom\dom_html_table_cell_element_get_height`
- `document\dom\dom_html_table_cell_element_get_no_wrap`
- `document\dom\dom_html_table_cell_element_get_row_span`
- `document\dom\dom_html_table_cell_element_get_scope`
- `document\dom\dom_html_table_cell_element_get_v_align`
- `document\dom\dom_html_table_cell_element_get_width`
- `document\dom\dom_html_table_cell_element_set_abbr`
- `document\dom\dom_html_table_cell_element_set_align`
- `document\dom\dom_html_table_cell_element_set_axis`
- `document\dom\dom_html_table_cell_element_set_bg_color`
- `document\dom\dom_html_table_cell_element_set_ch`
- `document\dom\dom_html_table_cell_element_set_ch_off`
- `document\dom\dom_html_table_cell_element_set_col_span`
- `document\dom\dom_html_table_cell_element_set_headers`
- `document\dom\dom_html_table_cell_element_set_height`
- `document\dom\dom_html_table_cell_element_set_no_wrap`
- `document\dom\dom_html_table_cell_element_set_row_span`
- `document\dom\dom_html_table_cell_element_set_scope`
- `document\dom\dom_html_table_cell_element_set_v_align`
- `document\dom\dom_html_table_cell_element_set_width`

### Columns and column groups

- `document\dom\dom_html_table_col_element_get_align`
- `document\dom\dom_html_table_col_element_get_ch`
- `document\dom\dom_html_table_col_element_get_ch_off`
- `document\dom\dom_html_table_col_element_get_span`
- `document\dom\dom_html_table_col_element_get_v_align`
- `document\dom\dom_html_table_col_element_get_width`
- `document\dom\dom_html_table_col_element_set_align`
- `document\dom\dom_html_table_col_element_set_ch`
- `document\dom\dom_html_table_col_element_set_ch_off`
- `document\dom\dom_html_table_col_element_set_span`
- `document\dom\dom_html_table_col_element_set_v_align`
- `document\dom\dom_html_table_col_element_set_width`

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
