# libdom — dom/html/html_tablerow_element.h … dom/walk.h

[Все группы операторов](../operators.ru.md) · [DOM](document-dom.ru.md)

Группа: `document\dom`.

<a id="library-netsurf-extra-libdom"></a>
## libdom

Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов.

[Справка библиотеки](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) · [Каталог операций](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `dom/html/html_tablerow_element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_html_table_row_element_delete_cell`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L60) | `dom_exception dom_html_table_row_element_delete_cell ( dom_html_table_row_element * element , int32_t index )` |
| [`document\dom\dom_html_table_row_element_get_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L20) | `dom_exception dom_html_table_row_element_get_align ( dom_html_table_row_element * table , dom_string * * align )` |
| [`document\dom\dom_html_table_row_element_get_bg_color`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L26) | `dom_exception dom_html_table_row_element_get_bg_color ( dom_html_table_row_element * table , dom_string * * bg_color )` |
| [`document\dom\dom_html_table_row_element_get_cells`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L56) | `dom_exception dom_html_table_row_element_get_cells ( dom_html_table_row_element * element , dom_html_collection * * cells )` |
| [`document\dom\dom_html_table_row_element_get_ch`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L32) | `dom_exception dom_html_table_row_element_get_ch ( dom_html_table_row_element * table , dom_string * * ch )` |
| [`document\dom\dom_html_table_row_element_get_ch_off`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L38) | `dom_exception dom_html_table_row_element_get_ch_off ( dom_html_table_row_element * table , dom_string * * ch_off )` |
| [`document\dom\dom_html_table_row_element_get_row_index`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L50) | `dom_exception dom_html_table_row_element_get_row_index ( dom_html_table_row_element * table , int32_t * index )` |
| [`document\dom\dom_html_table_row_element_get_section_row_index`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L53) | `dom_exception dom_html_table_row_element_get_section_row_index ( dom_html_table_row_element * table_row , int32_t * section_row_index )` |
| [`document\dom\dom_html_table_row_element_get_v_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L44) | `dom_exception dom_html_table_row_element_get_v_align ( dom_html_table_row_element * table , dom_string * * v_align )` |
| [`document\dom\dom_html_table_row_element_insert_cell`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L64) | `dom_exception dom_html_table_row_element_insert_cell ( dom_html_table_row_element * element , int32_t index , dom_html_element * * cell )` |
| [`document\dom\dom_html_table_row_element_set_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L23) | `dom_exception dom_html_table_row_element_set_align ( dom_html_table_row_element * table , dom_string * align )` |
| [`document\dom\dom_html_table_row_element_set_bg_color`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L29) | `dom_exception dom_html_table_row_element_set_bg_color ( dom_html_table_row_element * table , dom_string * bg_color )` |
| [`document\dom\dom_html_table_row_element_set_ch`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L35) | `dom_exception dom_html_table_row_element_set_ch ( dom_html_table_row_element * table , dom_string * ch )` |
| [`document\dom\dom_html_table_row_element_set_ch_off`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L41) | `dom_exception dom_html_table_row_element_set_ch_off ( dom_html_table_row_element * table , dom_string * ch_off )` |
| [`document\dom\dom_html_table_row_element_set_v_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablerow_element.h#L47) | `dom_exception dom_html_table_row_element_set_v_align ( dom_html_table_row_element * table , dom_string * v_align )` |

#### `dom/html/html_tablesection_element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_html_table_section_element_delete_row`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L54) | `dom_exception dom_html_table_section_element_delete_row ( dom_html_table_section_element * element , int32_t index )` |
| [`document\dom\dom_html_table_section_element_get_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L23) | `dom_exception dom_html_table_section_element_get_align ( dom_html_table_section_element * table_section , dom_string * * align )` |
| [`document\dom\dom_html_table_section_element_get_ch`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L29) | `dom_exception dom_html_table_section_element_get_ch ( dom_html_table_section_element * table_section , dom_string * * ch )` |
| [`document\dom\dom_html_table_section_element_get_ch_off`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L35) | `dom_exception dom_html_table_section_element_get_ch_off ( dom_html_table_section_element * table_section , dom_string * * ch_off )` |
| [`document\dom\dom_html_table_section_element_get_rows`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L47) | `dom_exception dom_html_table_section_element_get_rows ( dom_html_table_section_element * table_section , dom_html_collection * * rows )` |
| [`document\dom\dom_html_table_section_element_get_v_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L41) | `dom_exception dom_html_table_section_element_get_v_align ( dom_html_table_section_element * table_section , dom_string * * v_align )` |
| [`document\dom\dom_html_table_section_element_insert_row`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L50) | `dom_exception dom_html_table_section_element_insert_row ( dom_html_table_section_element * element , int32_t index , dom_html_element * * new_row )` |
| [`document\dom\dom_html_table_section_element_set_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L26) | `dom_exception dom_html_table_section_element_set_align ( dom_html_table_section_element * table_section , dom_string * align )` |
| [`document\dom\dom_html_table_section_element_set_ch`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L32) | `dom_exception dom_html_table_section_element_set_ch ( dom_html_table_section_element * table_section , dom_string * ch )` |
| [`document\dom\dom_html_table_section_element_set_ch_off`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L38) | `dom_exception dom_html_table_section_element_set_ch_off ( dom_html_table_section_element * table_section , dom_string * ch_off )` |
| [`document\dom\dom_html_table_section_element_set_v_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_tablesection_element.h#L44) | `dom_exception dom_html_table_section_element_set_v_align ( dom_html_table_section_element * table_section , dom_string * v_align )` |

#### `dom/html/html_text_area_element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_html_text_area_element_blur`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L78) | `dom_exception dom_html_text_area_element_blur ( dom_html_text_area_element * ele )` |
| [`document\dom\dom_html_text_area_element_focus`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L79) | `dom_exception dom_html_text_area_element_focus ( dom_html_text_area_element * ele )` |
| [`document\dom\dom_html_text_area_element_get_access_key`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L27) | `dom_exception dom_html_text_area_element_get_access_key ( dom_html_text_area_element * text_area , dom_string * * access_key )` |
| [`document\dom\dom_html_text_area_element_get_cols`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L39) | `dom_exception dom_html_text_area_element_get_cols ( dom_html_text_area_element * text_area , int32_t * cols )` |
| [`document\dom\dom_html_text_area_element_get_default_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L18) | `dom_exception dom_html_text_area_element_get_default_value ( dom_html_text_area_element * text_area , dom_string * * default_value )` |
| [`document\dom\dom_html_text_area_element_get_disabled`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L33) | `dom_exception dom_html_text_area_element_get_disabled ( dom_html_text_area_element * text_area , bool * disabled )` |
| [`document\dom\dom_html_text_area_element_get_form`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L24) | `dom_exception dom_html_text_area_element_get_form ( dom_html_text_area_element * text_area , dom_html_form_element * * form )` |
| [`document\dom\dom_html_text_area_element_get_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L51) | `dom_exception dom_html_text_area_element_get_name ( dom_html_text_area_element * text_area , dom_string * * name )` |
| [`document\dom\dom_html_text_area_element_get_read_only`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L57) | `dom_exception dom_html_text_area_element_get_read_only ( dom_html_text_area_element * text_area , bool * read_only )` |
| [`document\dom\dom_html_text_area_element_get_rows`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L45) | `dom_exception dom_html_text_area_element_get_rows ( dom_html_text_area_element * text_area , int32_t * rows )` |
| [`document\dom\dom_html_text_area_element_get_tab_index`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L63) | `dom_exception dom_html_text_area_element_get_tab_index ( dom_html_text_area_element * text_area , int32_t * tab_index )` |
| [`document\dom\dom_html_text_area_element_get_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L69) | `dom_exception dom_html_text_area_element_get_type ( dom_html_text_area_element * text_area , dom_string * * type )` |
| [`document\dom\dom_html_text_area_element_get_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L72) | `dom_exception dom_html_text_area_element_get_value ( dom_html_text_area_element * text_area , dom_string * * value )` |
| [`document\dom\dom_html_text_area_element_select`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L80) | `dom_exception dom_html_text_area_element_select ( dom_html_text_area_element * ele )` |
| [`document\dom\dom_html_text_area_element_set_access_key`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L30) | `dom_exception dom_html_text_area_element_set_access_key ( dom_html_text_area_element * text_area , dom_string * access_key )` |
| [`document\dom\dom_html_text_area_element_set_cols`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L42) | `dom_exception dom_html_text_area_element_set_cols ( dom_html_text_area_element * text_area , uint32_t cols )` |
| [`document\dom\dom_html_text_area_element_set_default_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L21) | `dom_exception dom_html_text_area_element_set_default_value ( dom_html_text_area_element * text_area , dom_string * default_value )` |
| [`document\dom\dom_html_text_area_element_set_disabled`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L36) | `dom_exception dom_html_text_area_element_set_disabled ( dom_html_text_area_element * text_area , bool disabled )` |
| [`document\dom\dom_html_text_area_element_set_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L54) | `dom_exception dom_html_text_area_element_set_name ( dom_html_text_area_element * text_area , dom_string * name )` |
| [`document\dom\dom_html_text_area_element_set_read_only`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L60) | `dom_exception dom_html_text_area_element_set_read_only ( dom_html_text_area_element * text_area , bool read_only )` |
| [`document\dom\dom_html_text_area_element_set_rows`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L48) | `dom_exception dom_html_text_area_element_set_rows ( dom_html_text_area_element * text_area , uint32_t rows )` |
| [`document\dom\dom_html_text_area_element_set_tab_index`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L66) | `dom_exception dom_html_text_area_element_set_tab_index ( dom_html_text_area_element * text_area , uint32_t tab_index )` |
| [`document\dom\dom_html_text_area_element_set_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_text_area_element.h#L75) | `dom_exception dom_html_text_area_element_set_value ( dom_html_text_area_element * text_area , dom_string * value )` |

#### `dom/html/html_title_element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_html_title_element_get_text`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_title_element.h#L16) | `dom_exception dom_html_title_element_get_text ( dom_html_title_element * ele , dom_string * * text )` |
| [`document\dom\dom_html_title_element_set_text`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_title_element.h#L19) | `dom_exception dom_html_title_element_set_text ( dom_html_title_element * ele , dom_string * text )` |

#### `dom/html/html_ulist_element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_html_u_list_element_get_compact`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_ulist_element.h#L17) | `dom_exception dom_html_u_list_element_get_compact ( dom_html_u_list_element * ele , bool * compact )` |
| [`document\dom\dom_html_u_list_element_get_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_ulist_element.h#L23) | `dom_exception dom_html_u_list_element_get_type ( dom_html_u_list_element * ele , dom_string * * type )` |
| [`document\dom\dom_html_u_list_element_set_compact`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_ulist_element.h#L20) | `dom_exception dom_html_u_list_element_set_compact ( dom_html_u_list_element * ele , bool compact )` |
| [`document\dom\dom_html_u_list_element_set_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_ulist_element.h#L26) | `dom_exception dom_html_u_list_element_set_type ( dom_html_u_list_element * ele , dom_string * type )` |

#### `dom/walk.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\libdom_treewalk`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/walk.h#L59) | `dom_exception libdom_treewalk ( enum dom_walk_enable mask , dom_walk_cb cb , dom_node * root , void * pw )` |

[Все группы операторов](../operators.ru.md) · [DOM](document-dom.ru.md)
