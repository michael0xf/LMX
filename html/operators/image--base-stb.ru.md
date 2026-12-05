# stb

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-base-stb"></a>
## stb

Утилиты для изображений, текста, геометрии и вспомогательных задач с отдельными макросами реализации. Адаптер следует правилам реализации и владения своего заголовка.

[Справка библиотеки](../../docs/core_catalog/bindings/base_stb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_stb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_stb.lmx)

### Пример

Евклидово целочисленное деление с неотрицательным остатком.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_stb\capi_6da1feb467611d74(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `value_to_be_divided` | `-7` — Signed dividend. |
| `value_to_divide_by` | `3` — Nonzero positive divisor. |

В проверке примера ожидается: `-3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_stb.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `stb/stb_c_lexer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stb_c_lexer_get_location`](../../third_party/lmx_c99_compact/vendor/stb/stb_c_lexer.h#L172) | `extern void stb_c_lexer_get_location ( const stb_lexer * lexer , const char * where , stb_lex_location * loc )` |
| [`image\stb_c_lexer_get_token`](../../third_party/lmx_c99_compact/vendor/stb/stb_c_lexer.h#L163) | `extern int stb_c_lexer_get_token ( stb_lexer * lexer )` |
| [`image\stb_c_lexer_init`](../../third_party/lmx_c99_compact/vendor/stb/stb_c_lexer.h#L150) | `extern void stb_c_lexer_init ( stb_lexer * lexer , const char * input_stream , const char * input_stream_end , char * string_store , int store_length )` |

#### `stb/stb_connected_components.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbcc_get_unique_id`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L135) | `extern unsigned int stbcc_get_unique_id ( stbcc_grid * g , int x , int y )` |
| [`image\stbcc_grid_sizeof`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L101) | `extern size_t stbcc_grid_sizeof ( void )` |
| [`image\stbcc_init_grid`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L104) | `extern void stbcc_init_grid ( stbcc_grid * g , unsigned char * map , int w , int h )` |
| [`image\stbcc_query_grid_node_connection`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L117) | `extern int stbcc_query_grid_node_connection ( stbcc_grid * g , int x1 , int y1 , int x2 , int y2 )` |
| [`image\stbcc_query_grid_open`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L131) | `extern int stbcc_query_grid_open ( stbcc_grid * g , int x , int y )` |
| [`image\stbcc_update_batch_begin`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L127) | `extern void stbcc_update_batch_begin ( stbcc_grid * g )` |
| [`image\stbcc_update_batch_end`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L128) | `extern void stbcc_update_batch_end ( stbcc_grid * g )` |
| [`image\stbcc_update_grid`](../../third_party/lmx_c99_compact/vendor/stb/stb_connected_components.h#L114) | `extern void stbcc_update_grid ( stbcc_grid * g , int x , int y , int solid )` |

#### `stb/stb_divide.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stb_div_eucl`](../../third_party/lmx_c99_compact/vendor/stb/stb_divide.h#L83) | `extern int stb_div_eucl ( int value_to_be_divided , int value_to_divide_by )` |
| [`image\stb_div_floor`](../../third_party/lmx_c99_compact/vendor/stb/stb_divide.h#L82) | `extern int stb_div_floor ( int value_to_be_divided , int value_to_divide_by )` |
| [`image\stb_div_trunc`](../../third_party/lmx_c99_compact/vendor/stb/stb_divide.h#L81) | `extern int stb_div_trunc ( int value_to_be_divided , int value_to_divide_by )` |
| [`image\stb_mod_eucl`](../../third_party/lmx_c99_compact/vendor/stb/stb_divide.h#L86) | `extern int stb_mod_eucl ( int value_to_be_divided , int value_to_divide_by )` |
| [`image\stb_mod_floor`](../../third_party/lmx_c99_compact/vendor/stb/stb_divide.h#L85) | `extern int stb_mod_floor ( int value_to_be_divided , int value_to_divide_by )` |
| [`image\stb_mod_trunc`](../../third_party/lmx_c99_compact/vendor/stb/stb_divide.h#L84) | `extern int stb_mod_trunc ( int value_to_be_divided , int value_to_divide_by )` |

#### `stb/stb_ds.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\strkey`](../../third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L1672) | `char * strkey ( int n )` |

#### `stb/stb_dxt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stb_compress_bc4_block`](../../third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L60) | `STBDDEF void stb_compress_bc4_block ( unsigned char * dest , const unsigned char * src_r_one_byte_per_pixel )` |
| [`image\stb_compress_bc5_block`](../../third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L61) | `STBDDEF void stb_compress_bc5_block ( unsigned char * dest , const unsigned char * src_rg_two_byte_per_pixel )` |
| [`image\stb_compress_dxt_block`](../../third_party/lmx_c99_compact/vendor/stb/stb_dxt.h#L59) | `STBDDEF void stb_compress_dxt_block ( unsigned char * dest , const unsigned char * src_rgba_four_bytes_per_pixel , int alpha , int mode )` |

#### `stb/stb_herringbone_wang_tile.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbhw_build_tileset_from_image`](../../third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L183) | `STBHW_EXTERN int stbhw_build_tileset_from_image ( stbhw_tileset * ts , unsigned char * pixels , int stride_in_bytes , int w , int h )` |
| [`image\stbhw_free_tileset`](../../third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L187) | `STBHW_EXTERN void stbhw_free_tileset ( stbhw_tileset * ts )` |
| [`image\stbhw_generate_image`](../../third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L193) | `STBHW_EXTERN int stbhw_generate_image ( stbhw_tileset * ts , int * * weighting , unsigned char * pixels , int stride_in_bytes , int w , int h )` |
| [`image\stbhw_get_last_error`](../../third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L177) | `STBHW_EXTERN const char * stbhw_get_last_error ( void )` |
| [`image\stbhw_get_template_size`](../../third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L248) | `STBHW_EXTERN void stbhw_get_template_size ( stbhw_config * c , int * w , int * h )` |
| [`image\stbhw_make_template`](../../third_party/lmx_c99_compact/vendor/stb/stb_herringbone_wang_tile.h#L251) | `STBHW_EXTERN int stbhw_make_template ( stbhw_config * c , unsigned char * data , int w , int h , int stride_in_bytes )` |

#### `stb/stb_hexwave.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\hexwave_change`](../../third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L249) | `STB_HEXWAVE_DEF void hexwave_change ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )` |
| [`image\hexwave_create`](../../third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L241) | `STB_HEXWAVE_DEF void hexwave_create ( HexWave * hex , int reflect , float peak_time , float half_height , float zero_wait )` |
| [`image\hexwave_generate_samples`](../../third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L252) | `STB_HEXWAVE_DEF void hexwave_generate_samples ( float * output , int num_samples , HexWave * hex , float freq )` |
| [`image\hexwave_init`](../../third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L228) | `STB_HEXWAVE_DEF void hexwave_init ( int width , int oversample , float * user_buffer )` |
| [`image\hexwave_shutdown`](../../third_party/lmx_c99_compact/vendor/stb/stb_hexwave.h#L238) | `STB_HEXWAVE_DEF void hexwave_shutdown ( float * user_buffer )` |

#### `stb/stb_image.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbi_convert_iphone_png_to_rgb`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L579) | `STBIDEF void stbi_convert_iphone_png_to_rgb ( int flag_true_if_should_convert )` |
| [`image\stbi_convert_iphone_png_to_rgb_thread`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L588) | `STBIDEF void stbi_convert_iphone_png_to_rgb_thread ( int flag_true_if_should_convert )` |
| [`image\stbi_convert_wchar_to_utf8`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L479) | `STBIDEF int stbi_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )` |
| [`image\stbi_failure_reason`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L530) | `STBIDEF const char * stbi_failure_reason ( void )` |
| [`image\stbi_hdr_to_ldr_gamma`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L510) | `STBIDEF void stbi_hdr_to_ldr_gamma ( float gamma )` |
| [`image\stbi_hdr_to_ldr_scale`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L511) | `STBIDEF void stbi_hdr_to_ldr_scale ( float scale )` |
| [`image\stbi_image_free`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L533) | `STBIDEF void stbi_image_free ( void * retval_from_stbi_load )` |
| [`image\stbi_info`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L564) | `STBIDEF int stbi_info ( char const * filename , int * x , int * y , int * comp )` |
| [`image\stbi_info2`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L553) | `STBIDEF stbi_info_res stbi_info2 ( char const * filename )` |
| [`image\stbi_info2_from_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L550) | `STBIDEF stbi_info_res stbi_info2_from_callbacks ( stbi_io_callbacks const * clbk , void * user )` |
| [`image\stbi_info2_from_file`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L554) | `STBIDEF stbi_info_res stbi_info2_from_file ( FILE * f )` |
| [`image\stbi_info2_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L549) | `STBIDEF stbi_info_res stbi_info2_from_memory ( stbi_uc const * buffer , int len )` |
| [`image\stbi_info_from_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L559) | `STBIDEF int stbi_info_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * comp )` |
| [`image\stbi_info_from_file`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L565) | `STBIDEF int stbi_info_from_file ( FILE * f , int * x , int * y , int * comp )` |
| [`image\stbi_info_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L558) | `STBIDEF int stbi_info_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * comp )` |
| [`image\stbi_is_16_bit`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L566) | `STBIDEF int stbi_is_16_bit ( char const * filename )` |
| [`image\stbi_is_16_bit_from_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L561) | `STBIDEF int stbi_is_16_bit_from_callbacks ( stbi_io_callbacks const * clbk , void * user )` |
| [`image\stbi_is_16_bit_from_file`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L567) | `STBIDEF int stbi_is_16_bit_from_file ( FILE * f )` |
| [`image\stbi_is_16_bit_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L560) | `STBIDEF int stbi_is_16_bit_from_memory ( stbi_uc const * buffer , int len )` |
| [`image\stbi_is_hdr`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L523) | `STBIDEF int stbi_is_hdr ( char const * filename )` |
| [`image\stbi_is_hdr_from_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L520) | `STBIDEF int stbi_is_hdr_from_callbacks ( stbi_io_callbacks const * clbk , void * user )` |
| [`image\stbi_is_hdr_from_file`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L524) | `STBIDEF int stbi_is_hdr_from_file ( FILE * f )` |
| [`image\stbi_is_hdr_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L521) | `STBIDEF int stbi_is_hdr_from_memory ( stbi_uc const * buffer , int len )` |
| [`image\stbi_ldr_to_hdr_gamma`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L515) | `STBIDEF void stbi_ldr_to_hdr_gamma ( float gamma )` |
| [`image\stbi_ldr_to_hdr_scale`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L516) | `STBIDEF void stbi_ldr_to_hdr_scale ( float scale )` |
| [`image\stbi_load`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L469) | `STBIDEF stbi_uc * stbi_load ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_16`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L491) | `STBIDEF stbi_us * stbi_load_16 ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_16_from_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L488) | `STBIDEF stbi_us * stbi_load_16_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_16_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L487) | `STBIDEF stbi_us * stbi_load_16_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_from_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L466) | `STBIDEF stbi_uc * stbi_load_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_from_file`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L470) | `STBIDEF stbi_uc * stbi_load_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_from_file_16`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L492) | `STBIDEF stbi_us * stbi_load_from_file_16 ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L465) | `STBIDEF stbi_uc * stbi_load_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_load_gif_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L475) | `STBIDEF stbi_uc * stbi_load_gif_from_memory ( stbi_uc const * buffer , int len , int * * delays , int * x , int * y , int * z , int * comp , int req_comp )` |
| [`image\stbi_loadf`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L504) | `STBIDEF float * stbi_loadf ( char const * filename , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_loadf_from_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L501) | `STBIDEF float * stbi_loadf_from_callbacks ( stbi_io_callbacks const * clbk , void * user , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_loadf_from_file`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L505) | `STBIDEF float * stbi_loadf_from_file ( FILE * f , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_loadf_from_memory`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L500) | `STBIDEF float * stbi_loadf_from_memory ( stbi_uc const * buffer , int len , int * x , int * y , int * channels_in_file , int desired_channels )` |
| [`image\stbi_set_flip_vertically_on_load`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L582) | `STBIDEF void stbi_set_flip_vertically_on_load ( int flag_true_if_should_flip )` |
| [`image\stbi_set_flip_vertically_on_load_thread`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L589) | `STBIDEF void stbi_set_flip_vertically_on_load_thread ( int flag_true_if_should_flip )` |
| [`image\stbi_set_unpremultiply_on_load`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L575) | `STBIDEF void stbi_set_unpremultiply_on_load ( int flag_true_if_should_unpremultiply )` |
| [`image\stbi_set_unpremultiply_on_load_thread`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L587) | `STBIDEF void stbi_set_unpremultiply_on_load_thread ( int flag_true_if_should_unpremultiply )` |
| [`image\stbi_zlib_decode_buffer`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L596) | `STBIDEF int stbi_zlib_decode_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )` |
| [`image\stbi_zlib_decode_malloc`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L595) | `STBIDEF char * stbi_zlib_decode_malloc ( const char * buffer , int len , int * outlen )` |
| [`image\stbi_zlib_decode_malloc_guesssize`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L593) | `STBIDEF char * stbi_zlib_decode_malloc_guesssize ( const char * buffer , int len , int initial_size , int * outlen )` |
| [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L594) | `STBIDEF char * stbi_zlib_decode_malloc_guesssize_headerflag ( const char * buffer , int len , int initial_size , int * outlen , int parse_header )` |
| [`image\stbi_zlib_decode_noheader_buffer`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L599) | `STBIDEF int stbi_zlib_decode_noheader_buffer ( char * obuffer , int olen , const char * ibuffer , int ilen )` |
| [`image\stbi_zlib_decode_noheader_malloc`](../../third_party/lmx_c99_compact/vendor/stb/stb_image.h#L598) | `STBIDEF char * stbi_zlib_decode_noheader_malloc ( const char * buffer , int len , int * outlen )` |

#### `stb/stb_image_resize2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbir_build_samplers`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L757) | `STBIRDEF int stbir_build_samplers ( STBIR_RESIZE * resize )` |
| [`image\stbir_build_samplers_with_splits`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L781) | `STBIRDEF int stbir_build_samplers_with_splits ( STBIR_RESIZE * resize , int try_splits )` |
| [`image\stbir_free_samplers`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L760) | `STBIRDEF void stbir_free_samplers ( STBIR_RESIZE * resize )` |
| [`image\stbir_resize`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L602) | `STBIRDEF void * stbir_resize ( const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type , stbir_edge edge , stbir_filter filter )` |
| [`image\stbir_resize_build_profile_info`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L876) | `STBIRDEF void stbir_resize_build_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )` |
| [`image\stbir_resize_extended`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L765) | `STBIRDEF int stbir_resize_extended ( STBIR_RESIZE * resize )` |
| [`image\stbir_resize_extended_profile_info`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L879) | `STBIRDEF void stbir_resize_extended_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize )` |
| [`image\stbir_resize_extended_split`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L794) | `STBIRDEF int stbir_resize_extended_split ( STBIR_RESIZE * resize , int split_start , int split_count )` |
| [`image\stbir_resize_float_linear`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L549) | `STBIRDEF float * stbir_resize_float_linear ( const float * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , float * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )` |
| [`image\stbir_resize_init`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L688) | `STBIRDEF void stbir_resize_init ( STBIR_RESIZE * resize , const void * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , void * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_layout , stbir_datatype data_type )` |
| [`image\stbir_resize_split_profile_info`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L882) | `STBIRDEF void stbir_resize_split_profile_info ( STBIR_PROFILE_INFO * out_info , STBIR_RESIZE const * resize , int split_start , int split_num )` |
| [`image\stbir_resize_uint8_linear`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L545) | `STBIRDEF unsigned char * stbir_resize_uint8_linear ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )` |
| [`image\stbir_resize_uint8_srgb`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L541) | `STBIRDEF unsigned char * stbir_resize_uint8_srgb ( const unsigned char * input_pixels , int input_w , int input_h , stbir_int64 input_stride_in_bytes , unsigned char * output_pixels , int output_w , int output_h , stbir_int64 output_stride_in_bytes , stbir_pixel_layout pixel_type )` |
| [`image\stbir_set_buffer_ptrs`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L700) | `STBIRDEF void stbir_set_buffer_ptrs ( STBIR_RESIZE * resize , const void * input_pixels , stbir_int64 input_stride_in_bytes , void * output_pixels , stbir_int64 output_stride_in_bytes )` |
| [`image\stbir_set_datatypes`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L697) | `STBIRDEF void stbir_set_datatypes ( STBIR_RESIZE * resize , stbir_datatype input_type , stbir_datatype output_type )` |
| [`image\stbir_set_edgemodes`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L710) | `STBIRDEF int stbir_set_edgemodes ( STBIR_RESIZE * resize , stbir_edge horizontal_edge , stbir_edge vertical_edge )` |
| [`image\stbir_set_filter_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L735) | `STBIRDEF int stbir_set_filter_callbacks ( STBIR_RESIZE * resize , stbir__kernel_callback * horizontal_filter , stbir__support_callback * horizontal_support , stbir__kernel_callback * vertical_filter , stbir__support_callback * vertical_support )` |
| [`image\stbir_set_filter_callbacks_new`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L732) | `STBIRDEF int stbir_set_filter_callbacks_new ( STBIR_RESIZE * resize , stbir__kernel_callback_new * horizontal_filter , stbir__support_callback_new * horizontal_support , stbir__radius_callback_new * horizontal_radius , stbir__kernel_callback_new * vertical_filter , stbir__support_callback_new * vertical_support , stbir__radius_callback_new * vertical_radius )` |
| [`image\stbir_set_filters`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L712) | `STBIRDEF int stbir_set_filters ( STBIR_RESIZE * resize , stbir_filter horizontal_filter , stbir_filter vertical_filter )` |
| [`image\stbir_set_input_subrect`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L738) | `STBIRDEF int stbir_set_input_subrect ( STBIR_RESIZE * resize , stbir_real s0 , stbir_real t0 , stbir_real s1 , stbir_real t1 )` |
| [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L745) | `STBIRDEF int stbir_set_non_pm_alpha_speed_over_quality ( STBIR_RESIZE * resize , int non_pma_alpha_speed_over_quality )` |
| [`image\stbir_set_output_pixel_subrect`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L739) | `STBIRDEF int stbir_set_output_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )` |
| [`image\stbir_set_pixel_callbacks`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L698) | `STBIRDEF void stbir_set_pixel_callbacks ( STBIR_RESIZE * resize , stbir_input_callback * input_cb , stbir_output_callback * output_cb )` |
| [`image\stbir_set_pixel_layouts`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L709) | `STBIRDEF int stbir_set_pixel_layouts ( STBIR_RESIZE * resize , stbir_pixel_layout input_pixel_layout , stbir_pixel_layout output_pixel_layout )` |
| [`image\stbir_set_pixel_subrect`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L737) | `STBIRDEF int stbir_set_pixel_subrect ( STBIR_RESIZE * resize , int subx , int suby , int subw , int subh )` |
| [`image\stbir_set_user_data`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L699) | `STBIRDEF void stbir_set_user_data ( STBIR_RESIZE * resize , void * user_data )` |

#### `stb/stb_image_write.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbi_flip_vertically_on_write`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L227) | `STBIWDEF void stbi_flip_vertically_on_write ( int flip_boolean )` |
| [`image\stbi_write_bmp`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L199) | `STBIWDEF int stbi_write_bmp ( char const * filename , int w , int h , int comp , const void * data )` |
| [`image\stbi_write_bmp_strided`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L204) | `STBIWDEF int stbi_write_bmp_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_bmp_strided_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L222) | `STBIWDEF int stbi_write_bmp_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_bmp_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L217) | `STBIWDEF int stbi_write_bmp_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )` |
| [`image\stbi_write_hdr`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L201) | `STBIWDEF int stbi_write_hdr ( char const * filename , int w , int h , int comp , const float * data )` |
| [`image\stbi_write_hdr_strided`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L206) | `STBIWDEF int stbi_write_hdr_strided ( char const * filename , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_hdr_strided_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L224) | `STBIWDEF int stbi_write_hdr_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_hdr_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L219) | `STBIWDEF int stbi_write_hdr_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const float * data )` |
| [`image\stbi_write_jpg`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L202) | `STBIWDEF int stbi_write_jpg ( char const * filename , int x , int y , int comp , const void * data , int quality )` |
| [`image\stbi_write_jpg_strided`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L207) | `STBIWDEF int stbi_write_jpg_strided ( char const * filename , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )` |
| [`image\stbi_write_jpg_strided_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L225) | `STBIWDEF int stbi_write_jpg_strided_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , ptrdiff_t stride_in_bytes , int quality )` |
| [`image\stbi_write_jpg_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L220) | `STBIWDEF int stbi_write_jpg_to_func ( stbi_write_func * func , void * context , int x , int y , int comp , const void * data , int quality )` |
| [`image\stbi_write_png`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L198) | `STBIWDEF int stbi_write_png ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_png_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L216) | `STBIWDEF int stbi_write_png_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_tga`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L200) | `STBIWDEF int stbi_write_tga ( char const * filename , int w , int h , int comp , const void * data )` |
| [`image\stbi_write_tga_strided`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L205) | `STBIWDEF int stbi_write_tga_strided ( char const * filename , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_tga_strided_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L223) | `STBIWDEF int stbi_write_tga_strided_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data , ptrdiff_t stride_in_bytes )` |
| [`image\stbi_write_tga_to_func`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L218) | `STBIWDEF int stbi_write_tga_to_func ( stbi_write_func * func , void * context , int w , int h , int comp , const void * data )` |
| [`image\stbiw_convert_wchar_to_utf8`](../../third_party/lmx_c99_compact/vendor/stb/stb_image_write.h#L210) | `STBIWDEF int stbiw_convert_wchar_to_utf8 ( char * buffer , size_t bufferlen , const wchar_t * input )` |

#### `stb/stb_include.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stb_include_file`](../../third_party/lmx_c99_compact/vendor/stb/stb_include.h#L78) | `char * stb_include_file ( const char * filename , const char * inject , const char * path_to_includes , char error [ 256 ] )` |
| [`image\stb_include_free`](../../third_party/lmx_c99_compact/vendor/stb/stb_include.h#L81) | `void stb_include_free ( char * p )` |
| [`image\stb_include_string`](../../third_party/lmx_c99_compact/vendor/stb/stb_include.h#L71) | `char * stb_include_string ( const char * str , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )` |
| [`image\stb_include_strings`](../../third_party/lmx_c99_compact/vendor/stb/stb_include.h#L74) | `char * stb_include_strings ( const char * * strs , int count , const char * inject , const char * path_to_includes , const char * filename_for_line_directive , char error [ 256 ] )` |

#### `stb/stb_leakcheck.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stb_leakcheck_calloc`](../../third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L158) | `extern void * stb_leakcheck_calloc ( size_t nelem , size_t sz , const char * file , int line )` |
| [`image\stb_leakcheck_dumpmem`](../../third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L161) | `extern void stb_leakcheck_dumpmem ( void )` |
| [`image\stb_leakcheck_free`](../../third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L160) | `extern void stb_leakcheck_free ( void * ptr )` |
| [`image\stb_leakcheck_malloc`](../../third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L157) | `extern void * stb_leakcheck_malloc ( size_t sz , const char * file , int line )` |
| [`image\stb_leakcheck_realloc`](../../third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L159) | `extern void * stb_leakcheck_realloc ( void * ptr , size_t sz , const char * file , int line )` |

#### `stb/stb_rect_pack.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbrp_init_target`](../../third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L131) | `STBRP_DEF void stbrp_init_target ( stbrp_context * context , int width , int height , stbrp_node * nodes , int num_nodes )` |
| [`image\stbrp_pack_rects`](../../third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L91) | `STBRP_DEF int stbrp_pack_rects ( stbrp_context * context , stbrp_rect * rects , int num_rects )` |
| [`image\stbrp_setup_allow_out_of_mem`](../../third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L152) | `STBRP_DEF void stbrp_setup_allow_out_of_mem ( stbrp_context * context , int allow_out_of_mem )` |
| [`image\stbrp_setup_heuristic`](../../third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L158) | `STBRP_DEF void stbrp_setup_heuristic ( stbrp_context * context , int heuristic )` |

#### `stb/stb_tilemap_editor.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbte_action`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L438) | `extern void stbte_action ( stbte_tilemap * tm , enum stbte_action act )` |
| [`image\stbte_clear_map`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L470) | `extern void stbte_clear_map ( stbte_tilemap * tm )` |
| [`image\stbte_create_map`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L367) | `extern stbte_tilemap * stbte_create_map ( int map_x , int map_y , int map_layers , int spacing_x , int spacing_y , int max_tiles )` |
| [`image\stbte_define_tile`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L378) | `extern void stbte_define_tile ( stbte_tilemap * tm , unsigned short id , unsigned int layermask , const char * category )` |
| [`image\stbte_draw`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L396) | `extern void stbte_draw ( stbte_tilemap * tm )` |
| [`image\stbte_get_dimensions`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L451) | `extern void stbte_get_dimensions ( stbte_tilemap * tm , int * max_x , int * max_y )` |
| [`image\stbte_get_link`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L463) | `extern void stbte_get_link ( stbte_tilemap * tm , int x , int y , int * destx , int * desty )` |
| [`image\stbte_get_properties`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L458) | `extern float * stbte_get_properties ( stbte_tilemap * tm , int x , int y )` |
| [`image\stbte_get_tile`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L454) | `extern short * stbte_get_tile ( stbte_tilemap * tm , int x , int y )` |
| [`image\stbte_mouse_button`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L411) | `extern void stbte_mouse_button ( stbte_tilemap * tm , int x , int y , int right , int down , int shifted , int scrollkey )` |
| [`image\stbte_mouse_move`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L410) | `extern void stbte_mouse_move ( stbte_tilemap * tm , int x , int y , int shifted , int scrollkey )` |
| [`image\stbte_mouse_sdl`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L407) | `extern void stbte_mouse_sdl ( stbte_tilemap * tm , const void * sdl_event , float xscale , float yscale , int xoffset , int yoffset )` |
| [`image\stbte_mouse_wheel`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L412) | `extern void stbte_mouse_wheel ( stbte_tilemap * tm , int x , int y , int vscroll )` |
| [`image\stbte_set_background_tile`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L489) | `extern void stbte_set_background_tile ( stbte_tilemap * tm , short id )` |
| [`image\stbte_set_dimensions`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L466) | `extern void stbte_set_dimensions ( stbte_tilemap * tm , int max_x , int max_y )` |
| [`image\stbte_set_display`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L387) | `extern void stbte_set_display ( int x0 , int y0 , int x1 , int y1 )` |
| [`image\stbte_set_layername`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L501) | `extern void stbte_set_layername ( stbte_tilemap * tm , int layer , const char * layername )` |
| [`image\stbte_set_link`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L480) | `extern void stbte_set_link ( stbte_tilemap * tm , int x , int y , int destx , int desty )` |
| [`image\stbte_set_property`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L477) | `extern void stbte_set_property ( stbte_tilemap * tm , int x , int y , int n , float val )` |
| [`image\stbte_set_sidewidths`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L493) | `extern void stbte_set_sidewidths ( int left , int right )` |
| [`image\stbte_set_spacing`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L497) | `extern void stbte_set_spacing ( stbte_tilemap * tm , int spacing_x , int spacing_y , int palette_spacing_x , int palette_spacing_y )` |
| [`image\stbte_set_tile`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L474) | `extern void stbte_set_tile ( stbte_tilemap * tm , int x , int y , int layer , signed short tile )` |
| [`image\stbte_tick`](../../third_party/lmx_c99_compact/vendor/stb/stb_tilemap_editor.h#L398) | `extern void stbte_tick ( stbte_tilemap * tm , float time_in_seconds_since_last_frame )` |

#### `stb/stb_voxel_render.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\stbvox_get_bounds`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L484) | `STBVXDEC void stbvox_get_bounds ( stbvox_mesh_maker * mm , float bounds [ 2 ] [ 3 ] )` |
| [`image\stbvox_get_buffer_count`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L388) | `STBVXDEC int stbvox_get_buffer_count ( stbvox_mesh_maker * mm )` |
| [`image\stbvox_get_buffer_size_per_quad`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L391) | `STBVXDEC int stbvox_get_buffer_size_per_quad ( stbvox_mesh_maker * mm , int slot )` |
| [`image\stbvox_get_fragment_shader`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L519) | `STBVXDEC char * stbvox_get_fragment_shader ( void )` |
| [`image\stbvox_get_fragment_shader_alpha_only`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L525) | `STBVXDEC char * stbvox_get_fragment_shader_alpha_only ( void )` |
| [`image\stbvox_get_input_description`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L402) | `STBVXDEC stbvox_input_description * stbvox_get_input_description ( stbvox_mesh_maker * mm )` |
| [`image\stbvox_get_quad_count`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L464) | `STBVXDEC int stbvox_get_quad_count ( stbvox_mesh_maker * mm , int mesh )` |
| [`image\stbvox_get_transform`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L492) | `STBVXDEC void stbvox_get_transform ( stbvox_mesh_maker * mm , float transform [ 3 ] [ 3 ] )` |
| [`image\stbvox_get_uniform_info`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L532) | `STBVXDEC int stbvox_get_uniform_info ( stbvox_uniform_info * info , int uniform )` |
| [`image\stbvox_get_vertex_shader`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L516) | `STBVXDEC char * stbvox_get_vertex_shader ( void )` |
| [`image\stbvox_init_mesh_maker`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L358) | `STBVXDEC void stbvox_init_mesh_maker ( stbvox_mesh_maker * mm )` |
| [`image\stbvox_make_mesh`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L446) | `STBVXDEC int stbvox_make_mesh ( stbvox_mesh_maker * mm )` |
| [`image\stbvox_reset_buffers`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L505) | `STBVXDEC void stbvox_reset_buffers ( stbvox_mesh_maker * mm )` |
| [`image\stbvox_set_buffer`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L363) | `STBVXDEC void stbvox_set_buffer ( stbvox_mesh_maker * mm , int mesh , int slot , void * buffer , size_t len )` |
| [`image\stbvox_set_default_mesh`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L397) | `STBVXDEC void stbvox_set_default_mesh ( stbvox_mesh_maker * mm , int mesh )` |
| [`image\stbvox_set_input_range`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L415) | `STBVXDEC void stbvox_set_input_range ( stbvox_mesh_maker * mm , int x0 , int y0 , int z0 , int x1 , int y1 , int z1 )` |
| [`image\stbvox_set_input_stride`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L410) | `STBVXDEC void stbvox_set_input_stride ( stbvox_mesh_maker * mm , int x_stride_in_elements , int y_stride_in_elements )` |
| [`image\stbvox_set_mesh_coordinates`](../../third_party/lmx_c99_compact/vendor/stb/stb_voxel_render.h#L480) | `STBVXDEC void stbvox_set_mesh_coordinates ( stbvox_mesh_maker * mm , int x , int y , int z )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
