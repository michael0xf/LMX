# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSBMP | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) | Analyze BMP and ICO data, select the closest icon size and decode through caller-supplied bitmap callbacks. |

<a id="purpose-utilities"></a>
## Contexts, memory and diagnostics

Contexts hold decoder settings and working storage. The same source collection also supplies independent helpers for containers, integer arithmetic, noise and waveform synthesis; they are separated by purpose below.

<a id="family-utilities-wave"></a>
### Waveform synthesis

- `image\hexwave_change`
- `image\hexwave_create`
- `image\hexwave_init`
- `image\hexwave_shutdown`
- `image\hexwave_generate_samples`

<a id="family-utilities-arithmetic"></a>
### Integer arithmetic and noise

- `image\stb_div_eucl`
- `image\stb_div_floor`
- `image\stb_div_trunc`
- `image\stb_mod_eucl`
- `image\stb_mod_floor`
- `image\stb_mod_trunc`

<a id="example-capi_6da1feb467611d74"></a>
#### Example: `image\stb_div_eucl`

Use Euclidean integer division so the remainder is nonnegative.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `value_to_be_divided` | `-7` — Signed dividend. |
| `value_to_divide_by` | `3` — Nonzero positive divisor. |

The example check expects: `-3`.

[LMX example](../../docs/core_catalog/bindings/base_stb.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/base_stb.help.lmx#L69)

<a id="family-utilities-errors"></a>
### Error messages

- `image\spng_strerror`
- `image\stbi_failure_reason`

<a id="family-utilities-memory"></a>
### Memory and cleanup

- `image\WebPFree`
- `image\WebPMalloc`
- `image\bmp_finalise` — Finalise a BMP prior to destruction.
- `image\cp_free_indexed_png`
- `image\cp_free_png`
- `image\ico_finalise` — Finalise an ICO prior to destruction.
- `image\lodepng_info_cleanup`
- `image\lodepng_state_cleanup`
- `image\njDone`
- `image\spng_ctx_free`
- `image\stb_include_free`
- `image\stb_leakcheck_calloc`
- `image\stb_leakcheck_dumpmem`
- `image\stb_leakcheck_free`
- `image\stb_leakcheck_malloc`
- `image\stb_leakcheck_realloc`
- `image\stbi_image_free`

<a id="family-utilities-contexts"></a>
### Contexts and settings

- `image\bmp_create` — Initialises bitmap ready for analysing the bitmap.
- `image\ico_collection_create` — Initialises icon ready for analysing the icon
- `image\lodepng_clear_icc`
- `image\lodepng_crc32`
- `image\lodepng_info_init`
- `image\lodepng_inspect`
- `image\lodepng_set_icc`
- `image\lodepng_state_init`
- `image\njGetHeight`
- `image\njGetImage`
- `image\njGetWidth`
- `image\njInit`
- `image\spng_ctx_new`
- `image\spng_ctx_new2`
- `image\spng_get_ihdr`
- `image\spng_get_image_limits`
- `image\spng_get_offs`
- `image\spng_get_option`
- `image\spng_get_plte`
- `image\spng_get_png_buffer`
- `image\spng_get_row_info`
- `image\spng_set_crc_action`
- `image\spng_set_ihdr`
- `image\spng_set_image_limits`
- `image\spng_set_offs`
- `image\spng_set_option`
- `image\spng_set_plte`
- `image\spng_set_png_buffer`
- `image\spng_set_png_file`
- `image\spng_set_png_stream`
- `image\spng_version_string`
- `image\stb_c_lexer_get_location`
- `image\stb_c_lexer_get_token`
- `image\stb_c_lexer_init`

<a id="example-capi_ce856e10ad48ded1"></a>
#### Example: `image\njGetWidth`

Read width 16 after successfully decoding a valid 16 by 8 baseline JPEG fixture.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_nanojpeg\capi_ce856e10ad48ded1(request := activeRequest)
```

Conditions of this example:

- The fixture runs njInit and successfully decodes a complete 16x8 baseline JPEG before calling this no-argument getter.
- Isolate the global decoder from concurrent decode/done calls and release its buffers with njDone.

The example check expects: `16`.

[LMX example](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L60)

<a id="family-utilities-source"></a>
### Assembling text from included fragments

- `image\stb_include_file`
- `image\stb_include_string`
- `image\stb_include_strings`

<a id="family-utilities-info"></a>
### Image format and icon selection

- `image\ico_find` — Finds the closest BMP within an ICO collection
- `image\stbi_info`
- `image\stbi_info2`
- `image\stbi_info2_from_callbacks`
- `image\stbi_info2_from_file`
- `image\stbi_info2_from_memory`
- `image\stbi_info_from_callbacks`
- `image\stbi_info_from_file`
- `image\stbi_info_from_memory`
- `image\stbi_is_16_bit`
- `image\stbi_is_16_bit_from_callbacks`
- `image\stbi_is_16_bit_from_file`
- `image\stbi_is_16_bit_from_memory`
- `image\stbi_is_hdr`
- `image\stbi_is_hdr_from_callbacks`
- `image\stbi_is_hdr_from_file`
- `image\stbi_is_hdr_from_memory`

<a id="example-capi_f7586062245cbde5"></a>
#### Example: `image\ico_find`

Select the exact 32 by 32 image from an analyzed ICO containing 16 by 16 and 32 by 32 images.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libnsbmp\capi_f7586062245cbde5(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `ico` | Live ico_collection initialized with valid bitmap callbacks and successfully analyzed with ico_analyse on a complete two-image 16x16/32x32 ICO fixture. |
| `width` | `32` — Requested icon width. |
| `height` | `32` — Requested icon height. |

Conditions of this example:

- The returned bmp_image is borrowed from the collection; keep the ICO bytes and collection live and finalize the collection afterwards.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L59) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L91)

<a id="family-utilities-keys"></a>
### String keys

- `image\strkey`

[All operator groups](../operators.en.md) · [Images](image.en.md)
