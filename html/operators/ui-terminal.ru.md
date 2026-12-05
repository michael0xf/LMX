# Терминал

[Все группы операторов](../operators.ru.md)

Группа: `ui\terminal`.

## Библиотеки

- [libvterm](#library-systems-libvterm)
- [isocline](#library-text-hash-extra-isocline)

<a id="library-systems-libvterm"></a>
## libvterm

Parser виртуального терминала обрабатывает байтовые последовательности без реального окна терминала.

[Справка библиотеки](../../docs/core_catalog/bindings/systems_libvterm.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/systems_libvterm.lm3) · [Каталог операций](../../docs/core_catalog/catalog/systems_libvterm.lmx)

### Пример

Передача трёх ASCII-байтов ABC новому виртуальному терминалу 2 × 4 и проверка обработки всех трёх байтов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_libvterm\capi_1c04d5e5b12cc7e6(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_vt` | A valid VTerm created with two rows and four columns, with its state obtained and hard-reset so the cursor begins at row zero, column zero. |
| `arg_bytes` | A readable buffer containing the bytes A, B, C. |
| `arg_len` | `3` — Input byte count. |

Условия примера:

- Any installed parser/state callbacks complete synchronously and consume their supplied text; this fixture can use the library's normal state layer.
- The fixture owns the VTerm and frees it with vterm\_free. The input buffer is borrowed only during the call.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/systems_libvterm.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\terminal\vterm_build`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L338) | `VTerm * vterm_build ( const struct VTermBuilder * builder )` |
| [`ui\terminal\vterm_check_version`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L323) | `void vterm_check_version ( int major , int minor )` |
| [`ui\terminal\vterm_color_indexed`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L199) | Construct a new VTermColor instance representing an indexed color with the given index. `static inline void vterm_color_indexed ( VTermColor * col , uint8_t idx )` |
| [`ui\terminal\vterm_color_is_equal`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L208) | `int vterm_color_is_equal ( const VTermColor * a , const VTermColor * b )` |
| [`ui\terminal\vterm_color_rgb`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L186) | Constructs a new VTermColor instance representing the given RGB values. `static inline void vterm_color_rgb ( VTermColor * col , uint8_t red , uint8_t green , uint8_t blue )` |
| [`ui\terminal\vterm_copy_cells`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L628) | `void vterm_copy_cells ( VTermRect dest , VTermRect src , void ( * copycell ) ( VTermPos dest , VTermPos src , void * user ) , void * user )` |
| [`ui\terminal\vterm_free`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L345) | `void vterm_free ( VTerm * vt )` |
| [`ui\terminal\vterm_get_attr_type`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L618) | `VTermValueType vterm_get_attr_type ( VTermAttr attr )` |
| [`ui\terminal\vterm_get_prop_type`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L619) | `VTermValueType vterm_get_prop_type ( VTermProp prop )` |
| [`ui\terminal\vterm_get_size`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L347) | `void vterm_get_size ( const VTerm * vt , int * rowsp , int * colsp )` |
| [`ui\terminal\vterm_get_utf8`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L350) | `int vterm_get_utf8 ( const VTerm * vt )` |
| [`ui\terminal\vterm_input_write`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L353) | `size_t vterm_input_write ( VTerm * vt , const char * bytes , size_t len )` |
| [`ui\terminal\vterm_keyboard_end_paste`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L372) | `void vterm_keyboard_end_paste ( VTerm * vt )` |
| [`ui\terminal\vterm_keyboard_key`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L369) | `void vterm_keyboard_key ( VTerm * vt , VTermKey key , VTermModifier mod )` |
| [`ui\terminal\vterm_keyboard_start_paste`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L371) | `void vterm_keyboard_start_paste ( VTerm * vt )` |
| [`ui\terminal\vterm_keyboard_unichar`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L368) | `void vterm_keyboard_unichar ( VTerm * vt , uint32_t c , VTermModifier mod )` |
| [`ui\terminal\vterm_mouse_button`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L375) | `void vterm_mouse_button ( VTerm * vt , int button , bool pressed , VTermModifier mod )` |
| [`ui\terminal\vterm_mouse_move`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L374) | `void vterm_mouse_move ( VTerm * vt , int row , int col , VTermModifier mod )` |
| [`ui\terminal\vterm_new`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L341) | `VTerm * vterm_new ( int rows , int cols )` |
| [`ui\terminal\vterm_new_with_allocator`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L343) | `VTerm * vterm_new_with_allocator ( int rows , int cols , VTermAllocatorFunctions * funcs , void * allocdata )` |
| [`ui\terminal\vterm_obtain_screen`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L546) | `VTermScreen * vterm_obtain_screen ( VTerm * vt )` |
| [`ui\terminal\vterm_obtain_state`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L457) | `VTermState * vterm_obtain_state ( VTerm * vt )` |
| [`ui\terminal\vterm_output_get_buffer_current`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L362) | `size_t vterm_output_get_buffer_current ( const VTerm * vt )` |
| [`ui\terminal\vterm_output_get_buffer_remaining`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L363) | `size_t vterm_output_get_buffer_remaining ( const VTerm * vt )` |
| [`ui\terminal\vterm_output_get_buffer_size`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L361) | `size_t vterm_output_get_buffer_size ( const VTerm * vt )` |
| [`ui\terminal\vterm_output_read`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L366) | `size_t vterm_output_read ( VTerm * vt , char * buffer , size_t len )` |
| [`ui\terminal\vterm_output_set_callback`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L357) | `void vterm_output_set_callback ( VTerm * vt , VTermOutputCallback * func , void * user )` |
| [`ui\terminal\vterm_parser_get_cbdata`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L416) | `void * vterm_parser_get_cbdata ( VTerm * vt )` |
| [`ui\terminal\vterm_parser_set_callbacks`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L415) | `void vterm_parser_set_callbacks ( VTerm * vt , const VTermParserCallbacks * callbacks , void * user )` |
| [`ui\terminal\vterm_parser_set_emit_nul`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L421) | `void vterm_parser_set_emit_nul ( VTerm * vt , bool emit )` |
| [`ui\terminal\vterm_pos_cmp`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L38) | `static inline int vterm_pos_cmp ( VTermPos a , VTermPos b )` |
| [`ui\terminal\vterm_rect_contains`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L51) | `static inline int vterm_rect_contains ( VTermRect r , VTermPos p )` |
| [`ui\terminal\vterm_rect_move`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L58) | `static inline void vterm_rect_move ( VTermRect * rect , int row_delta , int col_delta )` |
| [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L606) | Same as vterm\_state\_convert\_color\_to\_rgb(), but takes a \`screen\` instead of a \`state\` instance. `void vterm_screen_convert_color_to_rgb ( const VTermScreen * screen , VTermColor * col )` |
| [`ui\terminal\vterm_screen_enable_altscreen`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L559) | `void vterm_screen_enable_altscreen ( VTermScreen * screen , int altscreen )` |
| [`ui\terminal\vterm_screen_enable_reflow`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L554) | `void vterm_screen_enable_reflow ( VTermScreen * screen , bool reflow )` |
| [`ui\terminal\vterm_screen_flush_damage`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L570) | `void vterm_screen_flush_damage ( VTermScreen * screen )` |
| [`ui\terminal\vterm_screen_get_attrs_extent`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L596) | `int vterm_screen_get_attrs_extent ( const VTermScreen * screen , VTermRect * extent , VTermPos pos , VTermAttrMask attrs )` |
| [`ui\terminal\vterm_screen_get_cbdata`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L549) | `void * vterm_screen_get_cbdata ( VTermScreen * screen )` |
| [`ui\terminal\vterm_screen_get_cell`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L598) | `int vterm_screen_get_cell ( const VTermScreen * screen , VTermPos pos , VTermScreenCell * cell )` |
| [`ui\terminal\vterm_screen_get_chars`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L576) | `size_t vterm_screen_get_chars ( const VTermScreen * screen , uint32_t * chars , size_t len , const VTermRect rect )` |
| [`ui\terminal\vterm_screen_get_text`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L577) | `size_t vterm_screen_get_text ( const VTermScreen * screen , char * str , size_t len , const VTermRect rect )` |
| [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L552) | `void * vterm_screen_get_unrecognised_fbdata ( VTermScreen * screen )` |
| [`ui\terminal\vterm_screen_is_eol`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L600) | `int vterm_screen_is_eol ( const VTermScreen * screen , VTermPos pos )` |
| [`ui\terminal\vterm_screen_reset`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L573) | `void vterm_screen_reset ( VTermScreen * screen , int hard )` |
| [`ui\terminal\vterm_screen_set_callbacks`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L548) | `void vterm_screen_set_callbacks ( VTermScreen * screen , const VTermScreenCallbacks * callbacks , void * user )` |
| [`ui\terminal\vterm_screen_set_damage_merge`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L571) | `void vterm_screen_set_damage_merge ( VTermScreen * screen , VTermDamageSize size )` |
| [`ui\terminal\vterm_screen_set_default_colors`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L612) | Similar to vterm\_state\_set\_default\_colors(), but also resets colours in the screen buffer(s) `void vterm_screen_set_default_colors ( VTermScreen * screen , const VTermColor * default_fg , const VTermColor * default_bg )` |
| [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L551) | `void vterm_screen_set_unrecognised_fallbacks ( VTermScreen * screen , const VTermStateFallbacks * fallbacks , void * user )` |
| [`ui\terminal\vterm_scroll_rect`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L621) | `void vterm_scroll_rect ( VTermRect rect , int downward , int rightward , int ( * moverect ) ( VTermRect src , VTermRect dest , void * user ) , int ( * eraserect ) ( VTermRect rect , int selective , void * user ) , void * user )` |
| [`ui\terminal\vterm_set_size`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L348) | `void vterm_set_size ( VTerm * vt , int rows , int cols )` |
| [`ui\terminal\vterm_set_utf8`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L351) | `void vterm_set_utf8 ( VTerm * vt , int is_utf8 )` |
| [`ui\terminal\vterm_state_convert_color_to_rgb`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L488) | Makes sure that the given color \`col\` is indeed an RGB colour. `void vterm_state_convert_color_to_rgb ( const VTermState * state , VTermColor * col )` |
| [`ui\terminal\vterm_state_focus_in`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L474) | `void vterm_state_focus_in ( VTermState * state )` |
| [`ui\terminal\vterm_state_focus_out`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L475) | `void vterm_state_focus_out ( VTermState * state )` |
| [`ui\terminal\vterm_state_get_cbdata`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L460) | `void * vterm_state_get_cbdata ( VTermState * state )` |
| [`ui\terminal\vterm_state_get_cursorpos`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L466) | `void vterm_state_get_cursorpos ( const VTermState * state , VTermPos * cursorpos )` |
| [`ui\terminal\vterm_state_get_default_colors`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L467) | `void vterm_state_get_default_colors ( const VTermState * state , VTermColor * default_fg , VTermColor * default_bg )` |
| [`ui\terminal\vterm_state_get_lineinfo`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L476) | `const VTermLineInfo * vterm_state_get_lineinfo ( const VTermState * state , int row )` |
| [`ui\terminal\vterm_state_get_palette_color`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L468) | `void vterm_state_get_palette_color ( const VTermState * state , int index , VTermColor * col )` |
| [`ui\terminal\vterm_state_get_penattr`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L472) | `int vterm_state_get_penattr ( const VTermState * state , VTermAttr attr , VTermValue * val )` |
| [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L463) | `void * vterm_state_get_unrecognised_fbdata ( VTermState * state )` |
| [`ui\terminal\vterm_state_reset`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L465) | `void vterm_state_reset ( VTermState * state , int hard )` |
| [`ui\terminal\vterm_state_send_selection`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L493) | `void vterm_state_send_selection ( VTermState * state , VTermSelectionMask mask , VTermStringFragment frag )` |
| [`ui\terminal\vterm_state_set_bold_highbright`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L471) | `void vterm_state_set_bold_highbright ( VTermState * state , int bold_is_highbright )` |
| [`ui\terminal\vterm_state_set_callbacks`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L459) | `void vterm_state_set_callbacks ( VTermState * state , const VTermStateCallbacks * callbacks , void * user )` |
| [`ui\terminal\vterm_state_set_default_colors`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L469) | `void vterm_state_set_default_colors ( VTermState * state , const VTermColor * default_fg , const VTermColor * default_bg )` |
| [`ui\terminal\vterm_state_set_palette_color`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L470) | `void vterm_state_set_palette_color ( VTermState * state , int index , const VTermColor * col )` |
| [`ui\terminal\vterm_state_set_selection_callbacks`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L490) | `void vterm_state_set_selection_callbacks ( VTermState * state , const VTermSelectionCallbacks * callbacks , void * user , char * buffer , size_t buflen )` |
| [`ui\terminal\vterm_state_set_termprop`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L473) | `int vterm_state_set_termprop ( VTermState * state , VTermProp prop , VTermValue * val )` |
| [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../third_party/lmx_c99_compact/vendor/libvterm/include/vterm.h#L462) | `void vterm_state_set_unrecognised_fallbacks ( VTermState * state , const VTermStateFallbacks * fallbacks , void * user )` |

<a id="library-text-hash-extra-isocline"></a>
## isocline

Интерактивное редактирование строк и компактные предикаты символов для дополнения и синтаксической классификации.

[Справка библиотеки](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3) · [Каталог операций](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx)

### Пример

Распознавание однобайтового символа 7 как ASCII-цифры.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_isocline\capi_431c8368cb0a34c1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_s` | A readable one-byte character span beginning with ASCII 7. |
| `arg_len` | `1` — Byte length of the character span. |

Условия примера:

- The predicate expects exactly one byte for its ASCII digit class; it is not a general Unicode numeric-category query.
- The input is borrowed only for this call. No terminal initialization or line-read operation is needed.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\terminal\ic_add_completion`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L180) | `bool ic_add_completion ( ic_completion_env_t * cenv , const char * completion )` |
| [`ui\terminal\ic_add_completion_ex`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L189) | `bool ic_add_completion_ex ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help )` |
| [`ui\terminal\ic_add_completion_prim`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L436) | `bool ic_add_completion_prim ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help , long delete_before , long delete_after )` |
| [`ui\terminal\ic_add_completions`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L197) | `bool ic_add_completions ( ic_completion_env_t * cenv , const char * prefix , const char * * completions )` |
| [`ui\terminal\ic_async_stop`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L595) | `bool ic_async_stop ( void )` |
| [`ui\terminal\ic_char_is_digit`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L480) | `bool ic_char_is_digit ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_filename_letter`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L489) | `bool ic_char_is_filename_letter ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_hexdigit`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L483) | `bool ic_char_is_hexdigit ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_idletter`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L486) | `bool ic_char_is_idletter ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_letter`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L477) | `bool ic_char_is_letter ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_nonseparator`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L474) | `bool ic_char_is_nonseparator ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_nonwhite`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L466) | `bool ic_char_is_nonwhite ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_separator`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L471) | `bool ic_char_is_separator ( const char * s , long len )` |
| [`ui\terminal\ic_char_is_white`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L463) | `bool ic_char_is_white ( const char * s , long len )` |
| [`ui\terminal\ic_complete_filename`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L213) | `void ic_complete_filename ( ic_completion_env_t * cenv , const char * prefix , char dir_separator , const char * roots , const char * extensions )` |
| [`ui\terminal\ic_complete_qword`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L251) | `void ic_complete_qword ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )` |
| [`ui\terminal\ic_complete_qword_ex`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L262) | `void ic_complete_qword_ex ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t fun , ic_is_char_class_fun_t * is_word_char , char escape_char , const char * quote_chars )` |
| [`ui\terminal\ic_complete_word`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L231) | `void ic_complete_word ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )` |
| [`ui\terminal\ic_completion_arg`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L418) | `void * ic_completion_arg ( const ic_completion_env_t * cenv )` |
| [`ui\terminal\ic_completion_input`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L415) | `const char * ic_completion_input ( ic_completion_env_t * cenv , long * cursor )` |
| [`ui\terminal\ic_enable_auto_tab`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L353) | `bool ic_enable_auto_tab ( bool enable )` |
| [`ui\terminal\ic_enable_beep`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L340) | `bool ic_enable_beep ( bool enable )` |
| [`ui\terminal\ic_enable_brace_insertion`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L396) | `bool ic_enable_brace_insertion ( bool enable )` |
| [`ui\terminal\ic_enable_brace_matching`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L389) | `bool ic_enable_brace_matching ( bool enable )` |
| [`ui\terminal\ic_enable_color`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L344) | `bool ic_enable_color ( bool enable )` |
| [`ui\terminal\ic_enable_completion_preview`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L357) | `bool ic_enable_completion_preview ( bool enable )` |
| [`ui\terminal\ic_enable_highlight`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L380) | `bool ic_enable_highlight ( bool enable )` |
| [`ui\terminal\ic_enable_hint`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L372) | `bool ic_enable_hint ( bool enable )` |
| [`ui\terminal\ic_enable_history_duplicates`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L348) | `bool ic_enable_history_duplicates ( bool enable )` |
| [`ui\terminal\ic_enable_inline_help`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L367) | `bool ic_enable_inline_help ( bool enable )` |
| [`ui\terminal\ic_enable_multiline`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L335) | `bool ic_enable_multiline ( bool enable )` |
| [`ui\terminal\ic_enable_multiline_indent`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L362) | `bool ic_enable_multiline_indent ( bool enable )` |
| [`ui\terminal\ic_free`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L613) | `void ic_free ( void * p )` |
| [`ui\terminal\ic_get_continuation_prompt_marker`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L331) | `const char * ic_get_continuation_prompt_marker ( void )` |
| [`ui\terminal\ic_get_prompt_marker`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L328) | `const char * ic_get_prompt_marker ( void )` |
| [`ui\terminal\ic_has_completions`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L421) | `bool ic_has_completions ( const ic_completion_env_t * cenv )` |
| [`ui\terminal\ic_highlight`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L284) | `void ic_highlight ( ic_highlight_env_t * henv , long pos , long count , const char * style )` |
| [`ui\terminal\ic_highlight_formatted`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L294) | `void ic_highlight_formatted ( ic_highlight_env_t * henv , const char * input , const char * formatted )` |
| [`ui\terminal\ic_history_add`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L141) | `void ic_history_add ( const char * entry )` |
| [`ui\terminal\ic_history_clear`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L138) | `void ic_history_clear ( void )` |
| [`ui\terminal\ic_history_remove_last`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L135) | `void ic_history_remove_last ( void )` |
| [`ui\terminal\ic_init_custom_alloc`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L610) | `void ic_init_custom_alloc ( ic_malloc_fun_t * _malloc , ic_realloc_fun_t * _realloc , ic_free_fun_t * _free )` |
| [`ui\terminal\ic_is_token`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L493) | `long ic_is_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char )` |
| [`ui\terminal\ic_istarts_with`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L459) | `bool ic_istarts_with ( const char * s , const char * prefix )` |
| [`ui\terminal\ic_malloc`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L616) | `void * ic_malloc ( size_t sz )` |
| [`ui\terminal\ic_match_any_token`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L506) | `long ic_match_any_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * * tokens )` |
| [`ui\terminal\ic_match_token`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L499) | `long ic_match_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * token )` |
| [`ui\terminal\ic_next_char`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L453) | `long ic_next_char ( const char * s , long pos )` |
| [`ui\terminal\ic_prev_char`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L449) | `long ic_prev_char ( const char * s , long pos )` |
| [`ui\terminal\ic_print`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L92) | `void ic_print ( const char * s )` |
| [`ui\terminal\ic_printf`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L100) | `void ic_printf ( const char * fmt , ... )` |
| [`ui\terminal\ic_println`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L96) | `void ic_println ( const char * s )` |
| [`ui\terminal\ic_readline`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L64) | Read input from the user using rich editing abilities. `char * ic_readline ( const char * prompt_text )` |
| [`ui\terminal\ic_readline_ex`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L309) | `char * ic_readline_ex ( const char * prompt_text , ic_completer_fun_t * completer , void * completer_arg , ic_highlight_fun_t * highlighter , void * highlighter_arg )` |
| [`ui\terminal\ic_set_default_completer`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L172) | Set the default completion handler. `void ic_set_default_completer ( ic_completer_fun_t * completer , void * arg )` |
| [`ui\terminal\ic_set_default_highlighter`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L281) | `void ic_set_default_highlighter ( ic_highlight_fun_t * highlighter , void * arg )` |
| [`ui\terminal\ic_set_hint_delay`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L375) | `long ic_set_hint_delay ( long delay_ms )` |
| [`ui\terminal\ic_set_history`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L131) | `void ic_set_history ( const char * fname , long max_entries )` |
| [`ui\terminal\ic_set_insertion_braces`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L400) | `void ic_set_insertion_braces ( const char * brace_pairs )` |
| [`ui\terminal\ic_set_matching_braces`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L393) | `void ic_set_matching_braces ( const char * brace_pairs )` |
| [`ui\terminal\ic_set_prompt_marker`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L325) | `void ic_set_prompt_marker ( const char * prompt_marker , const char * continuation_prompt_marker )` |
| [`ui\terminal\ic_set_tty_esc_delay`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L386) | `void ic_set_tty_esc_delay ( long initial_delay_ms , long followup_delay_ms )` |
| [`ui\terminal\ic_starts_with`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L456) | `bool ic_starts_with ( const char * s , const char * prefix )` |
| [`ui\terminal\ic_stop_completing`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L424) | `bool ic_stop_completing ( const ic_completion_env_t * cenv )` |
| [`ui\terminal\ic_strdup`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L619) | `const char * ic_strdup ( const char * s )` |
| [`ui\terminal\ic_style_close`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L117) | `void ic_style_close ( void )` |
| [`ui\terminal\ic_style_def`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L111) | Define or redefine a style. `void ic_style_def ( const char * style_name , const char * fmt )` |
| [`ui\terminal\ic_style_open`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L114) | `void ic_style_open ( const char * fmt )` |
| [`ui\terminal\ic_term_bold`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L549) | `void ic_term_bold ( bool enable )` |
| [`ui\terminal\ic_term_color_ansi`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L562) | `void ic_term_color_ansi ( bool foreground , int color )` |
| [`ui\terminal\ic_term_color_rgb`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L566) | `void ic_term_color_rgb ( bool foreground , uint32_t color )` |
| [`ui\terminal\ic_term_done`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L525) | `void ic_term_done ( void )` |
| [`ui\terminal\ic_term_flush`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L529) | `void ic_term_flush ( void )` |
| [`ui\terminal\ic_term_get_color_bits`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L580) | `int ic_term_get_color_bits ( void )` |
| [`ui\terminal\ic_term_init`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L522) | `void ic_term_init ( void )` |
| [`ui\terminal\ic_term_italic`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L555) | `void ic_term_italic ( bool enable )` |
| [`ui\terminal\ic_term_reset`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L569) | `void ic_term_reset ( void )` |
| [`ui\terminal\ic_term_reverse`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L558) | `void ic_term_reverse ( bool enable )` |
| [`ui\terminal\ic_term_style`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L546) | `void ic_term_style ( const char * style )` |
| [`ui\terminal\ic_term_underline`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L552) | `void ic_term_underline ( bool enable )` |
| [`ui\terminal\ic_term_vwritef`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L543) | `void ic_term_vwritef ( const char * fmt , va_list args )` |
| [`ui\terminal\ic_term_write`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L532) | `void ic_term_write ( const char * s )` |
| [`ui\terminal\ic_term_writef`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L540) | `void ic_term_writef ( const char * fmt , ... )` |
| [`ui\terminal\ic_term_writeln`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L536) | `void ic_term_writeln ( const char * s )` |
| [`ui\terminal\ic_vprintf`](../../third_party/lmx_c99_compact/vendor/isocline/include/isocline.h#L104) | `void ic_vprintf ( const char * fmt , va_list args )` |

[Все группы операторов](../operators.ru.md)
