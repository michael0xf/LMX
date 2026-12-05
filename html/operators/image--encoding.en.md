# Encoding and writing

Encoding and writing — the cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | PNG processing and DEFLATE decompression. |
| libspng | [Help](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Decode and encode PNG data with explicit contexts and checked output sizes. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| QOI | [Help](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_qoi.lm3) | Encode and decode Quite OK Image data; successful decoding returns an owned pixel buffer. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-encoding"></a>
## Encoding and writing

An encoder receives pixels with known dimensions and format and produces encoded bytes. Set quality, compression and filtering before encoding; the output can be a file, a buffer or a stream of chunks.

For example, a row of two RGBA8 pixels contains eight input bytes. Supply width 2, height 1 and the matching format; the encoder reports the encoded output length.

<a id="family-encoding-settings"></a>
### Encoder configuration

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `config`, `enc_options`, `settings`, `picture`, `writer` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `rgb`, `rgba`, `bgr`, `bgra`, `rgbx`, `bgrx` | Input image, row or block pixels. RGB/BGR/RGBA specifies channel order/count; stb block compressors take a 4 × 4 pixel block. |
| `width`, `height` | Image dimensions in pixels. |
| `rgb_stride`, `rgba_stride`, `bgr_stride`, `bgra_stride`, `rgbx_stride`, `bgrx_stride` | Byte distance between pixel-row starts. |
| `src`, `dst` | Source/destination WebPPicture: Copy copies pixels; View describes a region of the source image. |
| `left`, `top` | Top-left corner of the selected image region. |
| `preset`, `quality`, `level` | Preset, WebP quality from 0 to 100 and lossless preset level from 0 to 9. |
| `arg1`, `arg2`, `arg3`, `arg4` | WebPConfigInitInternal: config, preset, quality, ABI version. In WebPAnimEncoderOptionsInitInternal/WebPPictureInitInternal, arg1 is the description to initialize and arg2 is the ABI version. |

- [`image\WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1674)
- [`image\WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1686)
- [`image\WebPConfigInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1739)
- [`image\WebPConfigInitInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1751)
- [`image\WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1766)
- [`image\WebPConfigPreset`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1779)
- [`image\WebPMemoryWriterInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2739)
- [`image\WebPPictureAlloc`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3031)
- [`image\WebPPictureCopy`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3043)
- [`image\WebPPictureCrop`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3056)
- [`image\WebPPictureImportBGR`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3111)
- [`image\WebPPictureImportBGRA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3125)
- [`image\WebPPictureImportBGRX`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3139)
- [`image\WebPPictureImportRGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3153)
- [`image\WebPPictureImportRGBA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3167)
- [`image\WebPPictureImportRGBX`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3181)
- [`image\WebPPictureInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3195)
- [`image\WebPPictureInitInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3207)
- [`image\WebPPictureRescale`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3232)
- [`image\WebPPictureView`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3270)
- [`image\WebPValidateConfig`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3320)
- [`image\lodepng_compress_settings_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1051)
- [`image\lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1235)
- [`image\lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1377)

<a id="family-encoding-frames"></a>
### Encoding frame sequences

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `config`, `enc_options`, `enc` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `width`, `height` | Image dimensions in pixels. |
| `frame`, `timestamp_ms` | Next frame pixels and display-start time in milliseconds. A final Add with a null frame pointer sets animation end time. |
| `webp_data` | Output description of assembled WebP bytes. |
| `fourcc`, `chunk_data`, `copy_data` | Chunk code, bytes and copy choice. With copy_data = 0, keep source storage available to the container. |
| `arg1`, `arg2`, `arg3`, `arg4` | In WebPAnimEncoderNewInternal: width, height, animation options and ABI version. |

- [`image\WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1566)
- [`image\WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1581)
- [`image\WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1594)
- [`image\WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1606)
- [`image\WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1619)
- [`image\WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1633)
- [`image\WebPAnimEncoderNew`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1645)
- [`image\WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1659)
- [`image\WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1699)

<a id="family-encoding-memory"></a>
### Encoding to memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `config`, `settings`, `state`, `ctx`, `picture`, `desc` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `image`, `img`, `data`, `rgb`, `rgba`, `bgr`, `bgra`, `row`, `scanline`, `src_r_one_byte_per_pixel`, `src_rg_two_byte_per_pixel`, `src_rgba_four_bytes_per_pixel` | Input image, row or block pixels. RGB/BGR/RGBA specifies channel order/count; stb block compressors take a 4 × 4 pixel block. |
| `width`, `height`, `w`, `h` | Image dimensions in pixels. |
| `stride` | Byte distance between pixel-row starts. |
| `out`, `output`, `outsize`, `out_len` | Output addresses for allocated storage and result length. WebPEncodeRGB* returns the length directly; QOI writes it to out_len. |
| `dest` | stb output block: 8 bytes for BC4/DXT1 and 16 bytes for BC5/DXT5. alpha selects DXT1 versus DXT5. |
| `in`, `insize` | zlib input bytes and length for compression/decompression. |
| `len`, `fmt`, `flags` | spng input byte length, pixel format and encoding flags. |
| `filename` | Output filename for lodepng _file variants. |
| `quality_factor`, `bitdepth`, `colortype`, `alpha`, `mode` | WebP quality 0…100, PNG color type/bit depth, or block-compressor mode/alpha setting. |

- [`image\WebPEncode`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2206)
- [`image\WebPEncodeBGR`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2219)
- [`image\WebPEncodeBGRA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2236)
- [`image\WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2253)
- [`image\WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2269)
- [`image\WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2285)
- [`image\WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2301)
- [`image\WebPEncodeRGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2317)
- [`image\WebPEncodeRGBA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2334)
- [`image\WebPGetEncoderVersion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1319)
- [`image\lodepng_encode`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1263)
- [`image\lodepng_encode24`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1280)
- [`image\lodepng_encode24_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1296)
- [`image\lodepng_encode32`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1311)
- [`image\lodepng_encode32_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1327)
- [`image\lodepng_encode_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1342)
- [`image\lodepng_encode_memory`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1359)
- [`image\lodepng_zlib_compress`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1708)
- [`image\lodepng_zlib_decompress`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1724)
- [`image\qoi_encode`](../../docs/core_catalog/bindings/graphics_qoi.lm3#L60)
- [`image\spng_encode_chunks`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L692)
- [`image\spng_encode_image`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L704)
- [`image\spng_encode_row`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L720)
- [`image\spng_encode_scanline`](../../docs/core_catalog/bindings/graphics_libspng.lm3#L734)
- [`image\stb_compress_bc4_block`](../../docs/core_catalog/bindings/base_stb.lm3#L2583)
- [`image\stb_compress_bc5_block`](../../docs/core_catalog/bindings/base_stb.lm3#L2596)
- [`image\stb_compress_dxt_block`](../../docs/core_catalog/bindings/base_stb.lm3#L2609)

<a id="family-encoding-output"></a>
### Writing files and streams

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `data` | For stbi_write*/qoi_write, input pixels; for WebPMemoryWrite, an encoded byte chunk appended to the writer. |
| `picture`, `writer` | WebPPicture whose custom_ptr points to a WebPMemoryWriter; writer accumulates bytes and is released with Clear. |
| `surface` | SDL surface saved as an image or modified through WriteSurfacePixel. |
| `desc` | Encoder settings, PNG/WebP state, picture and output accumulator. Use the corresponding Init before filling fields. |
| `img` | Input image, row or block pixels. RGB/BGR/RGBA specifies channel order/count; stb block compressors take a 4 × 4 pixel block. |
| `w`, `h` | Image dimensions in pixels. |
| `stride_in_bytes` | Byte distance between pixel-row starts. |
| `file`, `file_name`, `filename`, `dst`, `func`, `context`, `closeio` | Output file/stream or write callback with context data. closeio controls closing the stream after writing. |
| `buffer`, `buffersize`, `data_size` | Encoded file bytes and length for lodepng_save_file; WebPMemoryWrite data_size is the chunk length accumulated by the writer. |
| `x`, `y`, `r`, `g`, `b`, `a` | In SDL_WriteSurfacePixel, x/y is a position and r/g/b/a is the pixel color. In stbi_write_jpg, x/y is image dimensions. |
| `comp`, `quality`, `flip_boolean` | Channel count, JPEG quality and vertical-flip setting before writing. |
| `out_path_image`, `out_path_atlas_txt`, `atlas`, `imgs`, `img_count`, `names` | Atlas image/description paths, atlas pixels and sprite-description array with count/names. |

- [`image\SDL_SaveBMP`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53777) — Save a surface to a file in BMP format.
- [`image\SDL_SaveBMP_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53790) — Save a surface to a seekable SDL data stream in BMP format.
- [`image\SDL_SavePNG`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53833) — Save a surface to a file in PNG format.
- [`image\SDL_SavePNG_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53846) — Save a surface to a seekable SDL data stream in PNG format.
- [`image\SDL_WriteSurfacePixel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57119) — Writes a single pixel to a surface.
- [`image\SDL_WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57137) — Writes a single pixel to a surface.
- [`image\WebPMemoryWrite`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2713)
- [`image\WebPMemoryWriterClear`](../../docs/core_catalog/bindings/media_libwebp.lm3#L2727)
- [`image\cp_default_save_atlas`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L153)
- [`image\cp_save_png`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L339)
- [`image\cp_save_png_to_memory`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L352)
- [`image\lodepng_save_file`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1628)
- [`image\qoi_write`](../../docs/core_catalog/bindings/graphics_qoi.lm3#L88)
- [`image\stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/base_stb.lm3#L3419)
- [`image\stbi_write_bmp`](../../docs/core_catalog/bindings/base_stb.lm3#L3968)
- [`image\stbi_write_bmp_strided`](../../docs/core_catalog/bindings/base_stb.lm3#L3984)
- [`image\stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4001)
- [`image\stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4019)
- [`image\stbi_write_hdr`](../../docs/core_catalog/bindings/base_stb.lm3#L4036)
- [`image\stbi_write_hdr_strided`](../../docs/core_catalog/bindings/base_stb.lm3#L4052)
- [`image\stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4069)
- [`image\stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4087)
- [`image\stbi_write_jpg`](../../docs/core_catalog/bindings/base_stb.lm3#L4104)
- [`image\stbi_write_jpg_strided`](../../docs/core_catalog/bindings/base_stb.lm3#L4121)
- [`image\stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4139)
- [`image\stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4158)
- [`image\stbi_write_png`](../../docs/core_catalog/bindings/base_stb.lm3#L4176)
- [`image\stbi_write_png_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4193)
- [`image\stbi_write_tga`](../../docs/core_catalog/bindings/base_stb.lm3#L4211)
- [`image\stbi_write_tga_strided`](../../docs/core_catalog/bindings/base_stb.lm3#L4227)
- [`image\stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4244)
- [`image\stbi_write_tga_to_func`](../../docs/core_catalog/bindings/base_stb.lm3#L4262)

<a id="family-encoding-picture"></a>
### Pixel preparation and distortion measurement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `metric_type`, `type`, `distortion`, `result` | Metric: 0 is PSNR, 1 SSIM, 2 LSIM. PictureDistortion writes five dB scores: B, G, R, A and overall. PlaneDistortion writes raw distortion and the derived result score. |
| `x_step` | Byte distance between consecutive compared samples within a row. |
| `picture` | WebP picture to convert, inspect for transparency or release pixel storage. |
| `background_rgb`, `colorspace`, `arg2`, `dithering` | RGB background for alpha blending, YUVA format and dithering strength. WebPPictureARGBToYUVA names its format arg2. |
| `src`, `ref`, `src_stride`, `ref_stride`, `width`, `height` | Test/reference pixels, byte row strides, dimensions and spacing between compared samples. |

- [`image\WebPBlendAlpha`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1714)
- [`image\WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1727)
- [`image\WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3004)
- [`image\WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3017)
- [`image\WebPPictureDistortion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3072)
- [`image\WebPPictureFree`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3087)
- [`image\WebPPictureHasTransparency`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3099)
- [`image\WebPPictureIsView`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3220)
- [`image\WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3246)
- [`image\WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3258)
- [`image\WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3287)
- [`image\WebPPlaneDistortion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L3299)

<a id="family-encoding-deflate"></a>
### Compression and Huffman codes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `in`, `insize`, `settings` | Input bytes, length and DEFLATE settings. |
| `out`, `outsize` | Addresses of the output-buffer pointer and its size. |
| `frequencies`, `numcodes`, `lengths`, `maxbitlen` | Symbol frequencies, code count, output code lengths and maximum permitted bit length. |

- [`image\lodepng_deflate`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1247)
- [`image\lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1451)

<a id="family-encoding-paths"></a>
### Filename preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `input` | Input wchar_t string. |
| `buffer`, `bufferlen` | UTF-8 output buffer and byte capacity. |

- [`image\stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/base_stb.lm3#L4771)

[All operator groups](../operators.en.md) · [Images](image.en.md)
