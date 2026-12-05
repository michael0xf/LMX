# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L92943) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2669) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L82815) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L87221) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L88885) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L84154) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSBMP | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L82306) | Analyze BMP and ICO data, select the closest icon size and decode through caller-supplied bitmap callbacks. |

<a id="purpose-utilities"></a>
## Contexts, memory and diagnostics

Contexts hold decoder settings and working storage. The same source collection also supplies independent helpers for containers, integer arithmetic, noise and waveform synthesis; they are separated by purpose below.

<a id="family-utilities-wave"></a>
### Waveform synthesis

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `hex` | Wave generator state. |
| `num_samples`, `output`, `freq` | Output sample count, destination array and frequency in cycles per sample. |
| `reflect`, `peak_time`, `half_height`, `zero_wait` | Wave shape: reflection, peak position, value at the half-period endpoint and zero-level pause. |
| `width`, `oversample`, `user_buffer` | Working-filter settings and application-supplied work storage. |

- [`image\hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L100896)
- [`image\hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L100897)
- [`image\hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L100899)
- [`image\hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L100900)
- [`image\hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L100898)

<a id="family-utilities-arithmetic"></a>
### Integer arithmetic and noise

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Dividend and divisor. floor/ceil/trunc suffixes select quotient rounding and the corresponding remainder. |

- [`image\stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L101112)
- [`image\stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L101113)
- [`image\stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L101114)
- [`image\stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L101124)
- [`image\stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L101125)
- [`image\stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L101126)

<a id="example-capi_6da1feb467611d74"></a>
#### Example: `image\stb_div_eucl`

Use Euclidean integer division so the remainder is nonnegative.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\stb\prepared\stb_div_eucl(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `value_to_be_divided` | `-7` — Signed dividend. |
| `value_to_divide_by` | `3` — Nonzero positive divisor. |

The example check expects: `-3`.

[LMX example](../../docs/core_catalog/bindings/base_stb.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/base_stb.help.lmx#L70)

<a id="family-utilities-errors"></a>
### Error messages

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `err` | Error code for spng_strerror. stbi_failure_reason takes no arguments and returns the decoder’s last failure description. |

- [`image\spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L101104)
- [`image\stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L101144)

<a id="family-utilities-memory"></a>
### Memory and cleanup

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Context or image description being finalized. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Allocated storage to release through the matching library. |
| `size`, `sz`, `nelem` | Requested allocation size or element count. |
| `file`, `line` | Call-site information for allocation tracking. |

- [`image\WebPFree`](../../docs/core_catalog/bindings/image.lm2#L100791)
- [`image\WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L100819)
- [`image\bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L100873) — Finalise a BMP prior to destruction.
- [`image\cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L100877)
- [`image\cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L100878)
- [`image\ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L100903) — Finalise an ICO prior to destruction.
- [`image\lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L100967)
- [`image\lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L100981)
- [`image\njDone`](../../docs/core_catalog/bindings/image.lm2#L100994)
- [`image\spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L101042)
- [`image\stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L101116)
- [`image\stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L101119)
- [`image\stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L101120)
- [`image\stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L101121)
- [`image\stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L101122)
- [`image\stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L101123)
- [`image\stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L101148)

<a id="family-utilities-contexts"></a>
### Contexts and settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `lexer` | Active PNG, image or text-scanner context. |
| `alloc`, `callbacks`, `rw_func`, `user` | Allocator, image/stream callbacks and user data. |
| `in`, `insize`, `buf`, `len`, `file`, `input_stream`, `input_stream_end`, `store_length`, `string_store` | Input storage/stream and scanner work storage. The supplied bounds define the accessible range. |
| `option`, `flags`, `value`, `ancillary`, `critical`, `error` | Selected option, value and PNG-chunk error policy. |
| `w`, `h`, `width`, `height`, `ihdr`, `plte`, `profile`, `profile_size`, `row_info`, `info` | Image dimensions and descriptions of its header, palette, profile and current row. |
| `name`, `loc`, `offs`, `size`, `where` | Name, position and bounds of the element being queried or set. |

- [`image\bmp_create`](../../docs/core_catalog/bindings/image.lm2#L100870) — Initialises bitmap ready for analysing the bitmap.
- [`image\ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L100902) — Initialises icon ready for analysing the icon
- [`image\lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L100930)
- [`image\lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L100941)
- [`image\lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L100969)
- [`image\lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L100970)
- [`image\lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L100980)
- [`image\lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L100983)
- [`image\njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L100995)
- [`image\njGetImage`](../../docs/core_catalog/bindings/image.lm2#L100996)
- [`image\njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L100998)
- [`image\njInit`](../../docs/core_catalog/bindings/image.lm2#L100999)
- [`image\spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L101043)
- [`image\spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L101044)
- [`image\spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L101063)
- [`image\spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L101064)
- [`image\spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L101065)
- [`image\spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L101066)
- [`image\spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L101068)
- [`image\spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L101069)
- [`image\spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L101070)
- [`image\spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L101082)
- [`image\spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L101088)
- [`image\spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L101089)
- [`image\spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L101090)
- [`image\spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L101091)
- [`image\spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L101093)
- [`image\spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L101094)
- [`image\spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L101095)
- [`image\spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L101096)
- [`image\spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L101105)
- [`image\stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L101106)
- [`image\stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L101107)
- [`image\stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L101108)

<a id="example-capi_ce856e10ad48ded1"></a>
#### Example: `image\njGetWidth`

Read width 16 after successfully decoding a valid 16 by 8 baseline JPEG fixture.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\nanojpeg\prepared\njGetWidth(request := activeRequest)
```

Conditions of this example:

- The fixture runs njInit and successfully decodes a complete 16x8 baseline JPEG before calling this no-argument getter.
- Isolate the global decoder from concurrent decode/done calls and release its buffers with njDone.

The example check expects: `16`.

[LMX example](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx#L61)

<a id="family-utilities-source"></a>
### Assembling text from included fragments

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Input text, fragment array and count, or source file. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Injected text, include-file directory and source name for line directives. |
| `error` | Error-message buffer. |

- [`image\stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L101115)
- [`image\stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L101117)
- [`image\stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L101118)

<a id="family-utilities-info"></a>
### Image format and icon selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `filename`, `f`, `buffer`, `len`, `clbk`, `user` | Image source: a file, bounded buffer or read callbacks with user data. |
| `x`, `y`, `comp` | Output width, height and channel count when reading image information. |
| `ico`, `width`, `height` | Icon container and desired dimensions for selecting an image. |

- [`image\ico_find`](../../docs/core_catalog/bindings/image.lm2#L100904) — Finds the closest BMP within an ICO collection
- [`image\stbi_info`](../../docs/core_catalog/bindings/image.lm2#L101149)
- [`image\stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L101150)
- [`image\stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101151)
- [`image\stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L101152)
- [`image\stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101153)
- [`image\stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101154)
- [`image\stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L101155)
- [`image\stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101156)
- [`image\stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L101157)
- [`image\stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101158)
- [`image\stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L101159)
- [`image\stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101160)
- [`image\stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L101161)
- [`image\stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L101162)
- [`image\stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L101163)
- [`image\stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L101164)

<a id="example-capi_f7586062245cbde5"></a>
#### Example: `image\ico_find`

Select the exact 32 by 32 image from an analyzed ICO containing 16 by 16 and 32 by 32 images.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\libnsbmp\prepared\ico_find(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L61) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx#L92)

<a id="family-utilities-keys"></a>
### String keys

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `n` | Number used to form test_<n>. The result uses shared function storage and is replaced by the next call. |

- [`image\strkey`](../../docs/core_catalog/bindings/image.lm2#L101280)

[All operator groups](../operators.en.md) · [Images](image.en.md)
