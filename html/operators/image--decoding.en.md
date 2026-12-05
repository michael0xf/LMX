# Decoding and reading

Decoding and reading — the cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb and TJpgDec libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| gifdec | [Help](../../docs/core_catalog/bindings/graphics_gifdec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_gifdec.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_gifdec.lmx) |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_libspng.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_libspng.lmx) |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx) |
| QOI | [Help](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_qoi.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_qoi.lmx) |
| TJpgDec | [Help](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx) |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | [Catalog](../../docs/core_catalog/catalog/media_libwebp.lmx) |
| LibNSBMP | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3) | [Catalog](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx) |
| LibNSGIF | [Help](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3) | [Catalog](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-decoding"></a>
## Decoding and reading

- [`image\SDL_LoadBMP`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5560) — Load a BMP image from a file.
- [`image\SDL_LoadBMP_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5561) — Load a BMP image from a seekable SDL data stream.
- [`image\SDL_LoadPNG`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5568) — Load a PNG image from a file.
- [`image\SDL_LoadPNG_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5569) — Load a PNG image from a seekable SDL data stream.
- [`image\SDL_LoadSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5570) — Load a BMP or PNG image from a file.
- [`image\SDL_LoadSurface_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5571) — Load a BMP or PNG image from a seekable SDL data stream.
- [`image\SDL_ReadSurfacePixel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5727) — Retrieves a single pixel from a surface.
- [`image\SDL_ReadSurfacePixelFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5728) — Retrieves a single pixel from a surface.
- [`image\WebPAnimDecoderDelete`](../../docs/core_catalog/catalog/media_libwebp.lmx#L64)
- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/catalog/media_libwebp.lmx#L65)
- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/catalog/media_libwebp.lmx#L66)
- [`image\WebPAnimDecoderGetNext`](../../docs/core_catalog/catalog/media_libwebp.lmx#L67)
- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/catalog/media_libwebp.lmx#L68)
- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/catalog/media_libwebp.lmx#L69)
- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L70)
- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L71)
- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L72)
- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/catalog/media_libwebp.lmx#L73)
- [`image\WebPDecode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L94)
- [`image\WebPDecodeARGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L95)
- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L96)
- [`image\WebPDecodeBGR`](../../docs/core_catalog/catalog/media_libwebp.lmx#L97)
- [`image\WebPDecodeBGRA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L98)
- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L99)
- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L100)
- [`image\WebPDecodeRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L101)
- [`image\WebPDecodeRGBA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L102)
- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L103)
- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L104)
- [`image\WebPDecodeYUV`](../../docs/core_catalog/catalog/media_libwebp.lmx#L105)
- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/catalog/media_libwebp.lmx#L106) — WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers.
- [`image\WebPFreeDecBuffer`](../../docs/core_catalog/catalog/media_libwebp.lmx#L130)
- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L131)
- [`image\WebPGetFeatures`](../../docs/core_catalog/catalog/media_libwebp.lmx#L134)
- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L135)
- [`image\WebPGetInfo`](../../docs/core_catalog/catalog/media_libwebp.lmx#L136)
- [`image\WebPIAppend`](../../docs/core_catalog/catalog/media_libwebp.lmx#L138)
- [`image\WebPIDecGetRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L139)
- [`image\WebPIDecGetYUV`](../../docs/core_catalog/catalog/media_libwebp.lmx#L140)
- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L141)
- [`image\WebPIDecode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L142)
- [`image\WebPIDecodedArea`](../../docs/core_catalog/catalog/media_libwebp.lmx#L143)
- [`image\WebPIDelete`](../../docs/core_catalog/catalog/media_libwebp.lmx#L144)
- [`image\WebPINewDecoder`](../../docs/core_catalog/catalog/media_libwebp.lmx#L145)
- [`image\WebPINewRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L146)
- [`image\WebPINewYUV`](../../docs/core_catalog/catalog/media_libwebp.lmx#L147)
- [`image\WebPINewYUVA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L148)
- [`image\WebPIUpdate`](../../docs/core_catalog/catalog/media_libwebp.lmx#L149)
- [`image\WebPInitDecBuffer`](../../docs/core_catalog/catalog/media_libwebp.lmx#L150)
- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L151)
- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/catalog/media_libwebp.lmx#L152)
- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L153)
- [`image\WebPIsAlphaMode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L154)
- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L155)
- [`image\WebPIsRGBMode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L156)
- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/catalog/media_libwebp.lmx#L205)
- [`image\bmp_analyse`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L41) — Analyse a BMP prior to decoding.
- [`image\bmp_decode`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L47)
- [`image\bmp_decode_trans`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L48) — Decode a BMP using "limited transparency"
- [`image\cp_inflate`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L75)
- [`image\cp_load_blank`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L76)
- [`image\cp_load_indexed_png`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L77)
- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L78)
- [`image\cp_load_png`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L79)
- [`image\cp_load_png_mem`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L80)
- [`image\cp_load_png_wh`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L81)
- [`image\gd_open_gif`](../../docs/core_catalog/catalog/graphics_gifdec.lmx#L46)
- [`image\ico_analyse`](../../docs/core_catalog/catalog/netsurf_extra_libnsbmp.lmx#L50) — Analyse an ICO prior to decoding.
- [`image\jd_decomp`](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx#L42)
- [`image\jd_prepare`](../../docs/core_catalog/catalog/graphics_tjpgdec.lmx#L43)
- [`image\lodepng_decode`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L81)
- [`image\lodepng_decode24`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L82)
- [`image\lodepng_decode24_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L83)
- [`image\lodepng_decode32`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L84)
- [`image\lodepng_decode32_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L85)
- [`image\lodepng_decode_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L86)
- [`image\lodepng_decode_memory`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L87)
- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L88)
- [`image\lodepng_inflate`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L105)
- [`image\lodepng_load_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L114)
- [`image\njDecode`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L53)
- [`image\nsgif_frame_decode`](../../docs/core_catalog/catalog/netsurf_extra_libnsgif.lmx#L50) — Decodes a GIF frame.
- [`image\qoi_decode`](../../docs/core_catalog/catalog/graphics_qoi.lmx#L46)
- [`image\qoi_read`](../../docs/core_catalog/catalog/graphics_qoi.lmx#L48)
- [`image\spng_decode_chunks`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L50)
- [`image\spng_decode_image`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L51)
- [`image\spng_decode_row`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L52)
- [`image\spng_decode_scanline`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L53)
- [`image\spng_decoded_image_size`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L54)
- [`image\stbcc_query_grid_open`](../../docs/core_catalog/catalog/base_stb.lmx#L612)
- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/catalog/base_stb.lmx#L930)
- [`image\stbi_load`](../../docs/core_catalog/catalog/base_stb.lmx#L955)
- [`image\stbi_load_16`](../../docs/core_catalog/catalog/base_stb.lmx#L956)
- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L957)
- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L958)
- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L959)
- [`image\stbi_load_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L960)
- [`image\stbi_load_from_file_16`](../../docs/core_catalog/catalog/base_stb.lmx#L961)
- [`image\stbi_load_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L962)
- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L963)
- [`image\stbi_loadf`](../../docs/core_catalog/catalog/base_stb.lmx#L964)
- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L965)
- [`image\stbi_loadf_from_file`](../../docs/core_catalog/catalog/base_stb.lmx#L966)
- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/catalog/base_stb.lmx#L967)
- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/catalog/base_stb.lmx#L969)
- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/catalog/base_stb.lmx#L970)
- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/catalog/base_stb.lmx#L971)
- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/catalog/base_stb.lmx#L972)
- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/catalog/base_stb.lmx#L998)
- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/catalog/base_stb.lmx#L999)
- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/catalog/base_stb.lmx#L1000)
- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/catalog/base_stb.lmx#L1001)
- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/catalog/base_stb.lmx#L1002)
- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/catalog/base_stb.lmx#L1003)

<a id="example-capi_aaeba1d4aaa853bc"></a>
### Example: `image\cp_inflate`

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

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx)

<a id="example-capi_990f3d70ee3bd816"></a>
### Example: `image\spng_decoded_image_size`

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

[Example and result check](../../docs/core_catalog/bindings/graphics_libspng.help.lmx)

<a id="example-capi_3d56ff4bdb00c6eb"></a>
### Example: `image\qoi_decode`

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

[Example and result check](../../docs/core_catalog/bindings/graphics_qoi.help.lmx)

<a id="example-capi_2d369764c2d816c7"></a>
### Example: `image\jd_prepare`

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

[Example and result check](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lmx)

<a id="example-capi_b4fa37c89c11a23d"></a>
### Example: `image\WebPGetDecoderVersion`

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

[Example and result check](../../docs/core_catalog/bindings/media_libwebp.help.lmx)

[All operator groups](../operators.en.md) · [Images](image.en.md)
