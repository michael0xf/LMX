# Кодирование и запись

Кодирование и запись — библиотеки cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_libspng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_libspng.lmx) |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_qoi.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_qoi.lmx) |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | [Каталог](../../docs/core_catalog/catalog/media_libwebp.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-encoding"></a>
## Кодирование и запись

- [`image\SDL_SaveBMP`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5851) — Сохранить поверхность в файл BMP.
- [`image\SDL_SaveBMP_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5852) — Сохранить поверхность в формате BMP в поток SDL с поддержкой перемещения позиции.
- [`image\SDL_SavePNG`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5856) — Сохранить поверхность в файл PNG.
- [`image\SDL_SavePNG_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5857) — Сохранить поверхность в формате PNG в поток SDL с поддержкой перемещения позиции.
- [`image\SDL_WriteSurfacePixel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6178) — Записать один пиксель поверхности.
- [`image\SDL_WriteSurfacePixelFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6179) — Записать один пиксель поверхности.
- [`image\WebPAnimEncoderAdd`](../../docs/core_catalog/catalog/media_libwebp.lmx#L74)
- [`image\WebPAnimEncoderAssemble`](../../docs/core_catalog/catalog/media_libwebp.lmx#L75)
- [`image\WebPAnimEncoderDelete`](../../docs/core_catalog/catalog/media_libwebp.lmx#L76)
- [`image\WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L77)
- [`image\WebPAnimEncoderGetChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L78)
- [`image\WebPAnimEncoderGetError`](../../docs/core_catalog/catalog/media_libwebp.lmx#L79)
- [`image\WebPAnimEncoderNew`](../../docs/core_catalog/catalog/media_libwebp.lmx#L80)
- [`image\WebPAnimEncoderNewInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L81)
- [`image\WebPAnimEncoderOptionsInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L82)
- [`image\WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L83)
- [`image\WebPAnimEncoderSetChunk`](../../docs/core_catalog/catalog/media_libwebp.lmx#L84)
- [`image\WebPBlendAlpha`](../../docs/core_catalog/catalog/media_libwebp.lmx#L85)
- [`image\WebPCleanupTransparentArea`](../../docs/core_catalog/catalog/media_libwebp.lmx#L86)
- [`image\WebPConfigInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L87)
- [`image\WebPConfigInitInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L88)
- [`image\WebPConfigLosslessPreset`](../../docs/core_catalog/catalog/media_libwebp.lmx#L89)
- [`image\WebPConfigPreset`](../../docs/core_catalog/catalog/media_libwebp.lmx#L90)
- [`image\WebPEncode`](../../docs/core_catalog/catalog/media_libwebp.lmx#L120)
- [`image\WebPEncodeBGR`](../../docs/core_catalog/catalog/media_libwebp.lmx#L121)
- [`image\WebPEncodeBGRA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L122)
- [`image\WebPEncodeLosslessBGR`](../../docs/core_catalog/catalog/media_libwebp.lmx#L123)
- [`image\WebPEncodeLosslessBGRA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L124)
- [`image\WebPEncodeLosslessRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L125)
- [`image\WebPEncodeLosslessRGBA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L126)
- [`image\WebPEncodeRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L127)
- [`image\WebPEncodeRGBA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L128)
- [`image\WebPGetEncoderVersion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L133)
- [`image\WebPMemoryWrite`](../../docs/core_catalog/catalog/media_libwebp.lmx#L158)
- [`image\WebPMemoryWriterClear`](../../docs/core_catalog/catalog/media_libwebp.lmx#L159)
- [`image\WebPMemoryWriterInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L160)
- [`image\WebPPictureARGBToYUVA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L180)
- [`image\WebPPictureARGBToYUVADithered`](../../docs/core_catalog/catalog/media_libwebp.lmx#L181)
- [`image\WebPPictureAlloc`](../../docs/core_catalog/catalog/media_libwebp.lmx#L182)
- [`image\WebPPictureCopy`](../../docs/core_catalog/catalog/media_libwebp.lmx#L183)
- [`image\WebPPictureCrop`](../../docs/core_catalog/catalog/media_libwebp.lmx#L184)
- [`image\WebPPictureDistortion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L185)
- [`image\WebPPictureFree`](../../docs/core_catalog/catalog/media_libwebp.lmx#L186)
- [`image\WebPPictureHasTransparency`](../../docs/core_catalog/catalog/media_libwebp.lmx#L187)
- [`image\WebPPictureImportBGR`](../../docs/core_catalog/catalog/media_libwebp.lmx#L188)
- [`image\WebPPictureImportBGRA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L189)
- [`image\WebPPictureImportBGRX`](../../docs/core_catalog/catalog/media_libwebp.lmx#L190)
- [`image\WebPPictureImportRGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L191)
- [`image\WebPPictureImportRGBA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L192)
- [`image\WebPPictureImportRGBX`](../../docs/core_catalog/catalog/media_libwebp.lmx#L193)
- [`image\WebPPictureInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L194)
- [`image\WebPPictureInitInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L195)
- [`image\WebPPictureIsView`](../../docs/core_catalog/catalog/media_libwebp.lmx#L196)
- [`image\WebPPictureRescale`](../../docs/core_catalog/catalog/media_libwebp.lmx#L197)
- [`image\WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L198)
- [`image\WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/catalog/media_libwebp.lmx#L199)
- [`image\WebPPictureView`](../../docs/core_catalog/catalog/media_libwebp.lmx#L200)
- [`image\WebPPictureYUVAToARGB`](../../docs/core_catalog/catalog/media_libwebp.lmx#L201)
- [`image\WebPPlaneDistortion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L202)
- [`image\WebPValidateConfig`](../../docs/core_catalog/catalog/media_libwebp.lmx#L204)
- [`image\cp_default_save_atlas`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L61)
- [`image\cp_save_png`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L107)
- [`image\cp_save_png_to_memory`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L108)
- [`image\lodepng_compress_settings_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L77)
- [`image\lodepng_decompress_settings_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L89)
- [`image\lodepng_deflate`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L90)
- [`image\lodepng_encode`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L91)
- [`image\lodepng_encode24`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L92)
- [`image\lodepng_encode24_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L93)
- [`image\lodepng_encode32`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L94)
- [`image\lodepng_encode32_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L95)
- [`image\lodepng_encode_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L96)
- [`image\lodepng_encode_memory`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L97)
- [`image\lodepng_encoder_settings_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L98)
- [`image\lodepng_huffman_code_lengths`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L104)
- [`image\lodepng_save_file`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L117)
- [`image\lodepng_zlib_compress`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L123)
- [`image\lodepng_zlib_decompress`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L124)
- [`image\qoi_encode`](../../docs/core_catalog/catalog/graphics_qoi.lmx#L47)
- [`image\qoi_write`](../../docs/core_catalog/catalog/graphics_qoi.lmx#L50)
- [`image\spng_encode_chunks`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L55)
- [`image\spng_encode_image`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L56)
- [`image\spng_encode_row`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L57)
- [`image\spng_encode_scanline`](../../docs/core_catalog/catalog/graphics_libspng.lmx#L58)
- [`image\stb_compress_bc4_block`](../../docs/core_catalog/catalog/base_stb.lmx#L526)
- [`image\stb_compress_bc5_block`](../../docs/core_catalog/catalog/base_stb.lmx#L527)
- [`image\stb_compress_dxt_block`](../../docs/core_catalog/catalog/base_stb.lmx#L528)
- [`image\stbi_flip_vertically_on_write`](../../docs/core_catalog/catalog/base_stb.lmx#L933)
- [`image\stbi_write_bmp`](../../docs/core_catalog/catalog/base_stb.lmx#L973)
- [`image\stbi_write_bmp_strided`](../../docs/core_catalog/catalog/base_stb.lmx#L975)
- [`image\stbi_write_bmp_strided_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L976)
- [`image\stbi_write_bmp_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L977)
- [`image\stbi_write_hdr`](../../docs/core_catalog/catalog/base_stb.lmx#L979)
- [`image\stbi_write_hdr_strided`](../../docs/core_catalog/catalog/base_stb.lmx#L981)
- [`image\stbi_write_hdr_strided_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L982)
- [`image\stbi_write_hdr_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L983)
- [`image\stbi_write_jpg`](../../docs/core_catalog/catalog/base_stb.lmx#L984)
- [`image\stbi_write_jpg_strided`](../../docs/core_catalog/catalog/base_stb.lmx#L986)
- [`image\stbi_write_jpg_strided_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L987)
- [`image\stbi_write_jpg_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L988)
- [`image\stbi_write_png`](../../docs/core_catalog/catalog/base_stb.lmx#L989)
- [`image\stbi_write_png_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L990)
- [`image\stbi_write_tga`](../../docs/core_catalog/catalog/base_stb.lmx#L992)
- [`image\stbi_write_tga_strided`](../../docs/core_catalog/catalog/base_stb.lmx#L994)
- [`image\stbi_write_tga_strided_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L995)
- [`image\stbi_write_tga_to_func`](../../docs/core_catalog/catalog/base_stb.lmx#L996)
- [`image\stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/catalog/base_stb.lmx#L1474)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
