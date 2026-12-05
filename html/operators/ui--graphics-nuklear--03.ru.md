# Nuklear — nuklear/nuklear.h: nk_tooltipfv_offset … nk_window_show_if

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

<a id="library-graphics-nuklear"></a>
## Nuklear

Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. Доступны также текстовые операции.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_nuklear.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_nuklear.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\nk_tooltipfv_offset`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3848) | `NK_API void nk_tooltipfv_offset ( struct nk_context * , enum nk_tooltip_pos , struct nk_vec2 , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 4 )` |
| [`ui\nk_tree_element_image_push_hashed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3285) | `NK_API nk_bool nk_tree_element_image_push_hashed ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states initial_state , nk_bool * selected , const char * hash , int len , int seed )` |
| [`ui\nk_tree_element_pop`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3286) | `NK_API void nk_tree_element_pop ( struct nk_context * )` |
| [`ui\nk_tree_element_push_hashed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3284) | `NK_API nk_bool nk_tree_element_push_hashed ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states initial_state , nk_bool * selected , const char * hash , int len , int seed )` |
| [`ui\nk_tree_image_push_hashed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3217) | `NK_API nk_bool nk_tree_image_push_hashed ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states initial_state , const char * hash , int len , int seed )` |
| [`ui\nk_tree_pop`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3230) | `NK_API void nk_tree_pop ( struct nk_context * )` |
| [`ui\nk_tree_push_hashed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3149) | `NK_API nk_bool nk_tree_push_hashed ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states initial_state , const char * hash , int len , int seed )` |
| [`ui\nk_tree_state_image_push`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3267) | `NK_API nk_bool nk_tree_state_image_push ( struct nk_context * , enum nk_tree_type , struct nk_image , const char * title , enum nk_collapse_states * state )` |
| [`ui\nk_tree_state_pop`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3280) | `NK_API void nk_tree_state_pop ( struct nk_context * )` |
| [`ui\nk_tree_state_push`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3248) | `NK_API nk_bool nk_tree_state_push ( struct nk_context * , enum nk_tree_type , const char * title , enum nk_collapse_states * state )` |
| [`ui\nk_triangle_from_direction`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4048) | `NK_API void nk_triangle_from_direction ( struct nk_vec2 * result , struct nk_rect r , float pad_x , float pad_y , enum nk_heading )` |
| [`ui\nk_utf_at`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4089) | `NK_API const char * nk_utf_at ( const char * buffer , int length , int index , nk_rune * unicode , int * len )` |
| [`ui\nk_utf_decode`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4086) | `NK_API int nk_utf_decode ( const char * , nk_rune * , int )` |
| [`ui\nk_utf_encode`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4087) | `NK_API int nk_utf_encode ( nk_rune , char * , int )` |
| [`ui\nk_utf_len`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4088) | `NK_API int nk_utf_len ( const char * , int byte_len )` |
| [`ui\nk_value_bool`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3375) | `NK_API void nk_value_bool ( struct nk_context * , const char * prefix , int )` |
| [`ui\nk_value_color_byte`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3379) | `NK_API void nk_value_color_byte ( struct nk_context * , const char * prefix , struct nk_color )` |
| [`ui\nk_value_color_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3380) | `NK_API void nk_value_color_float ( struct nk_context * , const char * prefix , struct nk_color )` |
| [`ui\nk_value_color_hex`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3381) | `NK_API void nk_value_color_hex ( struct nk_context * , const char * prefix , struct nk_color )` |
| [`ui\nk_value_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3378) | `NK_API void nk_value_float ( struct nk_context * , const char * prefix , float )` |
| [`ui\nk_value_int`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3376) | `NK_API void nk_value_int ( struct nk_context * , const char * prefix , int )` |
| [`ui\nk_value_uint`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3377) | `NK_API void nk_value_uint ( struct nk_context * , const char * prefix , unsigned int )` |
| [`ui\nk_vec2`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4050) | `NK_API struct nk_vec2 nk_vec2 ( float x , float y )` |
| [`ui\nk_vec2i`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4051) | `NK_API struct nk_vec2 nk_vec2i ( int x , int y )` |
| [`ui\nk_vec2iv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4053) | `NK_API struct nk_vec2 nk_vec2iv ( const int * xy )` |
| [`ui\nk_vec2v`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4052) | `NK_API struct nk_vec2 nk_vec2v ( const float * xy )` |
| [`ui\nk_widget`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3325) | `NK_API enum nk_widget_layout_states nk_widget ( struct nk_rect * , const struct nk_context * )` |
| [`ui\nk_widget_bounds`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3327) | `NK_API struct nk_rect nk_widget_bounds ( const struct nk_context * )` |
| [`ui\nk_widget_disable_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3336) | `NK_API void nk_widget_disable_begin ( struct nk_context * ctx )` |
| [`ui\nk_widget_disable_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3337) | `NK_API void nk_widget_disable_end ( struct nk_context * ctx )` |
| [`ui\nk_widget_has_mouse_click_down`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3334) | `NK_API nk_bool nk_widget_has_mouse_click_down ( const struct nk_context * , enum nk_buttons , nk_bool down )` |
| [`ui\nk_widget_height`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3331) | `NK_API float nk_widget_height ( const struct nk_context * )` |
| [`ui\nk_widget_is_hovered`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3332) | `NK_API nk_bool nk_widget_is_hovered ( const struct nk_context * )` |
| [`ui\nk_widget_is_mouse_clicked`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3333) | `NK_API nk_bool nk_widget_is_mouse_clicked ( const struct nk_context * , enum nk_buttons )` |
| [`ui\nk_widget_position`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3328) | `NK_API struct nk_vec2 nk_widget_position ( const struct nk_context * )` |
| [`ui\nk_widget_size`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3329) | `NK_API struct nk_vec2 nk_widget_size ( const struct nk_context * )` |
| [`ui\nk_widget_width`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3330) | `NK_API float nk_widget_width ( const struct nk_context * )` |
| [`ui\nk_window_close`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2084) | `NK_API void nk_window_close ( struct nk_context * ctx , const char * name )` |
| [`ui\nk_window_collapse`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2100) | `NK_API void nk_window_collapse ( struct nk_context * ctx , const char * name , enum nk_collapse_states state )` |
| [`ui\nk_window_collapse_if`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2117) | `NK_API void nk_window_collapse_if ( struct nk_context * ctx , const char * name , enum nk_collapse_states state , int cond )` |
| [`ui\nk_window_find`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1616) | `NK_API struct nk_window * nk_window_find ( const struct nk_context * ctx , const char * name )` |
| [`ui\nk_window_get_bounds`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1635) | `NK_API struct nk_rect nk_window_get_bounds ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_canvas`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1833) | `NK_API struct nk_command_buffer * nk_window_get_canvas ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_content_region`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1752) | `NK_API struct nk_rect nk_window_get_content_region ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_content_region_max`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1794) | `NK_API struct nk_vec2 nk_window_get_content_region_max ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_content_region_min`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1773) | `NK_API struct nk_vec2 nk_window_get_content_region_min ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_content_region_size`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1814) | `NK_API struct nk_vec2 nk_window_get_content_region_size ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_height`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1710) | `NK_API float nk_window_get_height ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_panel`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1731) | `NK_API struct nk_panel * nk_window_get_panel ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_position`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1654) | `NK_API struct nk_vec2 nk_window_get_position ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_scroll`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1851) | `NK_API void nk_window_get_scroll ( const struct nk_context * ctx , nk_uint * offset_x , nk_uint * offset_y )` |
| [`ui\nk_window_get_size`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1673) | `NK_API struct nk_vec2 nk_window_get_size ( const struct nk_context * ctx )` |
| [`ui\nk_window_get_width`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1691) | `NK_API float nk_window_get_width ( const struct nk_context * ctx )` |
| [`ui\nk_window_has_focus`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1869) | `NK_API nk_bool nk_window_has_focus ( const struct nk_context * ctx )` |
| [`ui\nk_window_is_active`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1955) | `NK_API nk_bool nk_window_is_active ( const struct nk_context * ctx , const char * name )` |
| [`ui\nk_window_is_any_hovered`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1970) | `NK_API nk_bool nk_window_is_any_hovered ( const struct nk_context * ctx )` |
| [`ui\nk_window_is_closed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1922) | `NK_API nk_bool nk_window_is_closed ( const struct nk_context * ctx , const char * name )` |
| [`ui\nk_window_is_collapsed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1905) | `NK_API nk_bool nk_window_is_collapsed ( const struct nk_context * ctx , const char * name )` |
| [`ui\nk_window_is_hidden`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1939) | `NK_API nk_bool nk_window_is_hidden ( const struct nk_context * ctx , const char * name )` |
| [`ui\nk_window_is_hovered`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1887) | `NK_API nk_bool nk_window_is_hovered ( const struct nk_context * ctx )` |
| [`ui\nk_window_set_bounds`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2004) | `NK_API void nk_window_set_bounds ( struct nk_context * ctx , const char * name , struct nk_rect bounds )` |
| [`ui\nk_window_set_focus`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2051) | `NK_API void nk_window_set_focus ( struct nk_context * ctx , const char * name )` |
| [`ui\nk_window_set_position`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2020) | `NK_API void nk_window_set_position ( struct nk_context * ctx , const char * name , struct nk_vec2 pos )` |
| [`ui\nk_window_set_scroll`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2069) | `NK_API void nk_window_set_scroll ( struct nk_context * ctx , nk_uint offset_x , nk_uint offset_y )` |
| [`ui\nk_window_set_size`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2036) | `NK_API void nk_window_set_size ( struct nk_context * ctx , const char * name , struct nk_vec2 size )` |
| [`ui\nk_window_show`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2132) | `NK_API void nk_window_show ( struct nk_context * ctx , const char * name , enum nk_show_states state )` |
| [`ui\nk_window_show_if`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2149) | `NK_API void nk_window_show_if ( struct nk_context * ctx , const char * name , enum nk_show_states state , int cond )` |

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
