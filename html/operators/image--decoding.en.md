# Decoding and reading

Decoding and reading — the cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb and TJpgDec libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `idec`, `dec_options`, `info`, `features` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `data`, `data_size`, `buffer`, `len`, `ibuffer`, `ilen` | Encoded input bytes and length. For spng_decode_image/row, len is output capacity; spng_decoded_image_size writes the required size there. |
| `outlen`, `obuffer`, `olen`, `u`, `v`, `a` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `width`, `height` | Pixel width/height: information queries and decoding fill them; cp_load_blank takes desired blank-image dimensions. |
| `stride`, `uv_stride`, `a_stride` | Byte row stride of pixels or a plane. GetRGB/GetYUV returns stride with decoded-data addresses; Into/New takes supplied-storage stride. |
| `initial_size`, `parse_header` | Initial allocation capacity and whether a zlib header is present. |
| `last_y` | Number of decoded rows currently available in the output buffer. |
| `webp_data` | Input WebP-animation byte-array description. |
| `arg1`, `arg2`, `arg3`, `arg4` | WebPAnimDecoderNewInternal takes WebP data, options and ABI version. WebPGetFeaturesInternal takes input bytes, byte count, output features and ABI version, in arg1…arg4 order. |

- [`image\WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1439)
- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1463)
- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1502)
- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1515)
- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1554)
- [`image\WebPGetFeatures`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2375)
- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2389)
- [`image\WebPGetInfo`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2404)
- [`image\WebPIDecGetRGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2433)
- [`image\WebPIDecGetYUV`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2449)
- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2468)
- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/base_stb.lm3#L4323)
- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/base_stb.lm3#L4339)
- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/base_stb.lm3#L4354)

<a id="family-decoding-incremental"></a>
### Frame and incremental decoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `output_buffer` | For WebPINewDecoder, a WebPDecBuffer description; for WebPINewRGB, pixel storage with the specified capacity and row stride. |
| `ctx`, `dec`, `idec`, `config` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `data`, `data_size` | For Append, new bytes; for Update, the entire available stream prefix. data_size is its current length. |
| `buffer`, `len` | For stbi_load_gif_from_memory, GIF bytes and length. WebPInitDecBuffer initializes buffer; spng_decode_row/scanline len is output-row capacity. |
| `buf`, `timestamp` | WebPAnimDecoderGetNext returns the frame address and end-of-frame display time in milliseconds. The decoder owns the buffer. |
| `left`, `top`, `width`, `height` | Output position and dimensions of the decoded region. |
| `x`, `y`, `z`, `delays`, `comp`, `req_comp` | For stbi_load_gif_from_memory: output width, height, frame count and millisecond frame delays; comp reports source channels and req_comp selects output channels. |
| `out`, `output_buffer_size`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `a_size` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `csp`, `mode` | Output channel count/layout. stbi channels_in_file/comp returns source-file channels; desired_channels/req_comp requests output channels. bitdepth gives bits per component. |
| `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `a_stride` | Byte row stride of pixels or a plane. GetRGB/GetYUV returns stride with decoded-data addresses; Into/New takes supplied-storage stride. |
| `arg1`, `arg2` | In WebPInitDecBufferInternal/WebPInitDecoderConfigInternal, arg1 receives the buffer/configuration description; arg2 is the decoder ABI version. |

- [`image\WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1476)
- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1490)
- [`image\WebPIAppend`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2419)
- [`image\WebPIDecode`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2489)
- [`image\WebPIDecodedArea`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2503)
- [`image\WebPIDelete`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2519)
- [`image\WebPINewDecoder`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2531)
- [`image\WebPINewRGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2543)
- [`image\WebPINewYUV`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2558)
- [`image\WebPINewYUVA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2578)
- [`image\WebPIUpdate`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2601)
- [`image\WebPInitDecBuffer`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2615)
- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2627)
- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2640)
- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2652)
- [`image\WebPIsAlphaMode`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2665)
- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2677)
- [`image\WebPIsRGBMode`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2689)
- [`image\spng_decode_row`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L650)
- [`image\spng_decode_scanline`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L664)
- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3835)

<a id="family-decoding-files"></a>
### Reading files and streams

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `f`, `file`, `filename`, `src`, `clbk`, `user`, `closeio` | File, stream or read callbacks; user is passed to callbacks, and closeio controls closing the stream after loading. |
| `jd` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `out`, `outsize` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `w`, `h` | Pixel width/height: information queries and decoding fill them; cp_load_blank takes desired blank-image dimensions. |
| `channels_in_file`, `desired_channels`, `bitdepth`, `colortype` | Output channel count/layout. stbi channels_in_file/comp returns source-file channels; desired_channels/req_comp requests output channels. bitdepth gives bits per component. |
| `x`, `y` | Output image dimensions in stbi_load*. |
| `infunc`, `dev`, `pool`, `sz_pool` | JPEG input callback, its context and workspace with byte size. Keep pool alive while decoder jd uses it. |

- [`image\SDL_LoadBMP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51459) — Load a BMP image from a file.
- [`image\SDL_LoadBMP_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51471) — Load a BMP image from a seekable SDL data stream.
- [`image\SDL_LoadPNG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51550) — Load a PNG image from a file.
- [`image\SDL_LoadPNG_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51562) — Load a PNG image from a seekable SDL data stream.
- [`image\SDL_LoadSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51575) — Load a BMP or PNG image from a file.
- [`image\SDL_LoadSurface_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51587) — Load a BMP or PNG image from a seekable SDL data stream.
- [`image\jd_prepare`](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3#L41)
- [`image\lodepng_decode24_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1142)
- [`image\lodepng_decode32_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1173)
- [`image\lodepng_decode_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1188)
- [`image\lodepng_load_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1586)
- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L3735)
- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L3769)
- [`image\stbi_load_from_file`](../../docs/core_catalog/bindings/base_stb.lm3#L3786)
- [`image\stbi_load_from_file_16`](../../docs/core_catalog/bindings/base_stb.lm3#L3802)
- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L3870)
- [`image\stbi_loadf_from_file`](../../docs/core_catalog/bindings/base_stb.lm3#L3887)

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `state`, `dec`, `jd`, `bmp`, `gif`, `config`, `dec_options`, `desc`, `settings` | Decoder state, settings or output image description. Init prepares settings; Decode uses prepared state. |
| `data`, `data_size`, `buffer`, `len`, `in`, `insize`, `ibuffer`, `ilen`, `jpeg`, `png_data`, `png_length`, `in_bytes`, `size` | Encoded input bytes and length. For spng_decode_image/row, len is output capacity; spng_decoded_image_size writes the required size there. |
| `out`, `outsize`, `outlen`, `obuffer`, `olen`, `output_buffer`, `output_buffer_size`, `out_bytes`, `luma`, `luma_size`, `u`, `u_size`, `v`, `v_size`, `a`, `bitmap` | Decoded result: supplied storage or an output pointer to allocated memory. Into/New *_size and olen bounds supplied storage in bytes; outsize/outlen returns allocated result size. |
| `width`, `height`, `w`, `h` | Pixel width/height: information queries and decoding fill them; cp_load_blank takes desired blank-image dimensions. |
| `channels`, `channels_in_file`, `desired_channels`, `bitdepth`, `colortype`, `fmt` | Output channel count/layout. stbi channels_in_file/comp returns source-file channels; desired_channels/req_comp requests output channels. bitdepth gives bits per component. |
| `stride`, `output_stride`, `luma_stride`, `u_stride`, `v_stride`, `uv_stride` | Byte row stride of pixels or a plane. GetRGB/GetYUV returns stride with decoded-data addresses; Into/New takes supplied-storage stride. |
| `filename`, `file_name` | File, stream or read callbacks; user is passed to callbacks, and closeio controls closing the stream after loading. |
| `initial_size` | Initial allocation capacity and whether a zlib header is present. |
| `surface`, `r`, `g`, `b` | SDL surface and output pixel components; a receives alpha. |
| `x`, `y` | In SDL_ReadSurfacePixel, pixel coordinates; in stbi_load*, output image width and height. |
| `frame`, `transparent_colour` | GIF frame index to decode or color used for transparent BMP pixels. |
| `outfunc`, `scale` | JPEG-block output callback and decoded-image downscaling factor. |
| `flags`, `flag_true_if_should_flip`, `flag_true_if_should_unpremultiply` | Decode flags and stb_image vertical-flip/unpremultiply settings. |
| `arg1`, `arg2` | In WebPAnimDecoderOptionsInitInternal: arg1 receives animation options; arg2 is the ABI version. |

- [`image\SDL_ReadSurfacePixel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52703) — Retrieves a single pixel from a surface.
- [`image\SDL_ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52721) — Retrieves a single pixel from a surface.
- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1451)
- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1529)
- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1541)
- [`image\WebPDecode`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1830)
- [`image\WebPDecodeARGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1844)
- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1859)
- [`image\WebPDecodeBGR`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1875)
- [`image\WebPDecodeBGRA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1890)
- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1905)
- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1921)
- [`image\WebPDecodeRGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1937)
- [`image\WebPDecodeRGBA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1952)
- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1967)
- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1983)
- [`image\WebPDecodeYUV`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1999)
- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2018) — WebPDecodeYUVInto() is a variant of WebPDecodeYUV() that operates directly into pre-allocated luma/chroma plane buffers.
- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1307)
- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3332)
- [`image\bmp_decode`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L117)
- [`image\bmp_decode_trans`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L129) — Decode a BMP using "limited transparency"
- [`image\cp_inflate`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L218)
- [`image\cp_load_blank`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L233)
- [`image\cp_load_indexed_png`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L246)
- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L258)
- [`image\cp_load_png`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L271)
- [`image\cp_load_png_mem`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L283)
- [`image\cp_load_png_wh`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L296)
- [`image\jd_decomp`](../../docs/core_catalog/bindings/graphics_tjpgdec.lm3#L27)
- [`image\lodepng_decode`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1109)
- [`image\lodepng_decode24`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1126)
- [`image\lodepng_decode32`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1157)
- [`image\lodepng_decode_memory`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1205)
- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1223)
- [`image\lodepng_inflate`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1466)
- [`image\njDecode`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L81)
- [`image\nsgif_frame_decode`](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.lm3#L187) — Decodes a GIF frame.
- [`image\qoi_decode`](../../docs/core_catalog/bindings/graphics_qoi.lm3#L45)
- [`image\spng_decode_chunks`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L622)
- [`image\spng_decode_image`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L634)
- [`image\spng_decoded_image_size`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L678)
- [`image\stbi_load`](../../docs/core_catalog/bindings/base_stb.lm3#L3703)
- [`image\stbi_load_16`](../../docs/core_catalog/bindings/base_stb.lm3#L3719)
- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3752)
- [`image\stbi_load_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3818)
- [`image\stbi_loadf`](../../docs/core_catalog/bindings/base_stb.lm3#L3854)
- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/bindings/base_stb.lm3#L3903)
- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/base_stb.lm3#L3920)
- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/base_stb.lm3#L3932)
- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/base_stb.lm3#L3944)
- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/base_stb.lm3#L3956)
- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/base_stb.lm3#L4279)
- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/base_stb.lm3#L4294)
- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/base_stb.lm3#L4308)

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `bmp`, `ico` | BMP or ICO-container description filled by input analysis. |
| `data`, `size` | BMP/ICO input bytes and length. |
| `fname`, `filename` | GIF/QOI filename to load. |
| `desc`, `channels` | Output QOI description and requested channel count. |
| `buffer` | Decoded-buffer description whose storage WebPFreeDecBuffer releases. |

- [`image\WebPFreeDecBuffer`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2363)
- [`image\bmp_analyse`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L90) — Analyse a BMP prior to decoding.
- [`image\gd_open_gif`](../../docs/core_catalog/bindings/graphics_gifdec.lm3#L100)
- [`image\ico_analyse`](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.lm3#L154) — Analyse an ICO prior to decoding.
- [`image\qoi_read`](../../docs/core_catalog/bindings/graphics_qoi.lm3#L74)

[All operator groups](../operators.en.md) · [Images](image.en.md)
