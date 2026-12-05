# lodepng

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-lodepng"></a>
## lodepng

Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_lodepng.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_lodepng.lmx)

### Пример

Восьмибитный RGBA занимает 32 бита на пиксель.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_lodepng\capi_40c443e47b01356f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `info` | Initialized LodePNGColorMode with colortype=LCT\_RGBA and bitdepth=8. |

Условия примера:

- Use a correctly initialized mode and clean up owned palette storage after the fixture.

В проверке примера ожидается: `32`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\lodepng_add_itext`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L783) | `unsigned lodepng_add_itext ( LodePNGInfo * info , const char * key , const char * langtag , const char * transkey , const char * str )` |
| [`image\lodepng_add_text`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L780) | `unsigned lodepng_add_text ( LodePNGInfo * info , const char * key , const char * str )` |
| [`image\lodepng_can_have_alpha`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L460) | `unsigned lodepng_can_have_alpha ( const LodePNGColorMode * info )` |
| [`image\lodepng_chunk_ancillary`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1058) | `unsigned char lodepng_chunk_ancillary ( const unsigned char * chunk )` |
| [`image\lodepng_chunk_append`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1099) | `unsigned lodepng_chunk_append ( unsigned char * * out , size_t * outsize , const unsigned char * chunk )` |
| [`image\lodepng_chunk_check_crc`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1071) | `unsigned lodepng_chunk_check_crc ( const unsigned char * chunk )` |
| [`image\lodepng_chunk_create`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1107) | `unsigned lodepng_chunk_create ( unsigned char * * out , size_t * outsize , size_t length , const char * type , const unsigned char * data )` |
| [`image\lodepng_chunk_data`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1067) | `unsigned char * lodepng_chunk_data ( unsigned char * chunk )` |
| [`image\lodepng_chunk_data_const`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1068) | `const unsigned char * lodepng_chunk_data_const ( const unsigned char * chunk )` |
| [`image\lodepng_chunk_find`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1091) | `unsigned char * lodepng_chunk_find ( unsigned char * chunk , unsigned char * end , const char type [ 5 ] )` |
| [`image\lodepng_chunk_find_const`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1092) | `const unsigned char * lodepng_chunk_find_const ( const unsigned char * chunk , const unsigned char * end , const char type [ 5 ] )` |
| [`image\lodepng_chunk_generate_crc`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1074) | `void lodepng_chunk_generate_crc ( unsigned char * chunk )` |
| [`image\lodepng_chunk_length`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1049) | `unsigned lodepng_chunk_length ( const unsigned char * chunk )` |
| [`image\lodepng_chunk_next`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1087) | `unsigned char * lodepng_chunk_next ( unsigned char * chunk , unsigned char * end )` |
| [`image\lodepng_chunk_next_const`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1088) | `const unsigned char * lodepng_chunk_next_const ( const unsigned char * chunk , const unsigned char * end )` |
| [`image\lodepng_chunk_private`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1061) | `unsigned char lodepng_chunk_private ( const unsigned char * chunk )` |
| [`image\lodepng_chunk_safetocopy`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1064) | `unsigned char lodepng_chunk_safetocopy ( const unsigned char * chunk )` |
| [`image\lodepng_chunk_type`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1052) | `void lodepng_chunk_type ( char type [ 5 ] , const unsigned char * chunk )` |
| [`image\lodepng_chunk_type_equals`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1055) | `unsigned char lodepng_chunk_type_equals ( const unsigned char * chunk , const char * type )` |
| [`image\lodepng_clear_exif`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L793) | `void lodepng_clear_exif ( LodePNGInfo * info )` |
| [`image\lodepng_clear_icc`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L789) | `void lodepng_clear_icc ( LodePNGInfo * info )` |
| [`image\lodepng_clear_itext`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L785) | `void lodepng_clear_itext ( LodePNGInfo * info )` |
| [`image\lodepng_clear_text`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L781) | `void lodepng_clear_text ( LodePNGInfo * info )` |
| [`image\lodepng_color_mode_cleanup`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L428) | `void lodepng_color_mode_cleanup ( LodePNGColorMode * info )` |
| [`image\lodepng_color_mode_copy`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L430) | `unsigned lodepng_color_mode_copy ( LodePNGColorMode * dest , const LodePNGColorMode * source )` |
| [`image\lodepng_color_mode_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L427) | `void lodepng_color_mode_init ( LodePNGColorMode * info )` |
| [`image\lodepng_color_mode_make`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L432) | `LodePNGColorMode lodepng_color_mode_make ( LodePNGColorType colortype , unsigned bitdepth )` |
| [`image\lodepng_color_stats_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L897) | `void lodepng_color_stats_init ( LodePNGColorStats * stats )` |
| [`image\lodepng_compress_settings_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L375) | `void lodepng_compress_settings_init ( LodePNGCompressSettings * settings )` |
| [`image\lodepng_compute_color_stats`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L901) | `unsigned lodepng_compute_color_stats ( LodePNGColorStats * stats , const unsigned char * image , unsigned w , unsigned h , const LodePNGColorMode * mode_in )` |
| [`image\lodepng_convert`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L807) | `unsigned lodepng_convert ( unsigned char * out , const unsigned char * in , const LodePNGColorMode * mode_out , const LodePNGColorMode * mode_in , unsigned w , unsigned h )` |
| [`image\lodepng_crc32`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1112) | `unsigned lodepng_crc32 ( const unsigned char * buf , size_t len )` |
| [`image\lodepng_decode`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L984) | `unsigned lodepng_decode ( unsigned char * * out , unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )` |
| [`image\lodepng_decode24`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L160) | `unsigned lodepng_decode24 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )` |
| [`image\lodepng_decode24_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L185) | `unsigned lodepng_decode24_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )` |
| [`image\lodepng_decode32`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L156) | `unsigned lodepng_decode32 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )` |
| [`image\lodepng_decode32_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L178) | `unsigned lodepng_decode32_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )` |
| [`image\lodepng_decode_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L170) | `unsigned lodepng_decode_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename , LodePNGColorType colortype , unsigned bitdepth )` |
| [`image\lodepng_decode_memory`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L151) | `unsigned lodepng_decode_memory ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize , LodePNGColorType colortype , unsigned bitdepth )` |
| [`image\lodepng_decoder_settings_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L848) | `void lodepng_decoder_settings_init ( LodePNGDecoderSettings * settings )` |
| [`image\lodepng_decompress_settings_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L342) | `void lodepng_decompress_settings_init ( LodePNGDecompressSettings * settings )` |
| [`image\lodepng_deflate`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1160) | `unsigned lodepng_deflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )` |
| [`image\lodepng_encode`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1015) | `unsigned lodepng_encode ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGState * state )` |
| [`image\lodepng_encode24`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L217) | `unsigned lodepng_encode24 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )` |
| [`image\lodepng_encode24_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L244) | `unsigned lodepng_encode24_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )` |
| [`image\lodepng_encode32`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L213) | `unsigned lodepng_encode32 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )` |
| [`image\lodepng_encode32_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L237) | `unsigned lodepng_encode32_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )` |
| [`image\lodepng_encode_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L229) | `unsigned lodepng_encode_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )` |
| [`image\lodepng_encode_memory`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L208) | `unsigned lodepng_encode_memory ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )` |
| [`image\lodepng_encoder_settings_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L943) | `void lodepng_encoder_settings_init ( LodePNGEncoderSettings * settings )` |
| [`image\lodepng_error_text`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L308) | `const char * lodepng_error_text ( unsigned code )` |
| [`image\lodepng_get_bpp`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L440) | `unsigned lodepng_get_bpp ( const LodePNGColorMode * info )` |
| [`image\lodepng_get_channels`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L443) | `unsigned lodepng_get_channels ( const LodePNGColorMode * info )` |
| [`image\lodepng_get_raw_size`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L462) | `size_t lodepng_get_raw_size ( unsigned w , unsigned h , const LodePNGColorMode * color )` |
| [`image\lodepng_has_palette_alpha`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L452) | `unsigned lodepng_has_palette_alpha ( const LodePNGColorMode * info )` |
| [`image\lodepng_huffman_code_lengths`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1156) | `unsigned lodepng_huffman_code_lengths ( unsigned * lengths , const unsigned * frequencies , size_t numcodes , unsigned maxbitlen )` |
| [`image\lodepng_inflate`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1125) | `unsigned lodepng_inflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )` |
| [`image\lodepng_info_cleanup`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L775) | `void lodepng_info_cleanup ( LodePNGInfo * info )` |
| [`image\lodepng_info_copy`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L777) | `unsigned lodepng_info_copy ( LodePNGInfo * dest , const LodePNGInfo * source )` |
| [`image\lodepng_info_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L773) | `void lodepng_info_init ( LodePNGInfo * info )` |
| [`image\lodepng_inspect`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L993) | `unsigned lodepng_inspect ( unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )` |
| [`image\lodepng_inspect_chunk`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1010) | `unsigned lodepng_inspect_chunk ( LodePNGState * state , size_t pos , const unsigned char * in , size_t insize )` |
| [`image\lodepng_is_alpha_type`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L447) | `unsigned lodepng_is_alpha_type ( const LodePNGColorMode * info )` |
| [`image\lodepng_is_greyscale_type`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L445) | `unsigned lodepng_is_greyscale_type ( const LodePNGColorMode * info )` |
| [`image\lodepng_is_palette_type`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L449) | `unsigned lodepng_is_palette_type ( const LodePNGColorMode * info )` |
| [`image\lodepng_load_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1179) | `unsigned lodepng_load_file ( unsigned char * * out , size_t * outsize , const char * filename )` |
| [`image\lodepng_palette_add`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L436) | `unsigned lodepng_palette_add ( LodePNGColorMode * info , unsigned char r , unsigned char g , unsigned char b , unsigned char a )` |
| [`image\lodepng_palette_clear`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L434) | `void lodepng_palette_clear ( LodePNGColorMode * info )` |
| [`image\lodepng_save_file`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1192) | `unsigned lodepng_save_file ( const unsigned char * buffer , size_t buffersize , const char * filename )` |
| [`image\lodepng_set_exif`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L792) | `unsigned lodepng_set_exif ( LodePNGInfo * info , const unsigned char * exif , unsigned exif_size )` |
| [`image\lodepng_set_icc`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L788) | `unsigned lodepng_set_icc ( LodePNGInfo * info , const char * name , const unsigned char * profile , unsigned profile_size )` |
| [`image\lodepng_state_cleanup`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L974) | `void lodepng_state_cleanup ( LodePNGState * state )` |
| [`image\lodepng_state_copy`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L976) | `unsigned lodepng_state_copy ( LodePNGState * dest , const LodePNGState * source )` |
| [`image\lodepng_state_init`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L972) | `void lodepng_state_init ( LodePNGState * state )` |
| [`image\lodepng_zlib_compress`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1148) | `unsigned lodepng_zlib_compress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )` |
| [`image\lodepng_zlib_decompress`](../../third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1135) | `unsigned lodepng_zlib_decompress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
