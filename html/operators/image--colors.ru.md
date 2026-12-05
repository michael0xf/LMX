# Цвета, палитры и форматы пикселей

Цвета, палитры и форматы пикселей — библиотеки cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb и tPNG.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx) |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_olive.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_olive.lmx) |
| tPNG | [Справка](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_tpng.lm3) | [Каталог](../../docs/core_catalog/catalog/graphics_tpng.lmx) |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_libwebp.lm3) | [Каталог](../../docs/core_catalog/catalog/media_libwebp.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-colors"></a>
## Цвета, палитры и форматы пикселей

- [`image\SDL_ConvertPixels`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4771) — Скопировать блок пикселей с преобразованием формата.
- [`image\SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4772) — Скопировать блок пикселей с преобразованием формата и цветового пространства.
- [`image\SDL_ConvertSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4773) — Скопировать поверхность в новую с указанным форматом.
- [`image\SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4774) — Скопировать поверхность в новую с указанным форматом и цветовым пространством.
- [`image\SDL_CreatePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4803) — Создать палитру с указанным числом цветов.
- [`image\SDL_CreateSurfacePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4816) — Создать палитру и связать её с поверхностью.
- [`image\SDL_DestroyPalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4867) — Освободить палитру, созданную SDL_CreatePalette().
- [`image\SDL_GetMasksForPixelFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5222) — Получить число битов на пиксель и маски RGBA для указанного формата пикселей.
- [`image\SDL_GetPixelFormatDetails`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5252) — Создать SDL_PixelFormatDetails для указанного формата пикселей.
- [`image\SDL_GetPixelFormatForMasks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5253) — Определить формат пикселей по числу битов на пиксель и маскам RGBA.
- [`image\SDL_GetPixelFormatName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5255) — Получить читаемое имя формата пикселей.
- [`image\SDL_GetRGB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5268) — Получить компоненты RGB пикселя в указанном формате.
- [`image\SDL_GetRGBA`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5269) — Получить компоненты RGBA пикселя в указанном формате.
- [`image\SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5328) — Получить дополнительное значение альфа-канала при переносе пикселей.
- [`image\SDL_GetSurfaceColorKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5331) — Получить цветовой ключ прозрачного пикселя поверхности.
- [`image\SDL_GetSurfaceColorMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5332) — Получить дополнительный цветовой множитель при переносе пикселей.
- [`image\SDL_GetSurfaceColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5333) — Получить цветовое пространство поверхности.
- [`image\SDL_GetSurfacePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5335) — Получить палитру поверхности.
- [`image\SDL_MapRGB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5608) — Преобразовать компоненты RGB в непрозрачный пиксель указанного формата.
- [`image\SDL_MapRGBA`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5609) — Преобразовать компоненты RGBA в пиксель указанного формата.
- [`image\SDL_MapSurfaceRGB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5610) — Преобразовать компоненты RGB в непрозрачный пиксель поверхности.
- [`image\SDL_MapSurfaceRGBA`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5611) — Преобразовать компоненты RGBA в пиксель поверхности.
- [`image\SDL_PremultiplyAlpha`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5680) — Предварительно умножить цветовые компоненты блока пикселей на альфа-канал.
- [`image\SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5681) — Предварительно умножить цветовые компоненты поверхности на альфа-канал.
- [`image\SDL_SetPaletteColors`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5948) — Задать диапазон цветов палитры.
- [`image\SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5966) — Задать дополнительное значение альфа-канала для копирования поверхностей.
- [`image\SDL_SetSurfaceColorKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5969) — Задать цветовой ключ прозрачного пикселя поверхности.
- [`image\SDL_SetSurfaceColorMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5970) — Задать дополнительный цветовой множитель для копирования поверхностей.
- [`image\SDL_SetSurfaceColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5971) — Задать цветовое пространство поверхности.
- [`image\SDL_SetSurfacePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5972) — Задать палитру поверхности.
- [`image\SDL_SurfaceHasColorKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6050)
- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/catalog/media_libwebp.lmx#L56)
- [`image\SharpYuvConvert`](../../docs/core_catalog/catalog/media_libwebp.lmx#L57)
- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/catalog/media_libwebp.lmx#L58)
- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/catalog/media_libwebp.lmx#L59)
- [`image\SharpYuvGetVersion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L60)
- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L61)
- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L62)
- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L63)
- [`image\cp_premultiply`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L95)
- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L51)
- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L72)
- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L73)
- [`image\lodepng_color_mode_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L74)
- [`image\lodepng_color_mode_make`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L75)
- [`image\lodepng_color_stats_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L76)
- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L78)
- [`image\lodepng_convert`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L79)
- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L103)
- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L111)
- [`image\lodepng_is_palette_type`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L113)
- [`image\lodepng_palette_add`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L115)
- [`image\lodepng_palette_clear`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L116)
- [`image\njIsColor`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L73)
- [`image\olivec_blend_color`](../../docs/core_catalog/catalog/graphics_olive.lmx#L58)
- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/catalog/base_stb.lmx#L929)
- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/catalog/base_stb.lmx#L931)
- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/catalog/base_stb.lmx#L934)
- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/catalog/base_stb.lmx#L953)
- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/catalog/base_stb.lmx#L1772)
- [`image\tpng_get_rgba`](../../docs/core_catalog/catalog/graphics_tpng.lmx#L41)

<a id="example-capi_fccffc9fb2add23b"></a>
### Пример: `image\tpng_get_rgba`

Отклонение восьмибайтовой нулевой сигнатуры со сбросом обеих выходных размерностей в ноль.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tpng\capi_fccffc9fb2add23b(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rawData` | Ровно восемь доступных для чтения нулевых байтов. |
| `rawSize` | `8` — Фактическая длина входа в байтах. |
| `w` | Доступный для записи `uint32_t`, первоначально равный 99. |
| `h` | Доступный для записи `uint32_t`, первоначально равный 99. |

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/graphics_tpng.help.lmx)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
