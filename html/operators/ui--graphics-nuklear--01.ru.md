# Nuklear — nuklear/nuklear.h: nk__begin … nk_input_motion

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
| [`ui\nk__begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1239) | Returns a draw command list iterator to iterate all draw commands accumulated over one frame. `NK_API const struct nk_command * nk__begin ( struct nk_context * )` |
| [`ui\nk__draw_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1314) | Returns a draw vertex command buffer iterator to iterate over the vertex draw command buffer `NK_API const struct nk_draw_command * nk__draw_begin ( const struct nk_context * , const struct nk_buffer * )` |
| [`ui\nk__draw_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1333) | `NK_API const struct nk_draw_command * nk__draw_end ( const struct nk_context * , const struct nk_buffer * )` |
| [`ui\nk__draw_list_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5096) | `NK_API const struct nk_draw_command * nk__draw_list_begin ( const struct nk_draw_list * , const struct nk_buffer * )` |
| [`ui\nk__draw_list_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5098) | `NK_API const struct nk_draw_command * nk__draw_list_end ( const struct nk_draw_list * , const struct nk_buffer * )` |
| [`ui\nk__draw_list_next`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5097) | `NK_API const struct nk_draw_command * nk__draw_list_next ( const struct nk_draw_command * , const struct nk_buffer * , const struct nk_draw_list * )` |
| [`ui\nk__draw_next`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1352) | `NK_API const struct nk_draw_command * nk__draw_next ( const struct nk_draw_command * , const struct nk_buffer * , const struct nk_context * )` |
| [`ui\nk__next`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1254) | Returns draw command pointer pointing to the next command inside the draw command list `NK_API const struct nk_command * nk__next ( struct nk_context * , const struct nk_command * )` |
| [`ui\nk_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1559) | `NK_API nk_bool nk_begin ( struct nk_context * ctx , const char * title , struct nk_rect bounds , nk_flags flags )` |
| [`ui\nk_begin_titled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1582) | `NK_API nk_bool nk_begin_titled ( struct nk_context * ctx , const char * name , const char * title , struct nk_rect bounds , nk_flags flags )` |
| [`ui\nk_buffer_clear`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4466) | `NK_API void nk_buffer_clear ( struct nk_buffer * )` |
| [`ui\nk_buffer_free`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4467) | `NK_API void nk_buffer_free ( struct nk_buffer * )` |
| [`ui\nk_buffer_info`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4462) | `NK_API void nk_buffer_info ( struct nk_memory_status * , const struct nk_buffer * )` |
| [`ui\nk_buffer_init`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4460) | `NK_API void nk_buffer_init ( struct nk_buffer * , const struct nk_allocator * , nk_size size )` |
| [`ui\nk_buffer_init_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4458) | `NK_API void nk_buffer_init_default ( struct nk_buffer * )` |
| [`ui\nk_buffer_init_fixed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4461) | `NK_API void nk_buffer_init_fixed ( struct nk_buffer * , void * memory , nk_size size )` |
| [`ui\nk_buffer_mark`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4464) | `NK_API void nk_buffer_mark ( struct nk_buffer * , enum nk_buffer_allocation_type type )` |
| [`ui\nk_buffer_memory`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4468) | `NK_API void * nk_buffer_memory ( struct nk_buffer * )` |
| [`ui\nk_buffer_memory_const`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4469) | `NK_API const void * nk_buffer_memory_const ( const struct nk_buffer * )` |
| [`ui\nk_buffer_push`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4463) | `NK_API void nk_buffer_push ( struct nk_buffer * , enum nk_buffer_allocation_type type , const void * memory , nk_size size , nk_size align )` |
| [`ui\nk_buffer_reset`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4465) | `NK_API void nk_buffer_reset ( struct nk_buffer * , enum nk_buffer_allocation_type type )` |
| [`ui\nk_buffer_total`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4470) | `NK_API nk_size nk_buffer_total ( const struct nk_buffer * )` |
| [`ui\nk_button_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3407) | `NK_API nk_bool nk_button_color ( struct nk_context * , struct nk_color )` |
| [`ui\nk_button_image`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3409) | `NK_API nk_bool nk_button_image ( struct nk_context * , struct nk_image img )` |
| [`ui\nk_button_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3412) | `NK_API nk_bool nk_button_image_label ( struct nk_context * , struct nk_image img , const char * , nk_flags text_alignment )` |
| [`ui\nk_button_image_label_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3420) | `NK_API nk_bool nk_button_image_label_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img , const char * , nk_flags text_alignment )` |
| [`ui\nk_button_image_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3417) | `NK_API nk_bool nk_button_image_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img )` |
| [`ui\nk_button_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3413) | `NK_API nk_bool nk_button_image_text ( struct nk_context * , struct nk_image img , const char * , int , nk_flags alignment )` |
| [`ui\nk_button_image_text_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3421) | `NK_API nk_bool nk_button_image_text_styled ( struct nk_context * , const struct nk_style_button * , struct nk_image img , const char * , int , nk_flags alignment )` |
| [`ui\nk_button_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3406) | `NK_API nk_bool nk_button_label ( struct nk_context * , const char * title )` |
| [`ui\nk_button_label_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3415) | `NK_API nk_bool nk_button_label_styled ( struct nk_context * , const struct nk_style_button * , const char * title )` |
| [`ui\nk_button_pop_behavior`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3424) | `NK_API nk_bool nk_button_pop_behavior ( struct nk_context * )` |
| [`ui\nk_button_push_behavior`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3423) | `NK_API nk_bool nk_button_push_behavior ( struct nk_context * , enum nk_button_behavior )` |
| [`ui\nk_button_set_behavior`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3422) | `NK_API void nk_button_set_behavior ( struct nk_context * , enum nk_button_behavior )` |
| [`ui\nk_button_symbol`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3408) | `NK_API nk_bool nk_button_symbol ( struct nk_context * , enum nk_symbol_type )` |
| [`ui\nk_button_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3410) | `NK_API nk_bool nk_button_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags text_alignment )` |
| [`ui\nk_button_symbol_label_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3419) | `NK_API nk_bool nk_button_symbol_label_styled ( struct nk_context * ctx , const struct nk_style_button * style , enum nk_symbol_type symbol , const char * title , nk_flags align )` |
| [`ui\nk_button_symbol_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3416) | `NK_API nk_bool nk_button_symbol_styled ( struct nk_context * , const struct nk_style_button * , enum nk_symbol_type )` |
| [`ui\nk_button_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3411) | `NK_API nk_bool nk_button_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )` |
| [`ui\nk_button_symbol_text_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3418) | `NK_API nk_bool nk_button_symbol_text_styled ( struct nk_context * , const struct nk_style_button * , enum nk_symbol_type , const char * , int , nk_flags alignment )` |
| [`ui\nk_button_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3405) | `NK_API nk_bool nk_button_text ( struct nk_context * , const char * title , int len )` |
| [`ui\nk_button_text_styled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3414) | `NK_API nk_bool nk_button_text_styled ( struct nk_context * , const struct nk_style_button * , const char * title , int len )` |
| [`ui\nk_chart_add_slot`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3768) | `NK_API void nk_chart_add_slot ( struct nk_context * ctx , const enum nk_chart_type , int count , float min_value , float max_value )` |
| [`ui\nk_chart_add_slot_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3769) | `NK_API void nk_chart_add_slot_colored ( struct nk_context * ctx , const enum nk_chart_type , struct nk_color , struct nk_color active , int count , float min_value , float max_value )` |
| [`ui\nk_chart_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3766) | `NK_API nk_bool nk_chart_begin ( struct nk_context * , enum nk_chart_type , int num , float min , float max )` |
| [`ui\nk_chart_begin_colored`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3767) | `NK_API nk_bool nk_chart_begin_colored ( struct nk_context * , enum nk_chart_type , struct nk_color , struct nk_color active , int num , float min , float max )` |
| [`ui\nk_chart_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3772) | `NK_API void nk_chart_end ( struct nk_context * )` |
| [`ui\nk_chart_push`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3770) | `NK_API nk_flags nk_chart_push ( struct nk_context * , float )` |
| [`ui\nk_chart_push_slot`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3771) | `NK_API nk_flags nk_chart_push_slot ( struct nk_context * , float , int )` |
| [`ui\nk_check_flags_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3433) | `NK_API unsigned nk_check_flags_label ( struct nk_context * , const char * , unsigned int flags , unsigned int value )` |
| [`ui\nk_check_flags_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3434) | `NK_API unsigned nk_check_flags_text ( struct nk_context * , const char * , int , unsigned int flags , unsigned int value )` |
| [`ui\nk_check_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3430) | `NK_API nk_bool nk_check_label ( struct nk_context * , const char * , nk_bool active )` |
| [`ui\nk_check_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3431) | `NK_API nk_bool nk_check_text ( struct nk_context * , const char * , int , nk_bool active )` |
| [`ui\nk_check_text_align`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3432) | `NK_API nk_bool nk_check_text_align ( struct nk_context * , const char * , int , nk_bool active , nk_flags widget_alignment , nk_flags text_alignment )` |
| [`ui\nk_checkbox_flags_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3439) | `NK_API nk_bool nk_checkbox_flags_label ( struct nk_context * , const char * , unsigned int * flags , unsigned int value )` |
| [`ui\nk_checkbox_flags_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3440) | `NK_API nk_bool nk_checkbox_flags_text ( struct nk_context * , const char * , int , unsigned int * flags , unsigned int value )` |
| [`ui\nk_checkbox_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3435) | `NK_API nk_bool nk_checkbox_label ( struct nk_context * , const char * , nk_bool * active )` |
| [`ui\nk_checkbox_label_align`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3436) | `NK_API nk_bool nk_checkbox_label_align ( struct nk_context * ctx , const char * label , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )` |
| [`ui\nk_checkbox_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3437) | `NK_API nk_bool nk_checkbox_text ( struct nk_context * , const char * , int , nk_bool * active )` |
| [`ui\nk_checkbox_text_align`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3438) | `NK_API nk_bool nk_checkbox_text_align ( struct nk_context * ctx , const char * text , int len , nk_bool * active , nk_flags widget_alignment , nk_flags text_alignment )` |
| [`ui\nk_clear`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L680) | Resets the context state at the end of the frame. `NK_API void nk_clear ( struct nk_context * )` |
| [`ui\nk_color_cf`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3995) | `NK_API struct nk_colorf nk_color_cf ( struct nk_color )` |
| [`ui\nk_color_d`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3996) | `NK_API void nk_color_d ( double * r , double * g , double * b , double * a , struct nk_color )` |
| [`ui\nk_color_dv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3997) | `NK_API void nk_color_dv ( double * rgba_out , struct nk_color )` |
| [`ui\nk_color_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3993) | `NK_API void nk_color_f ( float * r , float * g , float * b , float * a , struct nk_color )` |
| [`ui\nk_color_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3994) | `NK_API void nk_color_fv ( float * rgba_out , struct nk_color )` |
| [`ui\nk_color_hex_rgb`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4001) | `NK_API void nk_color_hex_rgb ( char * output , struct nk_color )` |
| [`ui\nk_color_hex_rgba`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4000) | `NK_API void nk_color_hex_rgba ( char * output , struct nk_color )` |
| [`ui\nk_color_hsv_b`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4004) | `NK_API void nk_color_hsv_b ( nk_byte * out_h , nk_byte * out_s , nk_byte * out_v , struct nk_color )` |
| [`ui\nk_color_hsv_bv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4006) | `NK_API void nk_color_hsv_bv ( nk_byte * hsv_out , struct nk_color )` |
| [`ui\nk_color_hsv_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4007) | `NK_API void nk_color_hsv_f ( float * out_h , float * out_s , float * out_v , struct nk_color )` |
| [`ui\nk_color_hsv_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4008) | `NK_API void nk_color_hsv_fv ( float * hsv_out , struct nk_color )` |
| [`ui\nk_color_hsv_i`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4003) | `NK_API void nk_color_hsv_i ( int * out_h , int * out_s , int * out_v , struct nk_color )` |
| [`ui\nk_color_hsv_iv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4005) | `NK_API void nk_color_hsv_iv ( int * hsv_out , struct nk_color )` |
| [`ui\nk_color_hsva_b`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4011) | `NK_API void nk_color_hsva_b ( nk_byte * h , nk_byte * s , nk_byte * v , nk_byte * a , struct nk_color )` |
| [`ui\nk_color_hsva_bv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4013) | `NK_API void nk_color_hsva_bv ( nk_byte * hsva_out , struct nk_color )` |
| [`ui\nk_color_hsva_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4014) | `NK_API void nk_color_hsva_f ( float * out_h , float * out_s , float * out_v , float * out_a , struct nk_color )` |
| [`ui\nk_color_hsva_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4015) | `NK_API void nk_color_hsva_fv ( float * hsva_out , struct nk_color )` |
| [`ui\nk_color_hsva_i`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4010) | `NK_API void nk_color_hsva_i ( int * h , int * s , int * v , int * a , struct nk_color )` |
| [`ui\nk_color_hsva_iv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4012) | `NK_API void nk_color_hsva_iv ( int * hsva_out , struct nk_color )` |
| [`ui\nk_color_pick`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3505) | `NK_API nk_bool nk_color_pick ( struct nk_context * , struct nk_colorf * , enum nk_color_format )` |
| [`ui\nk_color_picker`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3504) | `NK_API struct nk_colorf nk_color_picker ( struct nk_context * , struct nk_colorf , enum nk_color_format )` |
| [`ui\nk_color_u32`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3999) | `NK_API nk_uint nk_color_u32 ( struct nk_color )` |
| [`ui\nk_colorf_hsva_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3977) | `NK_API void nk_colorf_hsva_f ( float * out_h , float * out_s , float * out_v , float * out_a , struct nk_colorf in )` |
| [`ui\nk_colorf_hsva_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3978) | `NK_API void nk_colorf_hsva_fv ( float * hsva , struct nk_colorf in )` |
| [`ui\nk_combo`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3790) | `NK_API int nk_combo ( struct nk_context * , const char * const * items , int count , int selected , int item_height , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3805) | `NK_API nk_bool nk_combo_begin_color ( struct nk_context * , struct nk_color color , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_image`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3809) | `NK_API nk_bool nk_combo_begin_image ( struct nk_context * , struct nk_image img , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3810) | `NK_API nk_bool nk_combo_begin_image_label ( struct nk_context * , const char * selected , struct nk_image , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3811) | `NK_API nk_bool nk_combo_begin_image_text ( struct nk_context * , const char * selected , int , struct nk_image , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3804) | `NK_API nk_bool nk_combo_begin_label ( struct nk_context * , const char * selected , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_symbol`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3806) | `NK_API nk_bool nk_combo_begin_symbol ( struct nk_context * , enum nk_symbol_type , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3807) | `NK_API nk_bool nk_combo_begin_symbol_label ( struct nk_context * , const char * selected , enum nk_symbol_type , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3808) | `NK_API nk_bool nk_combo_begin_symbol_text ( struct nk_context * , const char * selected , int , enum nk_symbol_type , struct nk_vec2 size )` |
| [`ui\nk_combo_begin_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3803) | `NK_API nk_bool nk_combo_begin_text ( struct nk_context * , const char * selected , int , struct nk_vec2 size )` |
| [`ui\nk_combo_callback`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3793) | `NK_API int nk_combo_callback ( struct nk_context * , void ( * item_getter ) ( void * , int , const char * * ) , void * userdata , int selected , int count , int item_height , struct nk_vec2 size )` |
| [`ui\nk_combo_close`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3818) | `NK_API void nk_combo_close ( struct nk_context * )` |
| [`ui\nk_combo_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3819) | `NK_API void nk_combo_end ( struct nk_context * )` |
| [`ui\nk_combo_item_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3814) | `NK_API nk_bool nk_combo_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )` |
| [`ui\nk_combo_item_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3815) | `NK_API nk_bool nk_combo_item_image_text ( struct nk_context * , struct nk_image , const char * , int , nk_flags alignment )` |
| [`ui\nk_combo_item_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3812) | `NK_API nk_bool nk_combo_item_label ( struct nk_context * , const char * , nk_flags alignment )` |
| [`ui\nk_combo_item_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3816) | `NK_API nk_bool nk_combo_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )` |
| [`ui\nk_combo_item_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3817) | `NK_API nk_bool nk_combo_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )` |
| [`ui\nk_combo_item_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3813) | `NK_API nk_bool nk_combo_item_text ( struct nk_context * , const char * , int , nk_flags alignment )` |
| [`ui\nk_combo_separator`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3791) | `NK_API int nk_combo_separator ( struct nk_context * , const char * items_separated_by_separator , int separator , int selected , int count , int item_height , struct nk_vec2 size )` |
| [`ui\nk_combo_string`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3792) | `NK_API int nk_combo_string ( struct nk_context * , const char * items_separated_by_zeros , int selected , int count , int item_height , struct nk_vec2 size )` |
| [`ui\nk_combobox`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3794) | `NK_API nk_bool nk_combobox ( struct nk_context * , const char * const * items , int count , int * selected , int item_height , struct nk_vec2 size )` |
| [`ui\nk_combobox_callback`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3797) | `NK_API nk_bool nk_combobox_callback ( struct nk_context * , void ( * item_getter ) ( void * , int , const char * * ) , void * , int * selected , int count , int item_height , struct nk_vec2 size )` |
| [`ui\nk_combobox_separator`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3796) | `NK_API nk_bool nk_combobox_separator ( struct nk_context * , const char * items_separated_by_separator , int separator , int * selected , int count , int item_height , struct nk_vec2 size )` |
| [`ui\nk_combobox_string`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3795) | `NK_API nk_bool nk_combobox_string ( struct nk_context * , const char * items_separated_by_zeros , int * selected , int count , int item_height , struct nk_vec2 size )` |
| [`ui\nk_contextual_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3825) | `NK_API nk_bool nk_contextual_begin ( struct nk_context * , nk_flags , struct nk_vec2 , struct nk_rect trigger_bounds )` |
| [`ui\nk_contextual_close`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3832) | `NK_API void nk_contextual_close ( struct nk_context * )` |
| [`ui\nk_contextual_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3833) | `NK_API void nk_contextual_end ( struct nk_context * )` |
| [`ui\nk_contextual_item_image_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3828) | `NK_API nk_bool nk_contextual_item_image_label ( struct nk_context * , struct nk_image , const char * , nk_flags alignment )` |
| [`ui\nk_contextual_item_image_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3829) | `NK_API nk_bool nk_contextual_item_image_text ( struct nk_context * , struct nk_image , const char * , int len , nk_flags alignment )` |
| [`ui\nk_contextual_item_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3827) | `NK_API nk_bool nk_contextual_item_label ( struct nk_context * , const char * , nk_flags align )` |
| [`ui\nk_contextual_item_symbol_label`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3830) | `NK_API nk_bool nk_contextual_item_symbol_label ( struct nk_context * , enum nk_symbol_type , const char * , nk_flags alignment )` |
| [`ui\nk_contextual_item_symbol_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3831) | `NK_API nk_bool nk_contextual_item_symbol_text ( struct nk_context * , enum nk_symbol_type , const char * , int , nk_flags alignment )` |
| [`ui\nk_contextual_item_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3826) | `NK_API nk_bool nk_contextual_item_text ( struct nk_context * , const char * , int , nk_flags align )` |
| [`ui\nk_convert`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1299) | Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices. `NK_API nk_flags nk_convert ( struct nk_context * , struct nk_buffer * cmds , struct nk_buffer * vertices , struct nk_buffer * elements , const struct nk_convert_config * )` |
| [`ui\nk_do_tooltip`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3841) | `NK_API void nk_do_tooltip ( struct nk_context * , const char * , struct nk_rect )` |
| [`ui\nk_do_tooltip_delay`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3842) | `NK_API void nk_do_tooltip_delay ( struct nk_context * , const char * , struct nk_rect , float * )` |
| [`ui\nk_do_tooltip_delay_clicked`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3843) | `NK_API void nk_do_tooltip_delay_clicked ( struct nk_context * , const char * , struct nk_rect , float * timer , nk_bool * )` |
| [`ui\nk_draw_image`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4915) | `NK_API void nk_draw_image ( struct nk_command_buffer * , struct nk_rect , const struct nk_image * , struct nk_color )` |
| [`ui\nk_draw_list_add_image`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5126) | `NK_API void nk_draw_list_add_image ( struct nk_draw_list * , struct nk_image texture , struct nk_rect rect , struct nk_color )` |
| [`ui\nk_draw_list_add_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5127) | `NK_API void nk_draw_list_add_text ( struct nk_draw_list * , const struct nk_user_font * , struct nk_rect , const char * text , int len , float font_height , struct nk_color )` |
| [`ui\nk_draw_list_fill_circle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5122) | `NK_API void nk_draw_list_fill_circle ( struct nk_draw_list * , struct nk_vec2 center , float radius , struct nk_color col , unsigned int segs )` |
| [`ui\nk_draw_list_fill_poly_convex`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5123) | `NK_API void nk_draw_list_fill_poly_convex ( struct nk_draw_list * , const struct nk_vec2 * points , const unsigned int count , struct nk_color , enum nk_anti_aliasing )` |
| [`ui\nk_draw_list_fill_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5119) | `NK_API void nk_draw_list_fill_rect ( struct nk_draw_list * , struct nk_rect rect , struct nk_color , float rounding )` |
| [`ui\nk_draw_list_fill_rect_multi_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5120) | `NK_API void nk_draw_list_fill_rect_multi_color ( struct nk_draw_list * , struct nk_rect rect , struct nk_color left , struct nk_color top , struct nk_color right , struct nk_color bottom )` |
| [`ui\nk_draw_list_fill_triangle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5121) | `NK_API void nk_draw_list_fill_triangle ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_vec2 c , struct nk_color )` |
| [`ui\nk_draw_list_init`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5091) | `NK_API void nk_draw_list_init ( struct nk_draw_list * )` |
| [`ui\nk_draw_list_path_arc_to`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5104) | `NK_API void nk_draw_list_path_arc_to ( struct nk_draw_list * , struct nk_vec2 center , float radius , float a_min , float a_max , unsigned int segments )` |
| [`ui\nk_draw_list_path_arc_to_fast`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5103) | `NK_API void nk_draw_list_path_arc_to_fast ( struct nk_draw_list * , struct nk_vec2 center , float radius , int a_min , int a_max )` |
| [`ui\nk_draw_list_path_clear`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5101) | `NK_API void nk_draw_list_path_clear ( struct nk_draw_list * )` |
| [`ui\nk_draw_list_path_curve_to`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5106) | `NK_API void nk_draw_list_path_curve_to ( struct nk_draw_list * , struct nk_vec2 p2 , struct nk_vec2 p3 , struct nk_vec2 p4 , unsigned int num_segments )` |
| [`ui\nk_draw_list_path_fill`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5107) | `NK_API void nk_draw_list_path_fill ( struct nk_draw_list * , struct nk_color )` |
| [`ui\nk_draw_list_path_line_to`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5102) | `NK_API void nk_draw_list_path_line_to ( struct nk_draw_list * , struct nk_vec2 pos )` |
| [`ui\nk_draw_list_path_rect_to`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5105) | `NK_API void nk_draw_list_path_rect_to ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , float rounding )` |
| [`ui\nk_draw_list_path_stroke`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5108) | `NK_API void nk_draw_list_path_stroke ( struct nk_draw_list * , struct nk_color , enum nk_draw_list_stroke closed , float thickness )` |
| [`ui\nk_draw_list_push_userdata`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5129) | `NK_API void nk_draw_list_push_userdata ( struct nk_draw_list * , nk_handle userdata )` |
| [`ui\nk_draw_list_setup`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5092) | `NK_API void nk_draw_list_setup ( struct nk_draw_list * , const struct nk_convert_config * , struct nk_buffer * cmds , struct nk_buffer * vertices , struct nk_buffer * elements , enum nk_anti_aliasing line_aa , enum nk_anti_aliasing shape_aa )` |
| [`ui\nk_draw_list_stroke_circle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5114) | `NK_API void nk_draw_list_stroke_circle ( struct nk_draw_list * , struct nk_vec2 center , float radius , struct nk_color , unsigned int segs , float thickness )` |
| [`ui\nk_draw_list_stroke_curve`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5115) | `NK_API void nk_draw_list_stroke_curve ( struct nk_draw_list * , struct nk_vec2 p0 , struct nk_vec2 cp0 , struct nk_vec2 cp1 , struct nk_vec2 p1 , struct nk_color , unsigned int segments , float thickness )` |
| [`ui\nk_draw_list_stroke_line`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5111) | `NK_API void nk_draw_list_stroke_line ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_color , float thickness )` |
| [`ui\nk_draw_list_stroke_poly_line`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5116) | `NK_API void nk_draw_list_stroke_poly_line ( struct nk_draw_list * , const struct nk_vec2 * pnts , const unsigned int cnt , struct nk_color , enum nk_draw_list_stroke , float thickness , enum nk_anti_aliasing )` |
| [`ui\nk_draw_list_stroke_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5112) | `NK_API void nk_draw_list_stroke_rect ( struct nk_draw_list * , struct nk_rect rect , struct nk_color , float rounding , float thickness )` |
| [`ui\nk_draw_list_stroke_triangle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L5113) | `NK_API void nk_draw_list_stroke_triangle ( struct nk_draw_list * , struct nk_vec2 a , struct nk_vec2 b , struct nk_vec2 c , struct nk_color , float thickness )` |
| [`ui\nk_draw_nine_slice`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4916) | `NK_API void nk_draw_nine_slice ( struct nk_command_buffer * , struct nk_rect , const struct nk_nine_slice * , struct nk_color )` |
| [`ui\nk_draw_text`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4917) | `NK_API void nk_draw_text ( struct nk_command_buffer * , struct nk_rect , const char * text , int len , const struct nk_user_font * , struct nk_color , struct nk_color )` |
| [`ui\nk_edit_buffer`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3758) | `NK_API nk_flags nk_edit_buffer ( struct nk_context * , nk_flags , struct nk_text_edit * , nk_plugin_filter )` |
| [`ui\nk_edit_focus`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3759) | `NK_API void nk_edit_focus ( struct nk_context * , nk_flags flags )` |
| [`ui\nk_edit_string`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3756) | `NK_API nk_flags nk_edit_string ( struct nk_context * , nk_flags , char * buffer , int * len , int max , nk_plugin_filter )` |
| [`ui\nk_edit_string_zero_terminated`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3757) | `NK_API nk_flags nk_edit_string_zero_terminated ( struct nk_context * , nk_flags , char * buffer , int max , nk_plugin_filter )` |
| [`ui\nk_edit_unfocus`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3760) | `NK_API void nk_edit_unfocus ( struct nk_context * )` |
| [`ui\nk_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L1598) | `NK_API void nk_end ( struct nk_context * ctx )` |
| [`ui\nk_fill_arc`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4910) | `NK_API void nk_fill_arc ( struct nk_command_buffer * , float cx , float cy , float radius , float a_min , float a_max , struct nk_color )` |
| [`ui\nk_fill_circle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4909) | `NK_API void nk_fill_circle ( struct nk_command_buffer * , struct nk_rect , struct nk_color )` |
| [`ui\nk_fill_polygon`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4912) | `NK_API void nk_fill_polygon ( struct nk_command_buffer * , const float * points , int point_count , struct nk_color )` |
| [`ui\nk_fill_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4907) | `NK_API void nk_fill_rect ( struct nk_command_buffer * , struct nk_rect , float rounding , struct nk_color )` |
| [`ui\nk_fill_rect_multi_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4908) | `NK_API void nk_fill_rect_multi_color ( struct nk_command_buffer * , struct nk_rect , struct nk_color left , struct nk_color top , struct nk_color right , struct nk_color bottom )` |
| [`ui\nk_fill_triangle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4911) | `NK_API void nk_fill_triangle ( struct nk_command_buffer * , float x0 , float y0 , float x1 , float y1 , float x2 , float y2 , struct nk_color )` |
| [`ui\nk_filter_ascii`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4623) | `NK_API nk_bool nk_filter_ascii ( const struct nk_text_edit * , nk_rune unicode )` |
| [`ui\nk_filter_binary`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4628) | `NK_API nk_bool nk_filter_binary ( const struct nk_text_edit * , nk_rune unicode )` |
| [`ui\nk_filter_decimal`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4625) | `NK_API nk_bool nk_filter_decimal ( const struct nk_text_edit * , nk_rune unicode )` |
| [`ui\nk_filter_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4622) | `NK_API nk_bool nk_filter_default ( const struct nk_text_edit * , nk_rune unicode )` |
| [`ui\nk_filter_float`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4624) | `NK_API nk_bool nk_filter_float ( const struct nk_text_edit * , nk_rune unicode )` |
| [`ui\nk_filter_hex`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4626) | `NK_API nk_bool nk_filter_hex ( const struct nk_text_edit * , nk_rune unicode )` |
| [`ui\nk_filter_oct`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4627) | `NK_API nk_bool nk_filter_oct ( const struct nk_text_edit * , nk_rune unicode )` |
| [`ui\nk_font_atlas_add`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4365) | `NK_API struct nk_font * nk_font_atlas_add ( struct nk_font_atlas * , const struct nk_font_config * )` |
| [`ui\nk_font_atlas_add_compressed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4373) | `NK_API struct nk_font * nk_font_atlas_add_compressed ( struct nk_font_atlas * , void * memory , nk_size size , float height , const struct nk_font_config * )` |
| [`ui\nk_font_atlas_add_compressed_base85`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4374) | `NK_API struct nk_font * nk_font_atlas_add_compressed_base85 ( struct nk_font_atlas * , const char * data , float height , const struct nk_font_config * config )` |
| [`ui\nk_font_atlas_add_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4367) | `NK_API struct nk_font * nk_font_atlas_add_default ( struct nk_font_atlas * , float height , const struct nk_font_config * )` |
| [`ui\nk_font_atlas_add_from_file`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4371) | `NK_API struct nk_font * nk_font_atlas_add_from_file ( struct nk_font_atlas * atlas , const char * file_path , float height , const struct nk_font_config * )` |
| [`ui\nk_font_atlas_add_from_memory`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4369) | `NK_API struct nk_font * nk_font_atlas_add_from_memory ( struct nk_font_atlas * atlas , void * memory , nk_size size , float height , const struct nk_font_config * config )` |
| [`ui\nk_font_atlas_bake`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4375) | `NK_API const void * nk_font_atlas_bake ( struct nk_font_atlas * , int * width , int * height , enum nk_font_atlas_format )` |
| [`ui\nk_font_atlas_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4363) | `NK_API void nk_font_atlas_begin ( struct nk_font_atlas * )` |
| [`ui\nk_font_atlas_cleanup`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4378) | `NK_API void nk_font_atlas_cleanup ( struct nk_font_atlas * atlas )` |
| [`ui\nk_font_atlas_clear`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4379) | `NK_API void nk_font_atlas_clear ( struct nk_font_atlas * )` |
| [`ui\nk_font_atlas_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4376) | `NK_API void nk_font_atlas_end ( struct nk_font_atlas * , nk_handle tex , struct nk_draw_null_texture * )` |
| [`ui\nk_font_atlas_init`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4361) | `NK_API void nk_font_atlas_init ( struct nk_font_atlas * , const struct nk_allocator * )` |
| [`ui\nk_font_atlas_init_custom`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4362) | `NK_API void nk_font_atlas_init_custom ( struct nk_font_atlas * , const struct nk_allocator * persistent , const struct nk_allocator * transient )` |
| [`ui\nk_font_atlas_init_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4359) | `NK_API void nk_font_atlas_init_default ( struct nk_font_atlas * )` |
| [`ui\nk_font_chinese_glyph_ranges`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4354) | `NK_API const nk_rune * nk_font_chinese_glyph_ranges ( void )` |
| [`ui\nk_font_config`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4364) | `NK_API struct nk_font_config nk_font_config ( float pixel_height )` |
| [`ui\nk_font_cyrillic_glyph_ranges`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4355) | `NK_API const nk_rune * nk_font_cyrillic_glyph_ranges ( void )` |
| [`ui\nk_font_default_glyph_ranges`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4353) | some language glyph codepoint ranges `NK_API const nk_rune * nk_font_default_glyph_ranges ( void )` |
| [`ui\nk_font_find_glyph`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4377) | `NK_API const struct nk_font_glyph * nk_font_find_glyph ( const struct nk_font * , nk_rune unicode )` |
| [`ui\nk_font_korean_glyph_ranges`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4356) | `NK_API const nk_rune * nk_font_korean_glyph_ranges ( void )` |
| [`ui\nk_free`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L692) | Frees all memory allocated by nuklear; Not needed if context was initialized with \`nk\_init\_fixed\`. `NK_API void nk_free ( struct nk_context * )` |
| [`ui\nk_get_null_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4055) | `NK_API struct nk_rect nk_get_null_rect ( void )` |
| [`ui\nk_group_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2903) | Starts a new widget group. `NK_API nk_bool nk_group_begin ( struct nk_context * , const char * title , nk_flags )` |
| [`ui\nk_group_begin_titled`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2918) | Starts a new widget group. `NK_API nk_bool nk_group_begin_titled ( struct nk_context * , const char * name , const char * title , nk_flags )` |
| [`ui\nk_group_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2931) | `NK_API void nk_group_end ( struct nk_context * )` |
| [`ui\nk_group_get_scroll`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2999) | `NK_API void nk_group_get_scroll ( struct nk_context * , const char * id , nk_uint * x_offset , nk_uint * y_offset )` |
| [`ui\nk_group_scrolled_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2970) | `NK_API nk_bool nk_group_scrolled_begin ( struct nk_context * , struct nk_scroll * off , const char * title , nk_flags )` |
| [`ui\nk_group_scrolled_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2983) | `NK_API void nk_group_scrolled_end ( struct nk_context * )` |
| [`ui\nk_group_scrolled_offset_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L2951) | `NK_API nk_bool nk_group_scrolled_offset_begin ( struct nk_context * , nk_uint * x_offset , nk_uint * y_offset , const char * title , nk_flags flags )` |
| [`ui\nk_group_set_scroll`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3015) | `NK_API void nk_group_set_scroll ( struct nk_context * , const char * id , nk_uint x_offset , nk_uint y_offset )` |
| [`ui\nk_handle_id`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4022) | `NK_API nk_handle nk_handle_id ( int )` |
| [`ui\nk_handle_ptr`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4021) | `NK_API nk_handle nk_handle_ptr ( void * )` |
| [`ui\nk_hsv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3980) | `NK_API struct nk_color nk_hsv ( int h , int s , int v )` |
| [`ui\nk_hsv_bv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3982) | `NK_API struct nk_color nk_hsv_bv ( const nk_byte * hsv )` |
| [`ui\nk_hsv_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3983) | `NK_API struct nk_color nk_hsv_f ( float h , float s , float v )` |
| [`ui\nk_hsv_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3984) | `NK_API struct nk_color nk_hsv_fv ( const float * hsv )` |
| [`ui\nk_hsv_iv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3981) | `NK_API struct nk_color nk_hsv_iv ( const int * hsv )` |
| [`ui\nk_hsva`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3986) | `NK_API struct nk_color nk_hsva ( int h , int s , int v , int a )` |
| [`ui\nk_hsva_bv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3988) | `NK_API struct nk_color nk_hsva_bv ( const nk_byte * hsva )` |
| [`ui\nk_hsva_colorf`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3975) | `NK_API struct nk_colorf nk_hsva_colorf ( float h , float s , float v , float a )` |
| [`ui\nk_hsva_colorfv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3976) | `NK_API struct nk_colorf nk_hsva_colorfv ( const float * c )` |
| [`ui\nk_hsva_f`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3989) | `NK_API struct nk_color nk_hsva_f ( float h , float s , float v , float a )` |
| [`ui\nk_hsva_fv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3990) | `NK_API struct nk_color nk_hsva_fv ( const float * hsva )` |
| [`ui\nk_hsva_iv`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3987) | `NK_API struct nk_color nk_hsva_iv ( const int * hsva )` |
| [`ui\nk_image`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3364) | `NK_API void nk_image ( struct nk_context * , struct nk_image )` |
| [`ui\nk_image_color`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3365) | `NK_API void nk_image_color ( struct nk_context * , struct nk_image , struct nk_color )` |
| [`ui\nk_image_handle`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4023) | `NK_API struct nk_image nk_image_handle ( nk_handle )` |
| [`ui\nk_image_id`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4025) | `NK_API struct nk_image nk_image_id ( int )` |
| [`ui\nk_image_is_subimage`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4026) | `NK_API nk_bool nk_image_is_subimage ( const struct nk_image * img )` |
| [`ui\nk_image_ptr`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4024) | `NK_API struct nk_image nk_image_ptr ( void * )` |
| [`ui\nk_init`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L645) | `NK_API nk_bool nk_init ( struct nk_context * , const struct nk_allocator * , const struct nk_user_font * )` |
| [`ui\nk_init_custom`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L665) | Initializes a \`nk\_context\` struct from two different either fixed or growing buffers. `NK_API nk_bool nk_init_custom ( struct nk_context * , struct nk_buffer * cmds , struct nk_buffer * pool , const struct nk_user_font * )` |
| [`ui\nk_init_default`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L600) | `NK_API nk_bool nk_init_default ( struct nk_context * , const struct nk_user_font * )` |
| [`ui\nk_init_fixed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L625) | `NK_API nk_bool nk_init_fixed ( struct nk_context * , void * memory , nk_size size , const struct nk_user_font * )` |
| [`ui\nk_input_any_mouse_click_in_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4966) | `NK_API nk_bool nk_input_any_mouse_click_in_rect ( const struct nk_input * , struct nk_rect )` |
| [`ui\nk_input_begin`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L846) | Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions. `NK_API void nk_input_begin ( struct nk_context * )` |
| [`ui\nk_input_button`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L890) | Mirrors the state of a specific mouse button to nuklear `NK_API void nk_input_button ( struct nk_context * , enum nk_buttons , int x , int y , nk_bool down )` |
| [`ui\nk_input_char`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L924) | Copies a single ASCII character into an internal text buffer `NK_API void nk_input_char ( struct nk_context * , char )` |
| [`ui\nk_input_end`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L968) | End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely. `NK_API void nk_input_end ( struct nk_context * )` |
| [`ui\nk_input_glyph`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L939) | Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer. `NK_API void nk_input_glyph ( struct nk_context * , const nk_glyph )` |
| [`ui\nk_input_has_mouse_click`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4960) | `NK_API nk_bool nk_input_has_mouse_click ( const struct nk_input * , enum nk_buttons )` |
| [`ui\nk_input_has_mouse_click_down_in_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4963) | `NK_API nk_bool nk_input_has_mouse_click_down_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect , nk_bool down )` |
| [`ui\nk_input_has_mouse_click_in_button_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4962) | `NK_API nk_bool nk_input_has_mouse_click_in_button_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )` |
| [`ui\nk_input_has_mouse_click_in_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4961) | `NK_API nk_bool nk_input_has_mouse_click_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )` |
| [`ui\nk_input_is_key_down`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4980) | `NK_API nk_bool nk_input_is_key_down ( const struct nk_input * , enum nk_keys )` |
| [`ui\nk_input_is_key_pressed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4978) | `NK_API nk_bool nk_input_is_key_pressed ( const struct nk_input * , enum nk_keys )` |
| [`ui\nk_input_is_key_released`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4979) | `NK_API nk_bool nk_input_is_key_released ( const struct nk_input * , enum nk_keys )` |
| [`ui\nk_input_is_mouse_click_down_in_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4965) | `NK_API nk_bool nk_input_is_mouse_click_down_in_rect ( const struct nk_input * i , enum nk_buttons id , struct nk_rect b , nk_bool down )` |
| [`ui\nk_input_is_mouse_click_in_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4964) | `NK_API nk_bool nk_input_is_mouse_click_in_rect ( const struct nk_input * , enum nk_buttons , struct nk_rect )` |
| [`ui\nk_input_is_mouse_down`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4975) | `NK_API nk_bool nk_input_is_mouse_down ( const struct nk_input * , enum nk_buttons )` |
| [`ui\nk_input_is_mouse_hovering_delay_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4970) | `NK_API nk_bool nk_input_is_mouse_hovering_delay_rect ( const struct nk_context * , struct nk_rect , float * , float )` |
| [`ui\nk_input_is_mouse_hovering_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4968) | `NK_API nk_bool nk_input_is_mouse_hovering_rect ( const struct nk_input * , struct nk_rect )` |
| [`ui\nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4972) | `NK_API nk_bool nk_input_is_mouse_hovering_still_delay_clicked_rect ( const struct nk_context * , struct nk_rect , float * , float , nk_bool * )` |
| [`ui\nk_input_is_mouse_hovering_still_delay_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4971) | `NK_API nk_bool nk_input_is_mouse_hovering_still_delay_rect ( const struct nk_context * , struct nk_rect , float * , float )` |
| [`ui\nk_input_is_mouse_hovering_still_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4969) | `NK_API nk_bool nk_input_is_mouse_hovering_still_rect ( const struct nk_input * , struct nk_rect )` |
| [`ui\nk_input_is_mouse_moved`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4973) | `NK_API nk_bool nk_input_is_mouse_moved ( const struct nk_input * )` |
| [`ui\nk_input_is_mouse_pressed`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4976) | `NK_API nk_bool nk_input_is_mouse_pressed ( const struct nk_input * , enum nk_buttons )` |
| [`ui\nk_input_is_mouse_prev_hovering_rect`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4967) | `NK_API nk_bool nk_input_is_mouse_prev_hovering_rect ( const struct nk_input * , struct nk_rect )` |
| [`ui\nk_input_is_mouse_released`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4977) | `NK_API nk_bool nk_input_is_mouse_released ( const struct nk_input * , enum nk_buttons )` |
| [`ui\nk_input_key`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L874) | Mirrors the state of a specific key to nuklear `NK_API void nk_input_key ( struct nk_context * , enum nk_keys , nk_bool down )` |
| [`ui\nk_input_motion`](../../third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L860) | Mirrors current mouse position to nuklear `NK_API void nk_input_motion ( struct nk_context * , int x , int y )` |

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
