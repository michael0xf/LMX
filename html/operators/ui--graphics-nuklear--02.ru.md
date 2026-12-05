# Nuklear — nuklear/nuklear.h: nk_input_mouse_clicked … nk_tooltipfv

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

<a id="library-graphics-nuklear"></a>
## Nuklear

Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. Доступны также текстовые операции.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_nuklear.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_nuklear.lmx)

### Пример

Измерение ASCII-строки LMX: 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_nuklear\capi_de420af4d5515780(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | NUL-terminated ASCII string "LMX". |

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\nk_input_mouse_clicked`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4974) | `NK_API nk_bool nk_input_mouse_clicked ( const struct nk_input * , enum nk_buttons , struct nk_rect )` |
| [`ui\nk_input_scroll`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L906) | Copies the last mouse scroll value to nuklear. `NK_API void nk_input_scroll ( struct nk_context * , struct nk_vec2 val )` |
| [`ui\nk_input_unicode`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L955) | Converts a unicode rune into UTF-8 and copies the result into an internal text buffer. `NK_API void nk_input_unicode ( struct nk_context * , nk_rune )` |
| [`ui\nk_item_is_any_active`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1988) | `NK_API nk_bool nk_item_is_any_active ( const struct nk_context * ctx )` |
| [`ui\nk_knob_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3488) | `NK_API nk_bool nk_knob_float ( struct nk_context * , float min , float * val , float max , float step , enum nk_heading zero_direction , float dead_zone_degrees )` |
| [`ui\nk_knob_int`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3489) | `NK_API nk_bool nk_knob_int ( struct nk_context * , int min , int * val , int max , int step , enum nk_heading zero_direction , float dead_zone_degrees )` |
| [`ui\nk_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3360) | `NK_API void nk_label ( struct nk_context * , const char * , nk_flags align )` |
| [`ui\nk_label_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3361) | `NK_API void nk_label_colored ( struct nk_context * , const char * , nk_flags align , struct nk_color )` |
| [`ui\nk_label_colored_wrap`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3363) | `NK_API void nk_label_colored_wrap ( struct nk_context * , const char * , struct nk_color )` |
| [`ui\nk_label_wrap`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3362) | `NK_API void nk_label_wrap ( struct nk_context * , const char * )` |
| [`ui\nk_labelf`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3367) | `NK_API void nk_labelf ( struct nk_context * , nk_flags , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 3 )` |
| [`ui\nk_labelf_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3368) | `NK_API void nk_labelf_colored ( struct nk_context * , nk_flags , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 4 )` |
| [`ui\nk_labelf_colored_wrap`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3370) | `NK_API void nk_labelf_colored_wrap ( struct nk_context * , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 3 )` |
| [`ui\nk_labelf_wrap`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3369) | `NK_API void nk_labelf_wrap ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 2 )` |
| [`ui\nk_labelfv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3371) | `NK_API void nk_labelfv ( struct nk_context * , nk_flags , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 3 )` |
| [`ui\nk_labelfv_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3372) | `NK_API void nk_labelfv_colored ( struct nk_context * , nk_flags , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 4 )` |
| [`ui\nk_labelfv_colored_wrap`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3374) | `NK_API void nk_labelfv_colored_wrap ( struct nk_context * , struct nk_color , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 3 )` |
| [`ui\nk_labelfv_wrap`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3373) | `NK_API void nk_labelfv_wrap ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 2 )` |
| [`ui\nk_layout_ratio_from_pixel`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2503) | Utility functions to calculate window ratio from pixel size `NK_API float nk_layout_ratio_from_pixel ( const struct nk_context * ctx , float pixel_width )` |
| [`ui\nk_layout_reset_min_row_height`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2474) | Reset the currently used minimum row height back to \`font\_height + text\_padding + padding\` \`\`\`c void nk\_layout\_reset\_min\_row\_height(struct nk\_context\*); \`\`\` `NK_API void nk_layout_reset_min_row_height ( struct nk_context * )` |
| [`ui\nk_layout_row`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2591) | Specifies row columns in array as either window ratio or size `NK_API void nk_layout_row ( struct nk_context * , enum nk_layout_format , float height , int cols , const float * ratio )` |
| [`ui\nk_layout_row_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2551) | Starts a new dynamic or fixed row with given height and columns. `NK_API void nk_layout_row_begin ( struct nk_context * ctx , enum nk_layout_format fmt , float row_height , int cols )` |
| [`ui\nk_layout_row_dynamic`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2519) | Sets current row layout to share horizontal space between @cols number of widgets evenly. `NK_API void nk_layout_row_dynamic ( struct nk_context * ctx , float height , int cols )` |
| [`ui\nk_layout_row_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2576) | Finished previously started row `NK_API void nk_layout_row_end ( struct nk_context * )` |
| [`ui\nk_layout_row_push`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2564) | `NK_API void nk_layout_row_push ( struct nk_context * , float value )` |
| [`ui\nk_layout_row_static`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2536) | Sets current row layout to fill @cols number of widgets in row with same @item\_width horizontal size. `NK_API void nk_layout_row_static ( struct nk_context * ctx , float height , int item_width , int cols )` |
| [`ui\nk_layout_row_template_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2605) | `NK_API void nk_layout_row_template_begin ( struct nk_context * , float row_height )` |
| [`ui\nk_layout_row_template_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2660) | `NK_API void nk_layout_row_template_end ( struct nk_context * )` |
| [`ui\nk_layout_row_template_push_dynamic`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2619) | `NK_API void nk_layout_row_template_push_dynamic ( struct nk_context * )` |
| [`ui\nk_layout_row_template_push_static`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2647) | `NK_API void nk_layout_row_template_push_static ( struct nk_context * , float width )` |
| [`ui\nk_layout_row_template_push_variable`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2633) | `NK_API void nk_layout_row_template_push_variable ( struct nk_context * , float min_width )` |
| [`ui\nk_layout_set_min_row_height`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2464) | Sets the currently used minimum row height. `NK_API void nk_layout_set_min_row_height ( struct nk_context * , float height )` |
| [`ui\nk_layout_space_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2676) | `NK_API void nk_layout_space_begin ( struct nk_context * , enum nk_layout_format , float height , int widget_count )` |
| [`ui\nk_layout_space_bounds`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2718) | `NK_API struct nk_rect nk_layout_space_bounds ( const struct nk_context * ctx )` |
| [`ui\nk_layout_space_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2703) | `NK_API void nk_layout_space_end ( struct nk_context * )` |
| [`ui\nk_layout_space_push`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2690) | `NK_API void nk_layout_space_push ( struct nk_context * , struct nk_rect bounds )` |
| [`ui\nk_layout_space_rect_to_local`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2782) | `NK_API struct nk_rect nk_layout_space_rect_to_local ( const struct nk_context * ctx , struct nk_rect bounds )` |
| [`ui\nk_layout_space_rect_to_screen`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2766) | `NK_API struct nk_rect nk_layout_space_rect_to_screen ( const struct nk_context * ctx , struct nk_rect bounds )` |
| [`ui\nk_layout_space_to_local`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2750) | `NK_API struct nk_vec2 nk_layout_space_to_local ( const struct nk_context * ctx , struct nk_vec2 vec )` |
| [`ui\nk_layout_space_to_screen`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2734) | `NK_API struct nk_vec2 nk_layout_space_to_screen ( const struct nk_context * ctx , struct nk_vec2 vec )` |
| [`ui\nk_layout_widget_bounds`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2488) | Returns the width of the next row allocate by one of the layouting functions `NK_API struct nk_rect nk_layout_widget_bounds ( const struct nk_context * ctx )` |
| [`ui\nk_link_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3389) | `NK_API nk_bool nk_link_label ( struct nk_context * , const char * title , nk_flags align )` |
| [`ui\nk_link_label_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3399) | `NK_API nk_bool nk_link_label_colored ( struct nk_context * , const char * title , nk_flags align , struct nk_color )` |
| [`ui\nk_link_label_hover_underline`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3395) | `NK_API nk_bool nk_link_label_hover_underline ( struct nk_context * , const char * title , nk_flags align )` |
| [`ui\nk_link_label_no_underline`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3397) | `NK_API nk_bool nk_link_label_no_underline ( struct nk_context * , const char * title , nk_flags align )` |
| [`ui\nk_link_label_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3391) | `NK_API nk_bool nk_link_label_styled ( struct nk_context * , const struct nk_style_link * , const char * title , nk_flags align )` |
| [`ui\nk_link_label_underline`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3393) | `NK_API nk_bool nk_link_label_underline ( struct nk_context * , const char * title , nk_flags align , enum nk_link_underline )` |
| [`ui\nk_link_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3388) | `NK_API nk_bool nk_link_text ( struct nk_context * , const char * title , int len , nk_flags align )` |
| [`ui\nk_link_text_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3398) | `NK_API nk_bool nk_link_text_colored ( struct nk_context * , const char * title , int len , nk_flags align , struct nk_color )` |
| [`ui\nk_link_text_hover_underline`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3394) | `NK_API nk_bool nk_link_text_hover_underline ( struct nk_context * , const char * title , int len , nk_flags align )` |
| [`ui\nk_link_text_no_underline`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3396) | `NK_API nk_bool nk_link_text_no_underline ( struct nk_context * , const char * title , int len , nk_flags align )` |
| [`ui\nk_link_text_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3390) | `NK_API nk_bool nk_link_text_styled ( struct nk_context * , const struct nk_style_link * , const char * title , int len , nk_flags align )` |
| [`ui\nk_link_text_underline`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3392) | `NK_API nk_bool nk_link_text_underline ( struct nk_context * , const char * title , int len , nk_flags align , enum nk_link_underline )` |
| [`ui\nk_list_view_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3302) | `NK_API nk_bool nk_list_view_begin ( struct nk_context * , struct nk_list_view * out , const char * id , nk_flags , int row_height , int row_count )` |
| [`ui\nk_list_view_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3303) | `NK_API void nk_list_view_end ( struct nk_list_view * )` |
| [`ui\nk_menu_begin_image`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3862) | `NK_API nk_bool nk_menu_begin_image ( struct nk_context * , const char * , struct nk_image , struct nk_vec2 size )` |
| [`ui\nk_menu_begin_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3864) | `NK_API nk_bool nk_menu_begin_image_label ( struct nk_context * , const char * , nk_flags align , struct nk_image , struct nk_vec2 size )` |
| [`ui\nk_menu_begin_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3863) | `NK_API nk_bool nk_menu_begin_image_text ( struct nk_context * , const char * , int , nk_flags align , struct nk_image , struct nk_vec2 size )` |
| [`ui\nk_menu_begin_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3861) | `NK_API nk_bool nk_menu_begin_label ( struct nk_context * , const char * , nk_flags align , struct nk_vec2 size )` |
| [`ui\nk_menu_begin_symbol`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3865) | `NK_API nk_bool nk_menu_begin_symbol ( struct nk_context * , const char * , enum nk_symbol_type , struct nk_vec2 size )` |
| [`ui\nk_menu_begin_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3867) | `NK_API nk_bool nk_menu_begin_symbol_label ( struct nk_context * , const char * , nk_flags align , enum nk_symbol_type , struct nk_vec2 size )` |
| [`ui\nk_menu_begin_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3866) | `NK_API nk_bool nk_menu_begin_symbol_text ( struct nk_context * , const char * , int , nk_flags align , enum nk_symbol_type , struct nk_vec2 size )` |
| [`ui\nk_menu_begin_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3860) | `NK_API nk_bool nk_menu_begin_text ( struct nk_context * , const char * title , int title_len , nk_flags align , struct nk_vec2 size )` |
| [`ui\nk_menu_close`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3874) | `NK_API void nk_menu_close ( struct nk_context * )` |
| [`ui\nk_menu_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3875) | `NK_API void nk_menu_end ( struct nk_context * )` |
| [`ui\nk_menu_item_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3870) | `NK_API nk_bool nk_menu_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )` |
| [`ui\nk_menu_item_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3871) | `NK_API nk_bool nk_menu_item_image_text ( struct nk_context * , struct nk_image , const char * , int len , nk_flags alignment )` |
| [`ui\nk_menu_item_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3869) | `NK_API nk_bool nk_menu_item_label ( struct nk_context * , const char * , nk_flags alignment )` |
| [`ui\nk_menu_item_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3873) | `NK_API nk_bool nk_menu_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )` |
| [`ui\nk_menu_item_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3872) | `NK_API nk_bool nk_menu_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )` |
| [`ui\nk_menu_item_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3868) | `NK_API nk_bool nk_menu_item_text ( struct nk_context * , const char * , int , nk_flags align )` |
| [`ui\nk_menubar_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3858) | `NK_API void nk_menubar_begin ( struct nk_context * )` |
| [`ui\nk_menubar_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3859) | `NK_API void nk_menubar_end ( struct nk_context * )` |
| [`ui\nk_murmur_hash`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4047) | `NK_API nk_hash nk_murmur_hash ( const void * key , int len , nk_hash seed )` |
| [`ui\nk_nine_slice_handle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4035) | `NK_API struct nk_nine_slice nk_nine_slice_handle ( nk_handle , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )` |
| [`ui\nk_nine_slice_id`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4037) | `NK_API struct nk_nine_slice nk_nine_slice_id ( int , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )` |
| [`ui\nk_nine_slice_is_sub9slice`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4038) | `NK_API int nk_nine_slice_is_sub9slice ( const struct nk_nine_slice * img )` |
| [`ui\nk_nine_slice_ptr`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4036) | `NK_API struct nk_nine_slice nk_nine_slice_ptr ( void * , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )` |
| [`ui\nk_option_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3450) | `NK_API nk_bool nk_option_label ( struct nk_context * , const char * , nk_bool active )` |
| [`ui\nk_option_label_align`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3451) | `NK_API nk_bool nk_option_label_align ( struct nk_context * ctx , const char * label , nk_bool active , nk_flags widget_alignment , nk_flags text_alignment )` |
| [`ui\nk_option_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3452) | `NK_API nk_bool nk_option_text ( struct nk_context * , const char * , int , nk_bool active )` |
| [`ui\nk_option_text_align`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3453) | `NK_API nk_bool nk_option_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool is_active , nk_flags widget_alignment , nk_flags text_alignment )` |
| [`ui\nk_plot`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3773) | `NK_API void nk_plot ( struct nk_context * , enum nk_chart_type , const float * values , int count , int offset )` |
| [`ui\nk_plot_function`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3774) | `NK_API void nk_plot_function ( struct nk_context * , enum nk_chart_type , void * userdata , float ( * value_getter ) ( void * user , int index ) , int count , int offset )` |
| [`ui\nk_popup_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3780) | `NK_API nk_bool nk_popup_begin ( struct nk_context * , enum nk_popup_type , const char * , nk_flags , struct nk_rect bounds )` |
| [`ui\nk_popup_close`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3781) | `NK_API void nk_popup_close ( struct nk_context * )` |
| [`ui\nk_popup_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3782) | `NK_API void nk_popup_end ( struct nk_context * )` |
| [`ui\nk_popup_get_scroll`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3783) | `NK_API void nk_popup_get_scroll ( const struct nk_context * , nk_uint * offset_x , nk_uint * offset_y )` |
| [`ui\nk_popup_set_scroll`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3784) | `NK_API void nk_popup_set_scroll ( struct nk_context * , nk_uint offset_x , nk_uint offset_y )` |
| [`ui\nk_prog`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3497) | `NK_API nk_size nk_prog ( struct nk_context * , nk_size cur , nk_size max , nk_bool modifyable )` |
| [`ui\nk_progress`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3496) | `NK_API nk_bool nk_progress ( struct nk_context * , nk_size * cur , nk_size max , nk_bool modifyable )` |
| [`ui\nk_property_double`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3652) | `NK_API nk_bool nk_property_double ( struct nk_context * , const char * name , double min , double * val , double max , double step , float inc_per_pixel )` |
| [`ui\nk_property_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3628) | `NK_API nk_bool nk_property_float ( struct nk_context * , const char * name , float min , float * val , float max , float step , float inc_per_pixel )` |
| [`ui\nk_property_int`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3604) | `NK_API nk_bool nk_property_int ( struct nk_context * , const char * name , int min , int * val , int max , int step , float inc_per_pixel )` |
| [`ui\nk_propertyd`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3718) | `NK_API double nk_propertyd ( struct nk_context * , const char * name , double min , double val , double max , double step , float inc_per_pixel )` |
| [`ui\nk_propertyf`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3696) | `NK_API float nk_propertyf ( struct nk_context * , const char * name , float min , float val , float max , float step , float inc_per_pixel )` |
| [`ui\nk_propertyi`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3674) | `NK_API int nk_propertyi ( struct nk_context * , const char * name , int min , int val , int max , int step , float inc_per_pixel )` |
| [`ui\nk_push_custom`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4919) | `NK_API void nk_push_custom ( struct nk_command_buffer * , struct nk_rect , nk_command_custom_callback , nk_handle usr )` |
| [`ui\nk_push_scissor`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4918) | `NK_API void nk_push_scissor ( struct nk_command_buffer * , struct nk_rect )` |
| [`ui\nk_radio_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3446) | `NK_API nk_bool nk_radio_label ( struct nk_context * , const char * , nk_bool * active )` |
| [`ui\nk_radio_label_align`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3447) | `NK_API nk_bool nk_radio_label_align ( struct nk_context * ctx , const char * label , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )` |
| [`ui\nk_radio_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3448) | `NK_API nk_bool nk_radio_text ( struct nk_context * , const char * , int , nk_bool * active )` |
| [`ui\nk_radio_text_align`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3449) | `NK_API nk_bool nk_radio_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )` |
| [`ui\nk_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4056) | `NK_API struct nk_rect nk_rect ( float x , float y , float w , float h )` |
| [`ui\nk_rect_pos`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4061) | `NK_API struct nk_vec2 nk_rect_pos ( struct nk_rect )` |
| [`ui\nk_rect_size`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4062) | `NK_API struct nk_vec2 nk_rect_size ( struct nk_rect )` |
| [`ui\nk_recta`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4058) | `NK_API struct nk_rect nk_recta ( struct nk_vec2 pos , struct nk_vec2 size )` |
| [`ui\nk_recti`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4057) | `NK_API struct nk_rect nk_recti ( int x , int y , int w , int h )` |
| [`ui\nk_rectiv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4060) | `NK_API struct nk_rect nk_rectiv ( const int * xywh )` |
| [`ui\nk_rectv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4059) | `NK_API struct nk_rect nk_rectv ( const float * xywh )` |
| [`ui\nk_rgb`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3957) | `NK_API struct nk_color nk_rgb ( int r , int g , int b )` |
| [`ui\nk_rgb_bv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3959) | `NK_API struct nk_color nk_rgb_bv ( const nk_byte * rgb )` |
| [`ui\nk_rgb_cf`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3962) | `NK_API struct nk_color nk_rgb_cf ( struct nk_colorf c )` |
| [`ui\nk_rgb_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3960) | `NK_API struct nk_color nk_rgb_f ( float r , float g , float b )` |
| [`ui\nk_rgb_factor`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3964) | `NK_API struct nk_color nk_rgb_factor ( struct nk_color col , float factor )` |
| [`ui\nk_rgb_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3961) | `NK_API struct nk_color nk_rgb_fv ( const float * rgb )` |
| [`ui\nk_rgb_hex`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3963) | `NK_API struct nk_color nk_rgb_hex ( const char * rgb )` |
| [`ui\nk_rgb_iv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3958) | `NK_API struct nk_color nk_rgb_iv ( const int * rgb )` |
| [`ui\nk_rgba`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3966) | `NK_API struct nk_color nk_rgba ( int r , int g , int b , int a )` |
| [`ui\nk_rgba_bv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3969) | `NK_API struct nk_color nk_rgba_bv ( const nk_byte * rgba )` |
| [`ui\nk_rgba_cf`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3972) | `NK_API struct nk_color nk_rgba_cf ( struct nk_colorf c )` |
| [`ui\nk_rgba_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3970) | `NK_API struct nk_color nk_rgba_f ( float r , float g , float b , float a )` |
| [`ui\nk_rgba_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3971) | `NK_API struct nk_color nk_rgba_fv ( const float * rgba )` |
| [`ui\nk_rgba_hex`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3973) | `NK_API struct nk_color nk_rgba_hex ( const char * rgb )` |
| [`ui\nk_rgba_iv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3968) | `NK_API struct nk_color nk_rgba_iv ( const int * rgba )` |
| [`ui\nk_rgba_u32`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3967) | `NK_API struct nk_color nk_rgba_u32 ( nk_uint )` |
| [`ui\nk_rule_horizontal`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2164) | `NK_API void nk_rule_horizontal ( struct nk_context * ctx , struct nk_color color , nk_bool rounding )` |
| [`ui\nk_select_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3468) | `NK_API nk_bool nk_select_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags align , nk_bool value )` |
| [`ui\nk_select_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3469) | `NK_API nk_bool nk_select_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags align , nk_bool value )` |
| [`ui\nk_select_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3466) | `NK_API nk_bool nk_select_label ( struct nk_context * , const char * , nk_flags align , nk_bool value )` |
| [`ui\nk_select_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3470) | `NK_API nk_bool nk_select_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags align , nk_bool value )` |
| [`ui\nk_select_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3471) | `NK_API nk_bool nk_select_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags align , nk_bool value )` |
| [`ui\nk_select_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3467) | `NK_API nk_bool nk_select_text ( struct nk_context * , const char * , int , nk_flags align , nk_bool value )` |
| [`ui\nk_selectable_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3461) | `NK_API nk_bool nk_selectable_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags align , nk_bool * value )` |
| [`ui\nk_selectable_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3462) | `NK_API nk_bool nk_selectable_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags align , nk_bool * value )` |
| [`ui\nk_selectable_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3459) | `NK_API nk_bool nk_selectable_label ( struct nk_context * , const char * , nk_flags align , nk_bool * value )` |
| [`ui\nk_selectable_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3463) | `NK_API nk_bool nk_selectable_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags align , nk_bool * value )` |
| [`ui\nk_selectable_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3464) | `NK_API nk_bool nk_selectable_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags align , nk_bool * value )` |
| [`ui\nk_selectable_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3460) | `NK_API nk_bool nk_selectable_text ( struct nk_context * , const char * , int , nk_flags align , nk_bool * value )` |
| [`ui\nk_set_user_data`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L706) | Sets the currently passed userdata passed down into each draw command. `NK_API void nk_set_user_data ( struct nk_context * , nk_handle handle )` |
| [`ui\nk_slide_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3478) | `NK_API float nk_slide_float ( struct nk_context * , float min , float val , float max , float step )` |
| [`ui\nk_slide_int`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3479) | `NK_API int nk_slide_int ( struct nk_context * , int min , int val , int max , int step )` |
| [`ui\nk_slider_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3480) | `NK_API nk_bool nk_slider_float ( struct nk_context * , float min , float * val , float max , float step )` |
| [`ui\nk_slider_int`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3481) | `NK_API nk_bool nk_slider_int ( struct nk_context * , int min , int * val , int max , int step )` |
| [`ui\nk_spacer`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2796) | `NK_API void nk_spacer ( struct nk_context * ctx )` |
| [`ui\nk_spacing`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3335) | `NK_API void nk_spacing ( struct nk_context * , int cols )` |
| [`ui\nk_str_append_str_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4496) | `NK_API int nk_str_append_str_char ( struct nk_str * , const char * )` |
| [`ui\nk_str_append_str_runes`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4500) | `NK_API int nk_str_append_str_runes ( struct nk_str * , const nk_rune * )` |
| [`ui\nk_str_append_str_utf8`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4498) | `NK_API int nk_str_append_str_utf8 ( struct nk_str * , const char * )` |
| [`ui\nk_str_append_text_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4495) | `NK_API int nk_str_append_text_char ( struct nk_str * , const char * , int )` |
| [`ui\nk_str_append_text_runes`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4499) | `NK_API int nk_str_append_text_runes ( struct nk_str * , const nk_rune * , int )` |
| [`ui\nk_str_append_text_utf8`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4497) | `NK_API int nk_str_append_text_utf8 ( struct nk_str * , const char * , int )` |
| [`ui\nk_str_at_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4517) | `NK_API char * nk_str_at_char ( struct nk_str * , int pos )` |
| [`ui\nk_str_at_char_const`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4520) | `NK_API const char * nk_str_at_char_const ( const struct nk_str * , int pos )` |
| [`ui\nk_str_at_const`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4521) | `NK_API const char * nk_str_at_const ( const struct nk_str * , int pos , nk_rune * unicode , int * len )` |
| [`ui\nk_str_at_rune`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4518) | `NK_API char * nk_str_at_rune ( struct nk_str * , int pos , nk_rune * unicode , int * len )` |
| [`ui\nk_str_clear`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4492) | `NK_API void nk_str_clear ( struct nk_str * )` |
| [`ui\nk_str_delete_chars`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4514) | `NK_API void nk_str_delete_chars ( struct nk_str * , int pos , int len )` |
| [`ui\nk_str_delete_runes`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4515) | `NK_API void nk_str_delete_runes ( struct nk_str * , int pos , int len )` |
| [`ui\nk_str_free`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4493) | `NK_API void nk_str_free ( struct nk_str * )` |
| [`ui\nk_str_get`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4523) | `NK_API char * nk_str_get ( struct nk_str * )` |
| [`ui\nk_str_get_const`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4524) | `NK_API const char * nk_str_get_const ( const struct nk_str * )` |
| [`ui\nk_str_init`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4490) | `NK_API void nk_str_init ( struct nk_str * , const struct nk_allocator * , nk_size size )` |
| [`ui\nk_str_init_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4488) | `NK_API void nk_str_init_default ( struct nk_str * )` |
| [`ui\nk_str_init_fixed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4491) | `NK_API void nk_str_init_fixed ( struct nk_str * , void * memory , nk_size size )` |
| [`ui\nk_str_insert_at_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4502) | `NK_API int nk_str_insert_at_char ( struct nk_str * , int pos , const char * , int )` |
| [`ui\nk_str_insert_at_rune`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4503) | `NK_API int nk_str_insert_at_rune ( struct nk_str * , int pos , const char * , int )` |
| [`ui\nk_str_insert_str_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4506) | `NK_API int nk_str_insert_str_char ( struct nk_str * , int pos , const char * )` |
| [`ui\nk_str_insert_str_runes`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4510) | `NK_API int nk_str_insert_str_runes ( struct nk_str * , int pos , const nk_rune * )` |
| [`ui\nk_str_insert_str_utf8`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4508) | `NK_API int nk_str_insert_str_utf8 ( struct nk_str * , int pos , const char * )` |
| [`ui\nk_str_insert_text_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4505) | `NK_API int nk_str_insert_text_char ( struct nk_str * , int pos , const char * , int )` |
| [`ui\nk_str_insert_text_runes`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4509) | `NK_API int nk_str_insert_text_runes ( struct nk_str * , int pos , const nk_rune * , int )` |
| [`ui\nk_str_insert_text_utf8`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4507) | `NK_API int nk_str_insert_text_utf8 ( struct nk_str * , int pos , const char * , int )` |
| [`ui\nk_str_len`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4525) | `NK_API int nk_str_len ( const struct nk_str * )` |
| [`ui\nk_str_len_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4526) | `NK_API int nk_str_len_char ( const struct nk_str * )` |
| [`ui\nk_str_remove_chars`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4512) | `NK_API void nk_str_remove_chars ( struct nk_str * , int len )` |
| [`ui\nk_str_remove_runes`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4513) | `NK_API void nk_str_remove_runes ( struct nk_str * str , int len )` |
| [`ui\nk_str_rune_at`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4519) | `NK_API nk_rune nk_str_rune_at ( const struct nk_str * , int pos )` |
| [`ui\nk_strfilter`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4078) | `NK_API int nk_strfilter ( const char * text , const char * regexp )` |
| [`ui\nk_stricmp`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4069) | `NK_API int nk_stricmp ( const char * s1 , const char * s2 )` |
| [`ui\nk_stricmpn`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4070) | `NK_API int nk_stricmpn ( const char * s1 , const char * s2 , int n )` |
| [`ui\nk_strlen`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4068) | `NK_API int nk_strlen ( const char * str )` |
| [`ui\nk_strmatch_fuzzy_string`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4079) | `NK_API int nk_strmatch_fuzzy_string ( char const * str , char const * pattern , int * out_score )` |
| [`ui\nk_strmatch_fuzzy_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4080) | `NK_API int nk_strmatch_fuzzy_text ( const char * txt , int txt_len , const char * pattern , int * out_score )` |
| [`ui\nk_stroke_arc`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4901) | `NK_API void nk_stroke_arc ( struct nk_command_buffer * , float cx , float cy , float radius , float a_min , float a_max , float line_thickness , struct nk_color )` |
| [`ui\nk_stroke_circle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4900) | `NK_API void nk_stroke_circle ( struct nk_command_buffer * , struct nk_rect , float line_thickness , struct nk_color )` |
| [`ui\nk_stroke_curve`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4898) | `NK_API void nk_stroke_curve ( struct nk_command_buffer * , float , float , float , float , float , float , float , float , float line_thickness , struct nk_color )` |
| [`ui\nk_stroke_line`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4897) | `NK_API void nk_stroke_line ( struct nk_command_buffer * b , float x0 , float y0 , float x1 , float y1 , float line_thickness , struct nk_color )` |
| [`ui\nk_stroke_polygon`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4904) | `NK_API void nk_stroke_polygon ( struct nk_command_buffer * , const float * points , int point_count , float line_thickness , struct nk_color )` |
| [`ui\nk_stroke_polyline`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4903) | `NK_API void nk_stroke_polyline ( struct nk_command_buffer * , const float * points , int point_count , float line_thickness , struct nk_color col )` |
| [`ui\nk_stroke_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4899) | `NK_API void nk_stroke_rect ( struct nk_command_buffer * , struct nk_rect , float rounding , float line_thickness , struct nk_color )` |
| [`ui\nk_stroke_triangle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4902) | `NK_API void nk_stroke_triangle ( struct nk_command_buffer * , float , float , float , float , float , float , float line_thichness , struct nk_color )` |
| [`ui\nk_strtod`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4076) | `NK_API double nk_strtod ( const char * str , char * * endptr )` |
| [`ui\nk_strtof`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4072) | `NK_API float nk_strtof ( const char * str , char * * endptr )` |
| [`ui\nk_strtoi`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4071) | `NK_API int nk_strtoi ( const char * str , char * * endptr )` |
| [`ui\nk_style_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3929) | `NK_API void nk_style_default ( struct nk_context * )` |
| [`ui\nk_style_from_table`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3930) | `NK_API void nk_style_from_table ( struct nk_context * , const struct nk_color * )` |
| [`ui\nk_style_get_color_by_name`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3933) | `NK_API const char * nk_style_get_color_by_name ( enum nk_style_colors )` |
| [`ui\nk_style_hide_cursor`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3937) | `NK_API void nk_style_hide_cursor ( struct nk_context * )` |
| [`ui\nk_style_item_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5651) | `NK_API struct nk_style_item nk_style_item_color ( struct nk_color )` |
| [`ui\nk_style_item_hide`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5654) | `NK_API struct nk_style_item nk_style_item_hide ( void )` |
| [`ui\nk_style_item_image`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5652) | `NK_API struct nk_style_item nk_style_item_image ( struct nk_image img )` |
| [`ui\nk_style_item_nine_slice`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5653) | `NK_API struct nk_style_item nk_style_item_nine_slice ( struct nk_nine_slice slice )` |
| [`ui\nk_style_load_all_cursors`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3932) | `NK_API void nk_style_load_all_cursors ( struct nk_context * , const struct nk_cursor * )` |
| [`ui\nk_style_load_cursor`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3931) | `NK_API void nk_style_load_cursor ( struct nk_context * , enum nk_style_cursor , const struct nk_cursor * )` |
| [`ui\nk_style_pop_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3951) | `NK_API nk_bool nk_style_pop_color ( struct nk_context * )` |
| [`ui\nk_style_pop_flags`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3950) | `NK_API nk_bool nk_style_pop_flags ( struct nk_context * )` |
| [`ui\nk_style_pop_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3947) | `NK_API nk_bool nk_style_pop_float ( struct nk_context * )` |
| [`ui\nk_style_pop_font`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3946) | `NK_API nk_bool nk_style_pop_font ( struct nk_context * )` |
| [`ui\nk_style_pop_style_item`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3949) | `NK_API nk_bool nk_style_pop_style_item ( struct nk_context * )` |
| [`ui\nk_style_pop_vec2`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3948) | `NK_API nk_bool nk_style_pop_vec2 ( struct nk_context * )` |
| [`ui\nk_style_push_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3944) | `NK_API nk_bool nk_style_push_color ( struct nk_context * , struct nk_color * , struct nk_color )` |
| [`ui\nk_style_push_flags`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3943) | `NK_API nk_bool nk_style_push_flags ( struct nk_context * , nk_flags * , nk_flags )` |
| [`ui\nk_style_push_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3940) | `NK_API nk_bool nk_style_push_float ( struct nk_context * , float * , float )` |
| [`ui\nk_style_push_font`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3939) | `NK_API nk_bool nk_style_push_font ( struct nk_context * , const struct nk_user_font * )` |
| [`ui\nk_style_push_style_item`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3942) | `NK_API nk_bool nk_style_push_style_item ( struct nk_context * , struct nk_style_item * , struct nk_style_item )` |
| [`ui\nk_style_push_vec2`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3941) | `NK_API nk_bool nk_style_push_vec2 ( struct nk_context * , struct nk_vec2 * , struct nk_vec2 )` |
| [`ui\nk_style_set_cursor`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3935) | `NK_API nk_bool nk_style_set_cursor ( struct nk_context * , enum nk_style_cursor )` |
| [`ui\nk_style_set_font`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3934) | `NK_API void nk_style_set_font ( struct nk_context * , const struct nk_user_font * )` |
| [`ui\nk_style_show_cursor`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3936) | `NK_API void nk_style_show_cursor ( struct nk_context * )` |
| [`ui\nk_sub9slice_handle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4041) | `NK_API struct nk_nine_slice nk_sub9slice_handle ( nk_handle , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )` |
| [`ui\nk_sub9slice_id`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4040) | `NK_API struct nk_nine_slice nk_sub9slice_id ( int , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )` |
| [`ui\nk_sub9slice_ptr`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4039) | `NK_API struct nk_nine_slice nk_sub9slice_ptr ( void * , nk_ushort w , nk_ushort h , struct nk_rect sub_region , nk_ushort l , nk_ushort t , nk_ushort r , nk_ushort b )` |
| [`ui\nk_subimage_handle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4029) | `NK_API struct nk_image nk_subimage_handle ( nk_handle , nk_ushort w , nk_ushort h , struct nk_rect sub_region )` |
| [`ui\nk_subimage_id`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4028) | `NK_API struct nk_image nk_subimage_id ( int , nk_ushort w , nk_ushort h , struct nk_rect sub_region )` |
| [`ui\nk_subimage_ptr`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4027) | `NK_API struct nk_image nk_subimage_ptr ( void * , nk_ushort w , nk_ushort h , struct nk_rect sub_region )` |
| [`ui\nk_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3356) | `NK_API void nk_text ( struct nk_context * , const char * , int , nk_flags )` |
| [`ui\nk_text_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3357) | `NK_API void nk_text_colored ( struct nk_context * , const char * , int , nk_flags , struct nk_color )` |
| [`ui\nk_text_wrap`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3358) | `NK_API void nk_text_wrap ( struct nk_context * , const char * , int )` |
| [`ui\nk_text_wrap_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3359) | `NK_API void nk_text_wrap_colored ( struct nk_context * , const char * , int , struct nk_color )` |
| [`ui\nk_textedit_cut`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4641) | `NK_API nk_bool nk_textedit_cut ( struct nk_text_edit * )` |
| [`ui\nk_textedit_delete`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4638) | `NK_API void nk_textedit_delete ( struct nk_text_edit * , int where , int len )` |
| [`ui\nk_textedit_delete_selection`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4639) | `NK_API void nk_textedit_delete_selection ( struct nk_text_edit * )` |
| [`ui\nk_textedit_free`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4636) | `NK_API void nk_textedit_free ( struct nk_text_edit * )` |
| [`ui\nk_textedit_init`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4634) | `NK_API void nk_textedit_init ( struct nk_text_edit * , const struct nk_allocator * , nk_size size )` |
| [`ui\nk_textedit_init_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4632) | `NK_API void nk_textedit_init_default ( struct nk_text_edit * )` |
| [`ui\nk_textedit_init_fixed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4635) | `NK_API void nk_textedit_init_fixed ( struct nk_text_edit * , void * memory , nk_size size )` |
| [`ui\nk_textedit_paste`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4642) | `NK_API nk_bool nk_textedit_paste ( struct nk_text_edit * , char const * , int len )` |
| [`ui\nk_textedit_redo`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4644) | `NK_API void nk_textedit_redo ( struct nk_text_edit * )` |
| [`ui\nk_textedit_select_all`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4640) | `NK_API void nk_textedit_select_all ( struct nk_text_edit * )` |
| [`ui\nk_textedit_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4637) | `NK_API void nk_textedit_text ( struct nk_text_edit * , const char * , int total_len )` |
| [`ui\nk_textedit_undo`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4643) | `NK_API void nk_textedit_undo ( struct nk_text_edit * )` |
| [`ui\nk_tooltip`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3839) | `NK_API void nk_tooltip ( struct nk_context * , const char * )` |
| [`ui\nk_tooltip_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3850) | `NK_API nk_bool nk_tooltip_begin ( struct nk_context * , float width )` |
| [`ui\nk_tooltip_begin_offset`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3851) | `NK_API nk_bool nk_tooltip_begin_offset ( struct nk_context * , float , enum nk_tooltip_pos , struct nk_vec2 )` |
| [`ui\nk_tooltip_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3852) | `NK_API void nk_tooltip_end ( struct nk_context * )` |
| [`ui\nk_tooltip_offset`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3840) | `NK_API void nk_tooltip_offset ( struct nk_context * ctx , const char * text , enum nk_tooltip_pos position , struct nk_vec2 offset )` |
| [`ui\nk_tooltipf`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3845) | `NK_API void nk_tooltipf ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 2 )` |
| [`ui\nk_tooltipf_offset`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3847) | `NK_API void nk_tooltipf_offset ( struct nk_context * , enum nk_tooltip_pos , struct nk_vec2 , NK_PRINTF_FORMAT_STRING const char * , ... ) NK_PRINTF_VARARG_FUNC ( 4 )` |
| [`ui\nk_tooltipfv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3846) | `NK_API void nk_tooltipfv ( struct nk_context * , NK_PRINTF_FORMAT_STRING const char * , va_list ) NK_PRINTF_VALIST_FUNC ( 2 )` |

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
