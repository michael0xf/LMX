# CSS

[Все группы операторов](../operators.ru.md)

Группа: `document\css`.

<a id="library-netsurf-extra-libcss"></a>
## libcss

Разбор и выбор CSS с представлением поддерживаемых чисел в формате с фиксированной точкой.

[Справка библиотеки](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3) · [Каталог операций](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx)

### Пример

Целое 2 преобразуется в значение 2048 с десятью дробными битами.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libcss\capi_d727ee68b3b0352c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | `2` — Integer source value. |

В проверке примера ожидается: `2048`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libcss/computed.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\css\css_computed_align_content`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L496) | `uint8_t css_computed_align_content ( const css_computed_style * style )` |
| [`document\css\css_computed_align_items`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L499) | `uint8_t css_computed_align_items ( const css_computed_style * style )` |
| [`document\css\css_computed_align_self`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L502) | `uint8_t css_computed_align_self ( const css_computed_style * style )` |
| [`document\css\css_computed_background_attachment`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L262) | `uint8_t css_computed_background_attachment ( const css_computed_style * style )` |
| [`document\css\css_computed_background_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L238) | `uint8_t css_computed_background_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_background_image`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L179) | `uint8_t css_computed_background_image ( const css_computed_style * style , lwc_string * * url )` |
| [`document\css\css_computed_background_position`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L380) | `uint8_t css_computed_background_position ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )` |
| [`document\css\css_computed_background_repeat`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L327) | `uint8_t css_computed_background_repeat ( const css_computed_style * style )` |
| [`document\css\css_computed_border_bottom_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L219) | `uint8_t css_computed_border_bottom_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_border_bottom_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L449) | `uint8_t css_computed_border_bottom_style ( const css_computed_style * style )` |
| [`document\css\css_computed_border_bottom_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L171) | `uint8_t css_computed_border_bottom_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_border_collapse`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L265) | `uint8_t css_computed_border_collapse ( const css_computed_style * style )` |
| [`document\css\css_computed_border_left_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L223) | `uint8_t css_computed_border_left_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_border_left_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L452) | `uint8_t css_computed_border_left_style ( const css_computed_style * style )` |
| [`document\css\css_computed_border_left_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L175) | `uint8_t css_computed_border_left_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_border_right_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L215) | `uint8_t css_computed_border_right_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_border_right_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L446) | `uint8_t css_computed_border_right_style ( const css_computed_style * style )` |
| [`document\css\css_computed_border_right_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L167) | `uint8_t css_computed_border_right_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_border_spacing`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L126) | `uint8_t css_computed_border_spacing ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )` |
| [`document\css\css_computed_border_top_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L211) | `uint8_t css_computed_border_top_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_border_top_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L443) | `uint8_t css_computed_border_top_style ( const css_computed_style * style )` |
| [`document\css\css_computed_border_top_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L163) | `uint8_t css_computed_border_top_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_bottom`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L203) | `uint8_t css_computed_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_box_sizing`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L227) | `uint8_t css_computed_box_sizing ( const css_computed_style * style )` |
| [`document\css\css_computed_break_after`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L385) | `uint8_t css_computed_break_after ( const css_computed_style * style )` |
| [`document\css\css_computed_break_before`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L388) | `uint8_t css_computed_break_before ( const css_computed_style * style )` |
| [`document\css\css_computed_break_inside`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L391) | `uint8_t css_computed_break_inside ( const css_computed_style * style )` |
| [`document\css\css_computed_caption_side`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L268) | `uint8_t css_computed_caption_side ( const css_computed_style * style )` |
| [`document\css\css_computed_clear`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L330) | `uint8_t css_computed_clear ( const css_computed_style * style )` |
| [`document\css\css_computed_clip`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L147) | `uint8_t css_computed_clip ( const css_computed_style * style , css_computed_clip_rect * rect )` |
| [`document\css\css_computed_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L183) | `uint8_t css_computed_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_column_count`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L394) | `uint8_t css_computed_column_count ( const css_computed_style * style , int32_t * column_count )` |
| [`document\css\css_computed_column_fill`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L398) | `uint8_t css_computed_column_fill ( const css_computed_style * style )` |
| [`document\css\css_computed_column_gap`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L401) | `uint8_t css_computed_column_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_column_rule_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L405) | `uint8_t css_computed_column_rule_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_column_rule_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L409) | `uint8_t css_computed_column_rule_style ( const css_computed_style * style )` |
| [`document\css\css_computed_column_rule_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L412) | `uint8_t css_computed_column_rule_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_column_span`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L416) | `uint8_t css_computed_column_span ( const css_computed_style * style )` |
| [`document\css\css_computed_column_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L419) | `uint8_t css_computed_column_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_content`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L151) | `uint8_t css_computed_content ( const css_computed_style * style , const css_computed_content_item * * content )` |
| [`document\css\css_computed_counter_increment`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L135) | `uint8_t css_computed_counter_increment ( const css_computed_style * style , const css_computed_counter * * counters )` |
| [`document\css\css_computed_counter_reset`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L139) | `uint8_t css_computed_counter_reset ( const css_computed_style * style , const css_computed_counter * * counters )` |
| [`document\css\css_computed_cursor`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L143) | `uint8_t css_computed_cursor ( const css_computed_style * style , lwc_string * * * urls )` |
| [`document\css\css_computed_direction`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L271) | `uint8_t css_computed_direction ( const css_computed_style * style )` |
| [`document\css\css_computed_display`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L427) | `uint8_t css_computed_display ( const css_computed_style * style , bool root )` |
| [`document\css\css_computed_display_static`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L430) | `uint8_t css_computed_display_static ( const css_computed_style * style )` |
| [`document\css\css_computed_empty_cells`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L307) | `uint8_t css_computed_empty_cells ( const css_computed_style * style )` |
| [`document\css\css_computed_fill_opacity`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L362) | `uint8_t css_computed_fill_opacity ( const css_computed_style * style , css_fixed * fill_opacity )` |
| [`document\css\css_computed_flex_basis`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L505) | `uint8_t css_computed_flex_basis ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_flex_direction`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L510) | `uint8_t css_computed_flex_direction ( const css_computed_style * style )` |
| [`document\css\css_computed_flex_grow`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L513) | `uint8_t css_computed_flex_grow ( const css_computed_style * style , css_fixed * number )` |
| [`document\css\css_computed_flex_shrink`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L517) | `uint8_t css_computed_flex_shrink ( const css_computed_style * style , css_fixed * number )` |
| [`document\css\css_computed_flex_wrap`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L521) | `uint8_t css_computed_flex_wrap ( const css_computed_style * style )` |
| [`document\css\css_computed_float`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L310) | `uint8_t css_computed_float ( const css_computed_style * style )` |
| [`document\css\css_computed_font_family`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L439) | `uint8_t css_computed_font_family ( const css_computed_style * style , lwc_string * * * names )` |
| [`document\css\css_computed_font_size`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L159) | `uint8_t css_computed_font_size ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_font_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L316) | `uint8_t css_computed_font_style ( const css_computed_style * style )` |
| [`document\css\css_computed_font_variant`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L433) | `uint8_t css_computed_font_variant ( const css_computed_style * style )` |
| [`document\css\css_computed_font_weight`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L455) | `uint8_t css_computed_font_weight ( const css_computed_style * style )` |
| [`document\css\css_computed_format_list_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L104) | Format a value into a text string controled by a list style `css_error css_computed_format_list_style ( const css_computed_style * style , int value , char * buffer , size_t buffer_length , size_t * format_length )` |
| [`document\css\css_computed_height`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L230) | `uint8_t css_computed_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_justify_content`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L524) | `uint8_t css_computed_justify_content ( const css_computed_style * style )` |
| [`document\css\css_computed_left`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L207) | `uint8_t css_computed_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_letter_spacing`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L115) | `uint8_t css_computed_letter_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_line_height`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L234) | `uint8_t css_computed_line_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_list_style_image`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L187) | `uint8_t css_computed_list_style_image ( const css_computed_style * style , lwc_string * * url )` |
| [`document\css\css_computed_list_style_position`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L473) | `uint8_t css_computed_list_style_position ( const css_computed_style * style )` |
| [`document\css\css_computed_list_style_type`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L458) | `uint8_t css_computed_list_style_type ( const css_computed_style * style )` |
| [`document\css\css_computed_margin_bottom`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L254) | `uint8_t css_computed_margin_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_margin_left`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L258) | `uint8_t css_computed_margin_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_margin_right`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L250) | `uint8_t css_computed_margin_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_margin_top`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L246) | `uint8_t css_computed_margin_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_max_height`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L274) | `uint8_t css_computed_max_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_max_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L278) | `uint8_t css_computed_max_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_min_height`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L319) | `uint8_t css_computed_min_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_min_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L323) | `uint8_t css_computed_min_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_opacity`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L358) | `uint8_t css_computed_opacity ( const css_computed_style * style , css_fixed * opacity )` |
| [`document\css\css_computed_order`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L527) | `uint8_t css_computed_order ( const css_computed_style * style , int32_t * order )` |
| [`document\css\css_computed_orphans`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L488) | `uint8_t css_computed_orphans ( const css_computed_style * style , int32_t * orphans )` |
| [`document\css\css_computed_outline_color`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L119) | `uint8_t css_computed_outline_color ( const css_computed_style * style , css_color * color )` |
| [`document\css\css_computed_outline_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L461) | `uint8_t css_computed_outline_style ( const css_computed_style * style )` |
| [`document\css\css_computed_outline_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L122) | `uint8_t css_computed_outline_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_overflow_x`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L349) | `uint8_t css_computed_overflow_x ( const css_computed_style * style )` |
| [`document\css\css_computed_overflow_y`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L352) | `uint8_t css_computed_overflow_y ( const css_computed_style * style )` |
| [`document\css\css_computed_padding_bottom`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L341) | `uint8_t css_computed_padding_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_padding_left`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L345) | `uint8_t css_computed_padding_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_padding_right`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L337) | `uint8_t css_computed_padding_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_padding_top`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L333) | `uint8_t css_computed_padding_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_page_break_after`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L479) | `uint8_t css_computed_page_break_after ( const css_computed_style * style )` |
| [`document\css\css_computed_page_break_before`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L482) | `uint8_t css_computed_page_break_before ( const css_computed_style * style )` |
| [`document\css\css_computed_page_break_inside`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L485) | `uint8_t css_computed_page_break_inside ( const css_computed_style * style )` |
| [`document\css\css_computed_position`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L355) | `uint8_t css_computed_position ( const css_computed_style * style )` |
| [`document\css\css_computed_quotes`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L191) | `uint8_t css_computed_quotes ( const css_computed_style * style , lwc_string * * * quotes )` |
| [`document\css\css_computed_right`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L199) | `uint8_t css_computed_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_row_gap`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L423) | `uint8_t css_computed_row_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_stroke_opacity`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L366) | `uint8_t css_computed_stroke_opacity ( const css_computed_style * style , css_fixed * stroke_opacity )` |
| [`document\css\css_computed_style_compose`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L82) | `css_error css_computed_style_compose ( const css_computed_style * restrict parent , const css_computed_style * restrict child , const css_unit_ctx * unit_ctx , css_computed_style * * restrict result )` |
| [`document\css\css_computed_style_destroy`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L80) | `css_error css_computed_style_destroy ( css_computed_style * style )` |
| [`document\css\css_computed_table_layout`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L464) | `uint8_t css_computed_table_layout ( const css_computed_style * style )` |
| [`document\css\css_computed_text_align`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L476) | `uint8_t css_computed_text_align ( const css_computed_style * style )` |
| [`document\css\css_computed_text_decoration`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L436) | `uint8_t css_computed_text_decoration ( const css_computed_style * style )` |
| [`document\css\css_computed_text_indent`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L373) | `uint8_t css_computed_text_indent ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_text_transform`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L370) | `uint8_t css_computed_text_transform ( const css_computed_style * style )` |
| [`document\css\css_computed_top`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L195) | `uint8_t css_computed_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_unicode_bidi`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L467) | `uint8_t css_computed_unicode_bidi ( const css_computed_style * style )` |
| [`document\css\css_computed_vertical_align`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L155) | `uint8_t css_computed_vertical_align ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_visibility`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L470) | `uint8_t css_computed_visibility ( const css_computed_style * style )` |
| [`document\css\css_computed_white_space`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L377) | `uint8_t css_computed_white_space ( const css_computed_style * style )` |
| [`document\css\css_computed_widows`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L492) | `uint8_t css_computed_widows ( const css_computed_style * style , int32_t * widows )` |
| [`document\css\css_computed_width`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L304) | `uint8_t css_computed_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_width_px`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L298) | Get the width property value in device pixels. `uint8_t css_computed_width_px ( const css_computed_style * style , const css_unit_ctx * unit_ctx , int available_px , int * px_out )` |
| [`document\css\css_computed_word_spacing`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L131) | `uint8_t css_computed_word_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )` |
| [`document\css\css_computed_writing_mode`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L313) | `uint8_t css_computed_writing_mode ( const css_computed_style * style )` |
| [`document\css\css_computed_z_index`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L242) | `uint8_t css_computed_z_index ( const css_computed_style * style , int32_t * z_index )` |

#### `libcss/errors.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\css\css_error_to_string`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/errors.h#L33) | `const char * css_error_to_string ( css_error error )` |

#### `libcss/font_face.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\css\css_font_face_count_srcs`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L60) | `css_error css_font_face_count_srcs ( const css_font_face * font_face , uint32_t * count )` |
| [`document\css\css_font_face_font_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L72) | `uint8_t css_font_face_font_style ( const css_font_face * font_face )` |
| [`document\css\css_font_face_font_weight`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L73) | `uint8_t css_font_face_font_weight ( const css_font_face * font_face )` |
| [`document\css\css_font_face_get_font_family`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L56) | `css_error css_font_face_get_font_family ( const css_font_face * font_face , lwc_string * * font_family )` |
| [`document\css\css_font_face_get_src`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L62) | `css_error css_font_face_get_src ( const css_font_face * font_face , uint32_t index , const css_font_face_src * * src )` |
| [`document\css\css_font_face_src_format`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L70) | `css_font_face_format css_font_face_src_format ( const css_font_face_src * src )` |
| [`document\css\css_font_face_src_get_location`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L65) | `css_error css_font_face_src_get_location ( const css_font_face_src * src , lwc_string * * location )` |
| [`document\css\css_font_face_src_location_type`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/font_face.h#L68) | `css_font_face_location_type css_font_face_src_location_type ( const css_font_face_src * src )` |

#### `libcss/fpmath.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\css\css_add_fixed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/fpmath.h#L29) | `static inline css_fixed css_add_fixed ( const css_fixed x , const css_fixed y )` |
| [`document\css\css_divide_fixed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/fpmath.h#L55) | `static inline css_fixed css_divide_fixed ( const css_fixed x , const css_fixed y )` |
| [`document\css\css_float_to_fixed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/fpmath.h#L94) | `static inline css_fixed css_float_to_fixed ( const float a )` |
| [`document\css\css_int_to_fixed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/fpmath.h#L81) | `static inline css_fixed css_int_to_fixed ( const int a )` |
| [`document\css\css_multiply_fixed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/fpmath.h#L68) | `static inline css_fixed css_multiply_fixed ( const css_fixed x , const css_fixed y )` |
| [`document\css\css_round_fixed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/fpmath.h#L165) | Round a css\_fixed value to the nearest whole number. `static inline css_fixed css_round_fixed ( css_fixed value )` |
| [`document\css\css_subtract_fixed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/fpmath.h#L42) | `static inline css_fixed css_subtract_fixed ( const css_fixed x , const css_fixed y )` |

#### `libcss/select.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\css\css_libcss_node_data_handler`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L198) | Handle libcss\_node\_data on DOM changes/deletion. `css_error css_libcss_node_data_handler ( css_select_handler * handler , css_node_data_action action , void * pw , void * node , void * clone_node , void * libcss_node_data )` |
| [`document\css\css_select_ctx_append_sheet`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L205) | `css_error css_select_ctx_append_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , css_origin origin , const char * media )` |
| [`document\css\css_select_ctx_count_sheets`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L214) | `css_error css_select_ctx_count_sheets ( css_select_ctx * ctx , uint32_t * count )` |
| [`document\css\css_select_ctx_create`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L202) | `css_error css_select_ctx_create ( css_select_ctx * * result )` |
| [`document\css\css_select_ctx_destroy`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L203) | `css_error css_select_ctx_destroy ( css_select_ctx * ctx )` |
| [`document\css\css_select_ctx_get_sheet`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L215) | `css_error css_select_ctx_get_sheet ( css_select_ctx * ctx , uint32_t index , const css_stylesheet * * sheet )` |
| [`document\css\css_select_ctx_insert_sheet`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L208) | `css_error css_select_ctx_insert_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , uint32_t index , css_origin origin , const char * media )` |
| [`document\css\css_select_ctx_remove_sheet`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L211) | `css_error css_select_ctx_remove_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet )` |
| [`document\css\css_select_default_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L218) | `css_error css_select_default_style ( css_select_ctx * ctx , css_select_handler * handler , void * pw , css_computed_style * * style )` |
| [`document\css\css_select_font_faces`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L228) | `css_error css_select_font_faces ( css_select_ctx * ctx , const css_media * media , const css_unit_ctx * unit_ctx , lwc_string * font_family , css_select_font_faces_results * * result )` |
| [`document\css\css_select_font_faces_results_destroy`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L233) | `css_error css_select_font_faces_results_destroy ( css_select_font_faces_results * results )` |
| [`document\css\css_select_results_destroy`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L226) | `css_error css_select_results_destroy ( css_select_results * results )` |
| [`document\css\css_select_style`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/select.h#L221) | `css_error css_select_style ( css_select_ctx * ctx , void * node , const css_unit_ctx * unit_ctx , const css_media * media , const css_stylesheet * inline_style , css_select_handler * handler , void * pw , css_select_results * * result )` |

#### `libcss/stylesheet.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\css\css_stylesheet_append_data`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L142) | `css_error css_stylesheet_append_data ( css_stylesheet * sheet , const uint8_t * data , size_t len )` |
| [`document\css\css_stylesheet_create`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L138) | `css_error css_stylesheet_create ( const css_stylesheet_params * params , css_stylesheet * * stylesheet )` |
| [`document\css\css_stylesheet_data_done`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L144) | `css_error css_stylesheet_data_done ( css_stylesheet * sheet )` |
| [`document\css\css_stylesheet_destroy`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L140) | `css_error css_stylesheet_destroy ( css_stylesheet * sheet )` |
| [`document\css\css_stylesheet_get_disabled`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L158) | `css_error css_stylesheet_get_disabled ( css_stylesheet * sheet , bool * disabled )` |
| [`document\css\css_stylesheet_get_language_level`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L151) | `css_error css_stylesheet_get_language_level ( css_stylesheet * sheet , css_language_level * level )` |
| [`document\css\css_stylesheet_get_title`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L154) | `css_error css_stylesheet_get_title ( css_stylesheet * sheet , const char * * title )` |
| [`document\css\css_stylesheet_get_url`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L153) | `css_error css_stylesheet_get_url ( css_stylesheet * sheet , const char * * url )` |
| [`document\css\css_stylesheet_next_pending_import`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L146) | `css_error css_stylesheet_next_pending_import ( css_stylesheet * parent , lwc_string * * url )` |
| [`document\css\css_stylesheet_quirks_allowed`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L155) | `css_error css_stylesheet_quirks_allowed ( css_stylesheet * sheet , bool * allowed )` |
| [`document\css\css_stylesheet_register_import`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L148) | `css_error css_stylesheet_register_import ( css_stylesheet * parent , css_stylesheet * child )` |
| [`document\css\css_stylesheet_set_disabled`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L159) | `css_error css_stylesheet_set_disabled ( css_stylesheet * sheet , bool disabled )` |
| [`document\css\css_stylesheet_size`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L161) | `css_error css_stylesheet_size ( css_stylesheet * sheet , size_t * size )` |
| [`document\css\css_stylesheet_used_quirks`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/stylesheet.h#L156) | `css_error css_stylesheet_used_quirks ( css_stylesheet * sheet , bool * quirks )` |

#### `libcss/unit.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\css\css_unit_css2device_px`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/unit.h#L85) | Convert css pixels to physical pixels. `static inline css_fixed css_unit_css2device_px ( const css_fixed css_pixels , const css_fixed device_dpi )` |
| [`document\css\css_unit_device2css_px`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/unit.h#L99) | Convert device pixels to css pixels. `static inline css_fixed css_unit_device2css_px ( const css_fixed device_pixels , const css_fixed device_dpi )` |
| [`document\css\css_unit_font_size_len2pt`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/unit.h#L115) | Convert a length to points (pt). `css_fixed css_unit_font_size_len2pt ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )` |
| [`document\css\css_unit_len2css_px`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/unit.h#L130) | Convert a length to CSS pixels. `css_fixed css_unit_len2css_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )` |
| [`document\css\css_unit_len2device_px`](../../third_party/lmx_c99_compact/vendor/libcss/include/libcss/unit.h#L145) | Convert a length to device pixels. `css_fixed css_unit_len2device_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )` |

[Все группы операторов](../operators.ru.md)
