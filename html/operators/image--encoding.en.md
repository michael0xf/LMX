# Encoding and writing

Encoding and writing — the cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 and stb libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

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

- `image\WebPAnimEncoderOptionsInit`
- `image\WebPAnimEncoderOptionsInitInternal`
- `image\WebPConfigInit`
- `image\WebPConfigInitInternal`
- `image\WebPConfigLosslessPreset`
- `image\WebPConfigPreset`
- `image\WebPMemoryWriterInit`
- `image\WebPPictureAlloc`
- `image\WebPPictureCopy`
- `image\WebPPictureCrop`
- `image\WebPPictureImportBGR`
- `image\WebPPictureImportBGRA`
- `image\WebPPictureImportBGRX`
- `image\WebPPictureImportRGB`
- `image\WebPPictureImportRGBA`
- `image\WebPPictureImportRGBX`
- `image\WebPPictureInit`
- `image\WebPPictureInitInternal`
- `image\WebPPictureRescale`
- `image\WebPPictureView`
- `image\WebPValidateConfig`
- `image\lodepng_compress_settings_init`
- `image\lodepng_decompress_settings_init`
- `image\lodepng_encoder_settings_init`

<a id="family-encoding-frames"></a>
### Encoding frame sequences

- `image\WebPAnimEncoderAdd`
- `image\WebPAnimEncoderAssemble`
- `image\WebPAnimEncoderDelete`
- `image\WebPAnimEncoderDeleteChunk`
- `image\WebPAnimEncoderGetChunk`
- `image\WebPAnimEncoderGetError`
- `image\WebPAnimEncoderNew`
- `image\WebPAnimEncoderNewInternal`
- `image\WebPAnimEncoderSetChunk`

<a id="family-encoding-memory"></a>
### Encoding to memory

- `image\WebPEncode`
- `image\WebPEncodeBGR`
- `image\WebPEncodeBGRA`
- `image\WebPEncodeLosslessBGR`
- `image\WebPEncodeLosslessBGRA`
- `image\WebPEncodeLosslessRGB`
- `image\WebPEncodeLosslessRGBA`
- `image\WebPEncodeRGB`
- `image\WebPEncodeRGBA`
- `image\WebPGetEncoderVersion`
- `image\lodepng_encode`
- `image\lodepng_encode24`
- `image\lodepng_encode24_file`
- `image\lodepng_encode32`
- `image\lodepng_encode32_file`
- `image\lodepng_encode_file`
- `image\lodepng_encode_memory`
- `image\lodepng_zlib_compress`
- `image\lodepng_zlib_decompress`
- `image\qoi_encode`
- `image\spng_encode_chunks`
- `image\spng_encode_image`
- `image\spng_encode_row`
- `image\spng_encode_scanline`
- `image\stb_compress_bc4_block`
- `image\stb_compress_bc5_block`
- `image\stb_compress_dxt_block`

<a id="family-encoding-output"></a>
### Writing files and streams

- `image\SDL_SaveBMP` — Save a surface to a file in BMP format.
- `image\SDL_SaveBMP_IO` — Save a surface to a seekable SDL data stream in BMP format.
- `image\SDL_SavePNG` — Save a surface to a file in PNG format.
- `image\SDL_SavePNG_IO` — Save a surface to a seekable SDL data stream in PNG format.
- `image\SDL_WriteSurfacePixel` — Writes a single pixel to a surface.
- `image\SDL_WriteSurfacePixelFloat` — Writes a single pixel to a surface.
- `image\WebPMemoryWrite`
- `image\WebPMemoryWriterClear`
- `image\cp_default_save_atlas`
- `image\cp_save_png`
- `image\cp_save_png_to_memory`
- `image\lodepng_save_file`
- `image\qoi_write`
- `image\stbi_flip_vertically_on_write`
- `image\stbi_write_bmp`
- `image\stbi_write_bmp_strided`
- `image\stbi_write_bmp_strided_to_func`
- `image\stbi_write_bmp_to_func`
- `image\stbi_write_hdr`
- `image\stbi_write_hdr_strided`
- `image\stbi_write_hdr_strided_to_func`
- `image\stbi_write_hdr_to_func`
- `image\stbi_write_jpg`
- `image\stbi_write_jpg_strided`
- `image\stbi_write_jpg_strided_to_func`
- `image\stbi_write_jpg_to_func`
- `image\stbi_write_png`
- `image\stbi_write_png_to_func`
- `image\stbi_write_tga`
- `image\stbi_write_tga_strided`
- `image\stbi_write_tga_strided_to_func`
- `image\stbi_write_tga_to_func`

<a id="family-encoding-picture"></a>
### Pixel preparation and distortion measurement

- `image\WebPBlendAlpha`
- `image\WebPCleanupTransparentArea`
- `image\WebPPictureARGBToYUVA`
- `image\WebPPictureARGBToYUVADithered`
- `image\WebPPictureDistortion`
- `image\WebPPictureFree`
- `image\WebPPictureHasTransparency`
- `image\WebPPictureIsView`
- `image\WebPPictureSharpARGBToYUVA`
- `image\WebPPictureSmartARGBToYUVA`
- `image\WebPPictureYUVAToARGB`
- `image\WebPPlaneDistortion`

<a id="family-encoding-deflate"></a>
### Compression and Huffman codes

- `image\lodepng_deflate`
- `image\lodepng_huffman_code_lengths`

<a id="family-encoding-paths"></a>
### Filename preparation

- `image\stbiw_convert_wchar_to_utf8`

[All operator groups](../operators.en.md) · [Images](image.en.md)
