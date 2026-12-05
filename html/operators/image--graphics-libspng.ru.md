# libspng

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-libspng"></a>
## libspng

Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_libspng.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_libspng.lmx)

### Пример

Определение размера RGBA8 для корректного PNG 1 × 1: требуется 4 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_libspng\capi_990f3d70ee3bd816(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | Live decoding spng\_ctx supplied with a complete valid 1x1 PNG fixture via spng\_set\_png\_buffer. |
| `fmt` | `1` — SPNG\_FMT\_RGBA8 in the retained header. |
| `len` | Writable native size\_t initialized to a sentinel. |

Условия примера:

- Keep the borrowed PNG input bytes alive until the context is freed.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_libspng.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\spng_ctx_free`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L444) | `SPNG_API void spng_ctx_free ( spng_ctx * ctx )` |
| [`image\spng_ctx_new`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L442) | `SPNG_API spng_ctx * spng_ctx_new ( int flags )` |
| [`image\spng_ctx_new2`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L443) | `SPNG_API spng_ctx * spng_ctx_new2 ( struct spng_alloc * alloc , int flags )` |
| [`image\spng_decode_chunks`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L471) | `SPNG_API int spng_decode_chunks ( spng_ctx * ctx )` |
| [`image\spng_decode_image`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L466) | `SPNG_API int spng_decode_image ( spng_ctx * ctx , void * out , size_t len , int fmt , int flags )` |
| [`image\spng_decode_row`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L470) | `SPNG_API int spng_decode_row ( spng_ctx * ctx , void * out , size_t len )` |
| [`image\spng_decode_scanline`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L469) | `SPNG_API int spng_decode_scanline ( spng_ctx * ctx , void * out , size_t len )` |
| [`image\spng_decoded_image_size`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L463) | `SPNG_API int spng_decoded_image_size ( spng_ctx * ctx , int fmt , size_t * len )` |
| [`image\spng_encode_chunks`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L482) | `SPNG_API int spng_encode_chunks ( spng_ctx * ctx )` |
| [`image\spng_encode_image`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L477) | `SPNG_API int spng_encode_image ( spng_ctx * ctx , const void * img , size_t len , int fmt , int flags )` |
| [`image\spng_encode_row`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L481) | `SPNG_API int spng_encode_row ( spng_ctx * ctx , const void * row , size_t len )` |
| [`image\spng_encode_scanline`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L480) | `SPNG_API int spng_encode_scanline ( spng_ctx * ctx , const void * scanline , size_t len )` |
| [`image\spng_get_bkgd`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L495) | `SPNG_API int spng_get_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )` |
| [`image\spng_get_chrm`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L487) | `SPNG_API int spng_get_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )` |
| [`image\spng_get_chrm_int`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L488) | `SPNG_API int spng_get_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )` |
| [`image\spng_get_chunk_limits`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L456) | `SPNG_API int spng_get_chunk_limits ( spng_ctx * ctx , size_t * chunk_size , size_t * cache_size )` |
| [`image\spng_get_exif`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L504) | `SPNG_API int spng_get_exif ( spng_ctx * ctx , struct spng_exif * exif )` |
| [`image\spng_get_gama`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L489) | `SPNG_API int spng_get_gama ( spng_ctx * ctx , double * gamma )` |
| [`image\spng_get_gama_int`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L490) | `SPNG_API int spng_get_gama_int ( spng_ctx * ctx , uint32_t * gama_int )` |
| [`image\spng_get_hist`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L496) | `SPNG_API int spng_get_hist ( spng_ctx * ctx , struct spng_hist * hist )` |
| [`image\spng_get_iccp`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L491) | `SPNG_API int spng_get_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )` |
| [`image\spng_get_ihdr`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L484) | `SPNG_API int spng_get_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )` |
| [`image\spng_get_image_limits`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L453) | `SPNG_API int spng_get_image_limits ( spng_ctx * ctx , uint32_t * width , uint32_t * height )` |
| [`image\spng_get_offs`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L503) | `SPNG_API int spng_get_offs ( spng_ctx * ctx , struct spng_offs * offs )` |
| [`image\spng_get_option`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L461) | `SPNG_API int spng_get_option ( spng_ctx * ctx , enum spng_option option , int * value )` |
| [`image\spng_get_phys`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L497) | `SPNG_API int spng_get_phys ( spng_ctx * ctx , struct spng_phys * phys )` |
| [`image\spng_get_plte`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L485) | `SPNG_API int spng_get_plte ( spng_ctx * ctx , struct spng_plte * plte )` |
| [`image\spng_get_png_buffer`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L450) | `SPNG_API void * spng_get_png_buffer ( spng_ctx * ctx , size_t * len , int * error )` |
| [`image\spng_get_row_info`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L474) | `SPNG_API int spng_get_row_info ( spng_ctx * ctx , struct spng_row_info * row_info )` |
| [`image\spng_get_sbit`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L492) | `SPNG_API int spng_get_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )` |
| [`image\spng_get_splt`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L498) | `SPNG_API int spng_get_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t * n_splt )` |
| [`image\spng_get_srgb`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L493) | `SPNG_API int spng_get_srgb ( spng_ctx * ctx , uint8_t * rendering_intent )` |
| [`image\spng_get_text`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L494) | `SPNG_API int spng_get_text ( spng_ctx * ctx , struct spng_text * text , uint32_t * n_text )` |
| [`image\spng_get_time`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L499) | `SPNG_API int spng_get_time ( spng_ctx * ctx , struct spng_time * time )` |
| [`image\spng_get_trns`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L486) | `SPNG_API int spng_get_trns ( spng_ctx * ctx , struct spng_trns * trns )` |
| [`image\spng_get_unknown_chunks`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L500) | `SPNG_API int spng_get_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t * n_chunks )` |
| [`image\spng_set_bkgd`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L518) | `SPNG_API int spng_set_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )` |
| [`image\spng_set_chrm`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L510) | `SPNG_API int spng_set_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )` |
| [`image\spng_set_chrm_int`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L511) | `SPNG_API int spng_set_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )` |
| [`image\spng_set_chunk_limits`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L455) | `SPNG_API int spng_set_chunk_limits ( spng_ctx * ctx , size_t chunk_size , size_t cache_size )` |
| [`image\spng_set_crc_action`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L458) | `SPNG_API int spng_set_crc_action ( spng_ctx * ctx , int critical , int ancillary )` |
| [`image\spng_set_exif`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L527) | `SPNG_API int spng_set_exif ( spng_ctx * ctx , struct spng_exif * exif )` |
| [`image\spng_set_gama`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L512) | `SPNG_API int spng_set_gama ( spng_ctx * ctx , double gamma )` |
| [`image\spng_set_gama_int`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L513) | `SPNG_API int spng_set_gama_int ( spng_ctx * ctx , uint32_t gamma )` |
| [`image\spng_set_hist`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L519) | `SPNG_API int spng_set_hist ( spng_ctx * ctx , struct spng_hist * hist )` |
| [`image\spng_set_iccp`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L514) | `SPNG_API int spng_set_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )` |
| [`image\spng_set_ihdr`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L507) | `SPNG_API int spng_set_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )` |
| [`image\spng_set_image_limits`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L452) | `SPNG_API int spng_set_image_limits ( spng_ctx * ctx , uint32_t width , uint32_t height )` |
| [`image\spng_set_offs`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L526) | `SPNG_API int spng_set_offs ( spng_ctx * ctx , struct spng_offs * offs )` |
| [`image\spng_set_option`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L460) | `SPNG_API int spng_set_option ( spng_ctx * ctx , enum spng_option option , int value )` |
| [`image\spng_set_phys`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L520) | `SPNG_API int spng_set_phys ( spng_ctx * ctx , struct spng_phys * phys )` |
| [`image\spng_set_plte`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L508) | `SPNG_API int spng_set_plte ( spng_ctx * ctx , struct spng_plte * plte )` |
| [`image\spng_set_png_buffer`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L446) | `SPNG_API int spng_set_png_buffer ( spng_ctx * ctx , const void * buf , size_t size )` |
| [`image\spng_set_png_file`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L448) | `SPNG_API int spng_set_png_file ( spng_ctx * ctx , FILE * file )` |
| [`image\spng_set_png_stream`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L447) | `SPNG_API int spng_set_png_stream ( spng_ctx * ctx , spng_rw_fn * rw_func , void * user )` |
| [`image\spng_set_sbit`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L515) | `SPNG_API int spng_set_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )` |
| [`image\spng_set_splt`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L521) | `SPNG_API int spng_set_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t n_splt )` |
| [`image\spng_set_srgb`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L516) | `SPNG_API int spng_set_srgb ( spng_ctx * ctx , uint8_t rendering_intent )` |
| [`image\spng_set_text`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L517) | `SPNG_API int spng_set_text ( spng_ctx * ctx , struct spng_text * text , uint32_t n_text )` |
| [`image\spng_set_time`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L522) | `SPNG_API int spng_set_time ( spng_ctx * ctx , struct spng_time * time )` |
| [`image\spng_set_trns`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L509) | `SPNG_API int spng_set_trns ( spng_ctx * ctx , struct spng_trns * trns )` |
| [`image\spng_set_unknown_chunks`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L523) | `SPNG_API int spng_set_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t n_chunks )` |
| [`image\spng_strerror`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L530) | `SPNG_API const char * spng_strerror ( int err )` |
| [`image\spng_version_string`](../../third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L531) | `SPNG_API const char * spng_version_string ( void )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
