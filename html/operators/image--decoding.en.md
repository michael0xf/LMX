# Decoding and reading

Decoding and reading — the cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb and TJpgDec libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | PNG processing and DEFLATE decompression. |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_gifdec.lm3) | Decode GIF frames and compose RGB canvases using a live GIF decoder and its active palette. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| QOI | [Help](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_qoi.lm3) | Encode and decode Quite OK Image data; successful decoding returns an owned pixel buffer. |
| TJpgDec | [Help](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3) | Decode baseline JPEG through a synchronous stream callback and caller-provided work pool. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | WebP encoding and decoding, color conversion and animation containers. |
| LibNSBMP | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) | Analyze BMP and ICO data, select the closest icon size and decode through caller-supplied bitmap callbacks. |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) | Scan and decode animated GIF data, distinguishing global palettes from per-frame palettes. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-decoding"></a>
## Decoding and reading

A decoder turns compressed bytes into pixels. Read the dimensions and format, then supply output storage or obtain it from the decoder. Streaming forms continue as more input arrives.

<a id="family-decoding-decoder"></a>
### Decoder setup and result information

- `image\WebPAnimDecoderDelete`
- `image\WebPAnimDecoderGetInfo`
- `image\WebPAnimDecoderNew`
- `image\WebPAnimDecoderNewInternal`
- `image\WebPAnimDecoderReset`
- `image\WebPGetFeatures`
- `image\WebPGetFeaturesInternal`
- `image\WebPGetInfo`
- `image\WebPIDecGetRGB`
- `image\WebPIDecGetYUV`
- `image\WebPIDecGetYUVA`
- `image\stbi_zlib_decode_malloc_guesssize_headerflag`
- `image\stbi_zlib_decode_noheader_buffer`
- `image\stbi_zlib_decode_noheader_malloc`

<a id="family-decoding-incremental"></a>
### Frame and incremental decoding

- `image\WebPAnimDecoderGetNext`
- `image\WebPAnimDecoderHasMoreFrames`
- `image\WebPIAppend`
- `image\WebPIDecode`
- `image\WebPIDecodedArea`
- `image\WebPIDelete`
- `image\WebPINewDecoder`
- `image\WebPINewRGB`
- `image\WebPINewYUV`
- `image\WebPINewYUVA`
- `image\WebPIUpdate`
- `image\WebPInitDecBuffer`
- `image\WebPInitDecBufferInternal`
- `image\WebPInitDecoderConfig`
- `image\WebPInitDecoderConfigInternal`
- `image\WebPIsAlphaMode`
- `image\WebPIsPremultipliedMode`
- `image\WebPIsRGBMode`
- `image\spng_decode_row`
- `image\spng_decode_scanline`
- `image\stbi_load_gif_from_memory`

<a id="family-decoding-files"></a>
### Reading files and streams

- `image\SDL_LoadBMP` — Load a BMP image from a file.
- `image\SDL_LoadBMP_IO` — Load a BMP image from a seekable SDL data stream.
- `image\SDL_LoadPNG` — Load a PNG image from a file.
- `image\SDL_LoadPNG_IO` — Load a PNG image from a seekable SDL data stream.
- `image\SDL_LoadSurface` — Load a BMP or PNG image from a file.
- `image\SDL_LoadSurface_IO` — Load a BMP or PNG image from a seekable SDL data stream.
- `image\jd_prepare`
- `image\lodepng_decode24_file`
- `image\lodepng_decode32_file`
- `image\lodepng_decode_file`
- `image\lodepng_load_file`
- `image\stbi_load_16_from_callbacks`
- `image\stbi_load_from_callbacks`
- `image\stbi_load_from_file`
- `image\stbi_load_from_file_16`
- `image\stbi_loadf_from_callbacks`
- `image\stbi_loadf_from_file`

<a id="example-capi_2d369764c2d816c7"></a>
#### Example: `image\jd_prepare`

A 16-byte zero stream reaches EOF before an SOI marker and returns JDR_INP.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tjpgdec\capi_2d369764c2d816c7(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `jd` | Writable blank JDEC owned by this fixture. |
| `infunc` | Admitted synchronous C input callback that reads from dev, returns actual bytes consumed, and returns 0 at EOF; it never sends Message to obtain its return value. |
| `pool` | Properly aligned writable 4096-byte work pool. |
| `sz_pool` | `4096` — Actual pool byte capacity. |
| `dev` | Live fixture stream state for exactly 16 zero bytes, initially positioned at offset zero. |

Conditions of this example:

- Keep the callback, stream state and pool alive until the call returns; the expected error depends on reaching stream EOF, not on insufficient pool storage.
- Admit an explicit JRESULT ordinal observer; the saved return model is NativeValue.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx#L63) · [LMX test](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx#L85)

<a id="family-decoding-memory"></a>
### Decoding memory and reading pixels

- `image\SDL_ReadSurfacePixel` — Retrieves a single pixel from a surface.
- `image\SDL_ReadSurfacePixelFloat` — Retrieves a single pixel from a surface.
- `image\WebPAnimDecoderGetDemuxer`
- `image\WebPAnimDecoderOptionsInit`
- `image\WebPAnimDecoderOptionsInitInternal`
- `image\WebPDecode`
- `image\WebPDecodeARGB`
- `image\WebPDecodeARGBInto`
- `image\WebPDecodeBGR`
- `image\WebPDecodeBGRA`
- `image\WebPDecodeBGRAInto`
- `image\WebPDecodeBGRInto`
- `image\WebPDecodeRGB`
- `image\WebPDecodeRGBA`
- `image\WebPDecodeRGBAInto`
- `image\WebPDecodeRGBInto`
- `image\WebPDecodeYUV`
- `image\WebPDecodeYUVInto` — WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers.
- `image\WebPGetDecoderVersion`
- `image\WebPValidateDecoderConfig`
- `image\bmp_decode`
- `image\bmp_decode_trans` — Decode a BMP using "limited transparency"
- `image\cp_inflate`
- `image\cp_load_blank`
- `image\cp_load_indexed_png`
- `image\cp_load_indexed_png_mem`
- `image\cp_load_png`
- `image\cp_load_png_mem`
- `image\cp_load_png_wh`
- `image\jd_decomp`
- `image\lodepng_decode`
- `image\lodepng_decode24`
- `image\lodepng_decode32`
- `image\lodepng_decode_memory`
- `image\lodepng_decoder_settings_init`
- `image\lodepng_inflate`
- `image\njDecode`
- `image\nsgif_frame_decode` — Decodes a GIF frame.
- `image\qoi_decode`
- `image\spng_decode_chunks`
- `image\spng_decode_image`
- `image\spng_decoded_image_size`
- `image\stbi_load`
- `image\stbi_load_16`
- `image\stbi_load_16_from_memory`
- `image\stbi_load_from_memory`
- `image\stbi_loadf`
- `image\stbi_loadf_from_memory`
- `image\stbi_set_flip_vertically_on_load`
- `image\stbi_set_flip_vertically_on_load_thread`
- `image\stbi_set_unpremultiply_on_load`
- `image\stbi_set_unpremultiply_on_load_thread`
- `image\stbi_zlib_decode_buffer`
- `image\stbi_zlib_decode_malloc`
- `image\stbi_zlib_decode_malloc_guesssize`

<a id="example-capi_b4fa37c89c11a23d"></a>
#### Example: `image\WebPGetDecoderVersion`

The pinned retained decoder reports version 1.6.0, encoded as 67072.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_b4fa37c89c11a23d\invoke()
```

Conditions of this example:

- This test intentionally identifies the pinned vendored decoder; a different admitted system version requires a separately declared expected version.

The example check expects: `67072`.

[LMX example](../../docs/core_catalog/bindings/media_libwebp.help.lmx#L40) · [LMX test](../../docs/core_catalog/bindings/media_libwebp.help.lmx#L53)

<a id="example-capi_aaeba1d4aaa853bc"></a>
#### Example: `image\cp_inflate`

Inflate a single stored DEFLATE block containing the bytes abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_png\capi_aaeba1d4aaa853bc(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `in` | Readable bytes [1, 3, 0, 252, 255, 97, 98, 99]: final stored block, LEN = 3, complement 0xFFFC, payload abc. |
| `in_bytes` | `8` — Exact compressed byte count. |
| `out` | A writable native output buffer of exactly three bytes, initially all zero. |
| `out_bytes` | `3` — Output capacity in bytes. |

Conditions of this example:

- Keep both bounded buffers alive through the call; the fixture harness should also compare the decoded output with [97, 98, 99].

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx#L60) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx#L82)

<a id="example-capi_3d56ff4bdb00c6eb"></a>
#### Example: `image\qoi_decode`

Reject a 22-byte all-zero input as an invalid QOI header before allocating pixels.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_qoi\capi_3d56ff4bdb00c6eb(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `data` | Exactly 22 readable bytes, all zero. |
| `size` | `22` — Actual byte length of data. |
| `desc` | Writable live qoi_desc; its fields are not trusted after the rejected header. |
| `channels` | `4` — Request RGBA if input were valid. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_qoi.help.lmx#L59) · [LMX test](../../docs/core_catalog/bindings/graphics_qoi.help.lmx#L81)

<a id="example-capi_990f3d70ee3bd816"></a>
#### Example: `image\spng_decoded_image_size`

Request the RGBA8 byte count of a valid 1 by 1 PNG: the buffer requires 4 bytes.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `ctx` | Live decoding spng_ctx supplied with a complete valid 1x1 PNG fixture via spng_set_png_buffer. |
| `fmt` | `1` — SPNG_FMT_RGBA8 in the retained header. |
| `len` | Writable native size_t initialized to a sentinel. |

Conditions of this example:

- Keep the borrowed PNG input bytes alive until the context is freed.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/graphics_libspng.help.lmx#L56) · [LMX test](../../docs/core_catalog/bindings/graphics_libspng.help.lmx#L78)

<a id="family-decoding-container"></a>
### Image setup and buffer release

- `image\WebPFreeDecBuffer`
- `image\bmp_analyse` — Analyse a BMP prior to decoding.
- `image\gd_open_gif`
- `image\ico_analyse` — Analyse an ICO prior to decoding.
- `image\qoi_read`

[All operator groups](../operators.en.md) · [Images](image.en.md)
