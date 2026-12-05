# Кодирование и запись

Кодирование и запись — библиотеки cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_libspng.lm3) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_qoi.lm3) | Кодирование и декодирование Quite OK Image. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-encoding"></a>
## Кодирование и запись

Кодер получает пиксели с известными размерами и форматом и создаёт байты выбранного формата. Настройки качества, сжатия и фильтрации задавайте перед кодированием; результатом может быть файл, буфер или последовательность частей потока.

Например, строка из двух пикселей RGBA8 содержит восемь входных байтов. Кодеру передаются также ширина 2, высота 1 и соответствующий формат; длину сжатого результата сообщает операция кодирования.

<a id="family-encoding-settings"></a>
### Настройка кодера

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
### Кодирование последовательности кадров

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
### Кодирование в память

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
### Запись в файл или поток

- `image\SDL_SaveBMP` — Сохранить поверхность в файл BMP.
- `image\SDL_SaveBMP_IO` — Сохранить поверхность в формате BMP в поток SDL с поддержкой перемещения позиции.
- `image\SDL_SavePNG` — Сохранить поверхность в файл PNG.
- `image\SDL_SavePNG_IO` — Сохранить поверхность в формате PNG в поток SDL с поддержкой перемещения позиции.
- `image\SDL_WriteSurfacePixel` — Записать один пиксель поверхности.
- `image\SDL_WriteSurfacePixelFloat` — Записать один пиксель поверхности.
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
### Подготовка пикселей и оценка искажений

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
### Сжатие и коды Хаффмана

- `image\lodepng_deflate`
- `image\lodepng_huffman_code_lengths`

<a id="family-encoding-paths"></a>
### Подготовка имени файла

- `image\stbiw_convert_wchar_to_utf8`

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
