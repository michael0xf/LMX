# Цвета, палитры и форматы пикселей

Цвета, палитры и форматы пикселей — библиотеки cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb и tPNG.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67935) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1977) | Работа с PNG и распаковка DEFLATE. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L63513) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L64743) | Декодирование baseline JPEG в буферы библиотеки. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L64831) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| tPNG | [Справка](../../docs/core_catalog/bindings/graphics_tpng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73401) | Декодирование PNG из буфера байтов в выделенную память RGBA с отдельными выходами ширины и высоты. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L61013) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L66063) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-colors"></a>
## Цвета, палитры и форматы пикселей

Формат определяет порядок каналов и размер одного пикселя. Палитра связывает индекс с цветом; преобразование формата переносит сами значения каналов. Например, RGBA8 содержит четыре восьмибитных канала на пиксель.

Один красный цвет в двух представлениях: байтовом RGBA8 и нормализованном массиве из четырёх float.

```lmx
Red:
    [4]u8: bytes [255 0 0 255]
    [4]float: normalized [1.0 0.0 0.0 1.0]
```

<a id="family-colors-palette"></a>
### Палитры и индексы цвета

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `palette`, `surface`, `img`, `info` | Палитра, связанная с ней поверхность или описание цветового режима. |
| `colors`, `firstcolor`, `ncolors` | Массив цветов, первый изменяемый индекс и число записываемых цветов. |
| `r`, `g`, `b`, `a` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |

- [`image\CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L66201)

  Create a palette structure with the specified number of color entries.

  **Результат:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  there wasn't enough memory); call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\CreatePalette(ncolors := input_ncolors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1246) · [SDL_pixels.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dda4db35d658cee).

- [`image\CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L67478)

  Create a palette and associate it with a surface.

  **Результат:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  the surface didn't have an index format); call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  image\sdl\CreateSurfacePalette(surface := input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L309) · [SDL_surface.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d04bb859fa5eb67b).

- [`image\DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L67387)

  Free a palette created with SDL_CreatePalette().

  **Форма вызова:**

  ```lm2
  image\sdl\DestroyPalette(palette := input_palette)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1283) · [SDL_pixels.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4959884ef39a8f6f).

- [`image\GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L67485)

  Get the palette used by a surface.

  **Результат:** a pointer to the palette used by the surface, or NULL if there is
  no palette used.

  **Форма вызова:**

  ```lm2
  image\sdl\GetSurfacePalette(surface := input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L363) · [SDL_surface.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b04dc56627df119).

- [`image\SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L66685)

  Set a range of colors in a palette.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SetPaletteColors(palette := input_palette; colors := input_colors; firstcolor := input_firstcolor; ncolors := input_ncolors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1266) · [SDL_pixels.h:1281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc593b0ce3b0ddad).

- [`image\SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L67302)

  Set the palette used by a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SetSurfacePalette(surface := input_surface; palette := input_palette)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L340) · [SDL_surface.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaf1c6c6cb2a0346).

- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2166)

  converts paletted image into a standard RGBA image call free on cp_image_t::pix when done

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_depallete_indexed_image(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_97f6352b0124b7f7).

- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L63545)

  only returns true if there is a palette and there is a value in the palette with alpha < 255. Loops through the palette to check this.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_has_palette_alpha(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:450](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L450) · [lodepng.h:452](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_6e0d2b2b7b32df77).

- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L63563)

  has it got a palette? (only colortype 3)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_is_palette_type(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:448](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L448) · [lodepng.h:449](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e83b982bac299758).

- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L64177)

  add 1 color to the palette

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_palette_add(info := input_info; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:435](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L435) · [lodepng.h:436](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_88412c455afefd04).

- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L64381)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_palette_clear(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:434](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ac0d0dc6a5142870).

<a id="family-colors-layout"></a>
### Каналы и формат пикселя

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Представление пикселя: состав и порядок каналов, тип компонента и разрядность. Выбирайте его для фактически передаваемых данных. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Битовые маски каналов и число битов на пиксель. Они описывают размещение компонентов в упакованном значении. |
| `info`, `color`, `source`, `dest` | Описание цветового режима; source/dest задают исходное и целевое описание при копировании. |
| `w`, `h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |

- [`image\GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L66223)

  Convert one of the enumerated pixel formats to a bpp value and RGBA masks.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\GetMasksForPixelFormat(format := input_format; bpp := input_bpp; Rmask := input_Rmask; Gmask := input_Gmask; Bmask := input_Bmask; Amask := input_Amask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1187) · [SDL_pixels.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1205)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26c17346633e4a81).

- [`image\GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L66074)

  Create an SDL_PixelFormatDetails structure corresponding to a pixel format.

  **Результат:** a pointer to a SDL_PixelFormatDetails structure or NULL on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\GetPixelFormatDetails(format := input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1229) · [SDL_pixels.h:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e495d56dd825924f).

- [`image\GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L66510)

  Convert a bpp value and RGBA masks to an enumerated pixel format.

  **Результат:** the SDL_PixelFormat value corresponding to the format masks, or
  SDL_PIXELFORMAT_UNKNOWN if there isn't a match.

  **Форма вызова:**

  ```lm2
  image\sdl\GetPixelFormatForMasks(bpp := input_bpp; Rmask := input_Rmask; Gmask := input_Gmask; Bmask := input_Bmask; Amask := input_Amask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1207) · [SDL_pixels.h:1227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a43aebb44abde1e0).

- [`image\GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L66086)

  Get the human readable name of a pixel format.

  **Результат:** the human readable name of the specified pixel format or
  "SDL_PIXELFORMAT_UNKNOWN" if the format isn't recognized.

  **Форма вызова:**

  ```lm2
  image\sdl\GetPixelFormatName(format := input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1174) · [SDL_pixels.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_008137ac04619b58).

- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L64370)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_color_mode_cleanup(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:428](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_fc57ef08b0f98dba).

- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L64158)

  return value is error code (0 means no error)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_color_mode_copy(dest := input_dest; source := input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:429](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L429) · [lodepng.h:430](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_18d4416629671d8e).

- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L64376)

  init, cleanup and copy functions to use with this struct

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_color_mode_init(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:426](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L426) · [lodepng.h:427](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_55414170957336cc).

- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L63671)

  Makes a temporary LodePNGColorMode that does not need cleanup (no palette)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_color_mode_make(colortype := input_colortype; bitdepth := input_bitdepth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:431](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L431) · [lodepng.h:432](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e327dbdff60bc235).

- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L63531)

  get the total amount of bits per pixel, based on colortype and bitdepth in the struct

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_get_bpp(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:439](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L439) · [lodepng.h:440](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_40c443e47b01356f).

- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L63538)

  get the amount of color channels used, based on colortype in the struct. If a palette is used, it counts as 1 channel.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_get_channels(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:441](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L441) · [lodepng.h:443](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_37cb345e892fbf98).

- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L64361)

  Returns the byte size of a raw image buffer with given width, height and color mode

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_get_raw_size(w := input_w; h := input_h; color := input_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:461](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L461) · [lodepng.h:462](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0038fb10a1c85897).

<a id="example-capi_40c443e47b01356f"></a>
#### Шаблон вызова: `image\lodepng_get_bpp`

RGBA с 8 битами на канал занимает 32 бита на пиксель.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_graphics_lodepng_readonly_LodePNGColorMode_28da1504b3: info
        return: unsigned
        run:
            return: image\lodepng_get_bpp(info := info)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `info` | Initialized LodePNGColorMode with colortype=LCT_RGBA and bitdepth=8. |

Условия этого примера:

- Use a correctly initialized mode and clean up owned palette storage after the fixture.

Проверка ожидает нативный результат: `32`.

[Пример LMX](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-colors-convert"></a>
### Преобразование цветов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src`, `dst`, `in`, `out`, `input`, `buffer`, `rawData` | Исходная и целевая поверхность либо память пикселей/компонентов. Convert читает исходные данные и записывает результат в назначение. |
| `arg1`, `arg2`, `arg3` | У SharpYuvOptionsInitInternal: arg1 — матрица RGB→YUV, arg2 — заполняемые настройки, arg3 — версия ABI SharpYUV. |
| `surface`, `img` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `width`, `height`, `w`, `h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `src_pitch`, `dst_pitch` | Шаг от начала одной строки до начала следующей в байтах. Он учитывает как пиксели, так и промежутки между строками. |
| `r`, `g`, `b`, `a`, `alpha` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `src_format`, `dst_format`, `format`, `mode_in`, `mode_out`, `rgb_bit_depth`, `yuv_bit_depth` | Форматы исходных и выходных компонентов; разрядность задаётся отдельно от количества каналов. |
| `colorspace`, `src_colorspace`, `dst_colorspace`, `src_properties`, `dst_properties`, `props`, `matrix`, `matrix_type`, `yuv_matrix`, `yuv_color_space`, `options`, `info` | Цветовое пространство и параметры преобразования, включая выбранную матрицу RGB/YUV. |
| `rawSize`, `r_ptr`, `g_ptr`, `b_ptr`, `y_ptr`, `u_ptr`, `v_ptr`, `rgb_stride`, `rgb_step`, `y_stride`, `u_stride`, `v_stride`, `bufferlen` | Входная и выходная память. Плоскости RGB/YUV задаются отдельно; stride измеряет шаг строки, rgb_step — расстояние между соседними значениями одного канала. |
| `pixelvalue`, `palette`, `gamma`, `linear`, `flag_true_if_should_convert` | Упакованный пиксель и палитра для извлечения компонентов либо коэффициенты и переключатель преобразования. |

- [`image\ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L66616)

  Copy a block of pixels of one format to another format.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\ConvertPixels(width := input_width; height := input_height; src_format := input_src_format; src := input_src; src_pitch := input_src_pitch; dst_format := input_dst_format; dst := input_dst; dst_pitch := input_dst_pitch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1151) · [SDL_surface.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe149d9bb052e4a7).

- [`image\ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L66561)

  Copy a block of pixels of one format and colorspace to another format and colorspace.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\ConvertPixelsAndColorspace(width := input_width; height := input_height; src_format := input_src_format; src_colorspace := input_src_colorspace; src_properties := input_src_properties; src := input_src; src_pitch := input_src_pitch; dst_format := input_dst_format; dst_colorspace := input_dst_colorspace; dst_properties := input_dst_properties; dst := input_dst; dst_pitch := input_dst_pitch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1175) · [SDL_surface.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a81003e6ab2cf3c9).

- [`image\ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L66742)

  Copy an existing surface to a new surface of the specified format.

  **Результат:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\ConvertSurface(surface := input_surface; format := input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1093) · [SDL_surface.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ce4c5477724a807).

- [`image\ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L66763)

  Copy an existing surface to a new surface of the specified format and colorspace.

  **Результат:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  image\sdl\ConvertSurfaceAndColorspace(surface := input_surface; format := input_format; palette := input_palette; colorspace := input_colorspace; props := input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1122) · [SDL_surface.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283ca5c4b407141f).

- [`image\GetRGB`](../../docs/core_catalog/bindings/image.lm2#L66243)

  Get RGB values from a pixel in the specified format.

  **Форма вызова:**

  ```lm2
  image\sdl\GetRGB(pixelvalue := input_pixelvalue; format := input_format; palette := input_palette; r := input_r; g := input_g; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1374) · [SDL_pixels.h:1400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f68912f09d1ab75).

- [`image\GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L66265)

  Get RGBA values from a pixel in the specified format.

  **Форма вызова:**

  ```lm2
  image\sdl\GetRGBA(pixelvalue := input_pixelvalue; format := input_format; palette := input_palette; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1402) · [SDL_pixels.h:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_826202c117b8e394).

- [`image\GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L67344)

  Get the additional alpha value used in blit operations.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\GetSurfaceAlphaMod(surface := input_surface; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L906) · [SDL_surface.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L921)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e652e8a40cc5f4f).

- [`image\MapRGB`](../../docs/core_catalog/bindings/image.lm2#L66378)

  Map an RGB triple to an opaque pixel value for a given pixel format.

  **Результат:** a pixel value.

  **Форма вызова:**

  ```lm2
  image\sdl\MapRGB(format := input_format; palette := input_palette; r := input_r; g := input_g; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.c:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_pixels.c#L1348) · [SDL_pixels.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b8f5135dfe28497).

- [`image\MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L66400)

  Map an RGBA quadruple to a pixel value for a given pixel format.

  **Результат:** a pixel value.

  **Форма вызова:**

  ```lm2
  image\sdl\MapRGBA(format := input_format; palette := input_palette; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_pixels.c:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_pixels.c#L1377) · [SDL_pixels.h:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d3f241d5ad0b7d0).

- [`image\MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L66795)

  Map an RGB triple to an opaque pixel value for a surface.

  **Результат:** a pixel value.

  **Форма вызова:**

  ```lm2
  image\sdl\MapSurfaceRGB(surface := input_surface; r := input_r; g := input_g; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1590) · [SDL_surface.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1621)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e602f718773fd47).

- [`image\MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L66832)

  Map an RGBA quadruple to a pixel value for a surface.

  **Результат:** a pixel value.

  **Форма вызова:**

  ```lm2
  image\sdl\MapSurfaceRGBA(surface := input_surface; r := input_r; g := input_g; b := input_b; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1623) · [SDL_surface.h:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79d8e5a08e1d55f9).

- [`image\PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L66590)

  Premultiply the alpha on a block of pixels.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\PremultiplyAlpha(width := input_width; height := input_height; src_format := input_src_format; src := input_src; src_pitch := input_src_pitch; dst_format := input_dst_format; dst := input_dst; dst_pitch := input_dst_pitch; linear := input_linear)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1208) · [SDL_surface.h:1232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b87bf489a29ced97).

- [`image\PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L66860)

  Premultiply the alpha in a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\PremultiplySurfaceAlpha(surface := input_surface; linear := input_linear)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1234) · [SDL_surface.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f73bf5d9c2c249).

- [`image\SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L66777)

  Set an additional alpha value used in blit operations.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SetSurfaceAlphaMod(surface := input_surface; alpha := input_alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L883) · [SDL_surface.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61457c8ba6505295).

- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L61161)

  Fills in 'matrix' for the given YUVColorSpace.

  **Форма вызова:**

  ```lm2
  image\libwebp\SharpYuvComputeConversionMatrix(yuv_color_space := input_yuv_color_space; matrix := input_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sharpyuv_csp.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L37) · [sharpyuv_csp.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_17429466862cc877).

- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L62179)

  Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling. This is slower than standard downsampling (averaging of 4 UV values). Assumes that the image will be upsampled using a bilinear filter. If nearest neighbor is used instead, the upsampled image might look worse than with standard downsampling. r_ptr, g_ptr, b_ptr: pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. r, g and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. r, g, and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. Note: 16 bit input is truncated to 14 bits before conversion to yuv. y_ptr, u_ptr, v_ptr: pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. y_stride, u_stride, v_stride: distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. width, height: width and height of the image in pixels depend on the input's rgb_bit_depth. This function calls SharpYuvConvertWithOptions with a default transfer function of kSharpYuvTransferFunctionSrgb.

  **Форма вызова:**

  ```lm2
  image\libwebp\SharpYuvConvert(r_ptr := input_r_ptr; g_ptr := input_g_ptr; b_ptr := input_b_ptr; rgb_step := input_rgb_step; rgb_stride := input_rgb_stride; rgb_bit_depth := input_rgb_bit_depth; y_ptr := input_y_ptr; y_stride := input_y_stride; u_ptr := input_u_ptr; u_stride := input_u_stride; v_ptr := input_v_ptr; v_stride := input_v_stride; yuv_bit_depth := input_yuv_bit_depth; width := input_width; height := input_height; yuv_matrix := input_yuv_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sharpyuv.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L113) · [sharpyuv.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_aa936809a761bd06).

- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L62219)

  **Форма вызова:**

  ```lm2
  image\libwebp\SharpYuvConvertWithOptions(r_ptr := input_r_ptr; g_ptr := input_g_ptr; b_ptr := input_b_ptr; rgb_step := input_rgb_step; rgb_stride := input_rgb_stride; rgb_bit_depth := input_rgb_bit_depth; y_ptr := input_y_ptr; y_stride := input_y_stride; u_ptr := input_u_ptr; u_stride := input_u_stride; v_ptr := input_v_ptr; v_stride := input_v_stride; yuv_bit_depth := input_yuv_bit_depth; width := input_width; height := input_height; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sharpyuv.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a3f16b6895972261).

- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L61022)

  Returns a pointer to a matrix for one of the predefined colorspaces.

  **Форма вызова:**

  ```lm2
  image\libwebp\SharpYuvGetConversionMatrix(matrix_type := input_matrix_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sharpyuv_csp.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L57) · [sharpyuv_csp.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5306b2a0a522c21d).

- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L62882)

  Returns the library's version number, packed in hexadecimal. See SHARPYUV_VERSION.

  **Форма вызова:**

  ```lm2
  image\libwebp\SharpYuvGetVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [sharpyuv.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L64) · [sharpyuv.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_923c374bd2f7b612).

- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L61190)

  Should always be called, to initialize a fresh SharpYuvOptions structure before modification. SharpYuvOptionsInit() must have succeeded before using the 'options' object.

  **Форма вызова:**

  ```lm2
  image\libwebp\SharpYuvOptionsInit(yuv_matrix := input_yuv_matrix; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sharpyuv.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L160) · [sharpyuv.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_59aa25eea6cdbcaa).

- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L61176)

  Internal, version-checked, entry point

  **Форма вызова:**

  ```lm2
  image\libwebp\SharpYuvOptionsInitInternal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sharpyuv.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L156) · [sharpyuv.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ec3ae1364141ef06).

- [`image\cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2155)

  Pre-process the pixels to transform the image data to a premultiplied alpha format. Resource: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

  **Форма вызова:**

  ```lm2
  image\cute_png\cp_premultiply(img := input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_1a750512c208ee2c).

- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L63525)

  Check if the given color info indicates the possibility of having non-opaque pixels in the PNG image. Returns true if the image can have translucent or invisible pixels (it still be opaque if it doesn't use such pixels). Returns false if the image can only have opaque pixels. In detail, it returns true only if it's a color type with alpha, or has a palette with non-opaque values, or if "key_defined" is true.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_can_have_alpha(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:453](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L453) · [lodepng.h:460](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_c16e3d5f567de123).

- [`image\lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L63827)

  Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type. See the reference manual at the end of this header file to see which color conversions are supported. return value = LodePNG error code (0 if all went ok, an error if the conversion isn't supported) The out buffer must have size (w * h * bpp + 7) / 8, where bpp is the bits per pixel of the output color type (lodepng_get_bpp). For < 8 bpp images, there should not be padding bits at the end of scanlines. For 16-bit per channel colors, uses big endian format like PNG does. Return value is LodePNG error code

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_convert(out := input_out; in := input_in; mode_out := input_mode_out; mode_in := input_mode_in; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:796](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L796) · [lodepng.h:807](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_332d60c1ae3fab47).

- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L63551)

  has it got an alpha channel? (only colortype 2 or 6)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_is_alpha_type(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:446](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L446) · [lodepng.h:447](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_30f6ba5737c95875).

- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L67994)

  indicate whether we should process iphone images back to canonical format, or just pass them through "as-is"

  **Форма вызова:**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb(flag_true_if_should_convert := input_flag_true_if_should_convert)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:577](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L577) · [stb_image.h:579](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0648a58f911d6bc7).

- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L70167)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_convert_wchar_to_utf8(buffer := input_buffer; bufferlen := input_bufferlen; input := input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:479](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_da7cb34b0f3634d0).

- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L67966)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_hdr_to_ldr_gamma(gamma := input_gamma)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:510](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b1abc6016d0def3c).

- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L67971)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_ldr_to_hdr_gamma(gamma := input_gamma)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e788f47e5c5540ce).

- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L70238)

  Returns the (currently GLSL-only) fragment shader. You can override the lighting and fogging calculations by appending data to the end of these; see the #define documentation for more information.

  **Форма вызова:**

  ```lm2
  image\stb\stbvox_get_fragment_shader_alpha_only()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [stb_voxel_render.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L520) · [stb_voxel_render.h:525](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6e1739c7604a1c10).

- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L73416)

  Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

  **Форма вызова:**

  ```lm2
  image\tpng\tpng_get_rgba(rawData := input_rawData; rawSize := input_rawSize; w := input_w; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tpng.md#method-capi_fccffc9fb2add23b).

- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L67999)

  **Форма вызова:**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb_thread(flag_true_if_should_convert := input_flag_true_if_should_convert)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [stb_image.h:588](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_69a41aa08169ad1b).

<a id="example-capi_fccffc9fb2add23b"></a>
#### Шаблон вызова: `image\tpng_get_rgba`

Отклонение восьмибайтовой нулевой сигнатуры со сбросом обеих выходных размерностей в ноль.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_graphics_tpng_readonly_uint8_t_6b56843431: rawData
        c.uint32_t: rawSize
        @c.uint32_t: w
        @c.uint32_t: h
        return: @c.uint8_t
        run:
            return: image\tpng_get_rgba(rawData := rawData; rawSize := rawSize; w := w; h := h)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `rawData` | Exactly eight readable bytes, all zero. |
| `rawSize` | `8` — Actual input byte length. |
| `w` | Writable uint32_t initialized to 99. |
| `h` | Writable uint32_t initialized to 99. |

Проверка ожидает нативный результат: `NULL`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe *w after rejection. | `0` |
| Observe *h after rejection. | `0` |

[Пример LMX](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L64) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L92)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-colors-surface-color"></a>
### Цветовой ключ и настройка поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface` | Поверхность, свойство которой читается или меняется. |
| `r`, `g`, `b` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `key`, `enabled` | Цветовой ключ и его включение: пиксели выбранного цвета исключаются при переносе. |
| `colorspace` | Идентификатор цветового пространства поверхности. |

- [`image\GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L67330)

  Get the color key (transparent pixel) for a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\GetSurfaceColorKey(surface := input_surface; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L814) · [SDL_surface.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5e96ff883299726).

- [`image\GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L67362)

  Get the additional color value multiplied into blit operations.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\GetSurfaceColorMod(surface := input_surface; r := input_r; g := input_g; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L863) · [SDL_surface.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6939738bc43bed99).

- [`image\GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L67423)

  Get the colorspace used by a surface.

  **Результат:** the colorspace used by the surface, or SDL_COLORSPACE_UNKNOWN if
  the surface is NULL.

  **Форма вызова:**

  ```lm2
  image\sdl\GetSurfaceColorspace(surface := input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L289) · [SDL_surface.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c3ab4c95a4639b4).

- [`image\SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L66876)

  Set the color key (transparent pixel) in a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SetSurfaceColorKey(surface := input_surface; enabled := input_enabled; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L770) · [SDL_surface.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_083bae8c26e20b08).

- [`image\SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L66812)

  Set an additional color value multiplied into blit operations.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SetSurfaceColorMod(surface := input_surface; r := input_r; g := input_g; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L836) · [SDL_surface.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e859034e21feb6a8).

- [`image\SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L66713)

  Set the colorspace used by a surface.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  image\sdl\SetSurfaceColorspace(surface := input_surface; colorspace := input_colorspace)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L268) · [SDL_surface.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aebb3ef3ec4d3d37).

- [`image\SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L67459)

  Returns whether the surface has a color key.

  **Результат:** true if the surface has a color key, false otherwise.

  **Форма вызова:**

  ```lm2
  image\sdl\SurfaceHasColorKey(surface := input_surface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_surface.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L797) · [SDL_surface.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ca8508bb4e2012a).

<a id="family-colors-statistics"></a>
### Состав цвета и статистика изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `image`, `w`, `h` | Исходные пиксели и размеры изображения. |
| `info`, `mode_in` | Описание цветового режима, по которому читаются пиксели или проверяется тип цвета. |
| `stats` | Изменяемая статистика цветов, накапливаемая при анализе изображения. |

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L64390)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_color_stats_init(stats := input_stats)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:897](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_9d4781193cb53721).

- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L64197)

  Get a LodePNGColorStats of the image. The stats must already have been inited. Returns error code (e.g. alloc fail) or 0 if ok.

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_compute_color_stats(stats := input_stats; image := input_image; w := input_w; h := input_h; mode_in := input_mode_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:899](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L899) · [lodepng.h:901](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e1ee1c6a5ff07ba3).

- [`image\njIsColor`](../../docs/core_catalog/bindings/image.lm2#L64800)

  njIsColor: Return 1 if the most recently decoded image is a color image (RGB) or 0 if it is a grayscale image. If njDecode() failed, the result of njGetWidth() is undefined.

  **Форма вызова:**

  ```lm2
  image\nanojpeg\njIsColor()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nanojpeg.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L148) · [nanojpeg.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_782971db28315e2c).

- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L63557)

  is it a grayscale type? (only colortype 0 or 4)

  **Форма вызова:**

  ```lm2
  image\lodepng\lodepng_is_greyscale_type(info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lodepng.h:444](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L444) · [lodepng.h:445](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_d1be6f62220fd214).

<a id="family-colors-blend"></a>
### Смешивание цветов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c1` | Адрес изменяемого упакованного цвета. Результат смешивания записывается сюда. |
| `c2` | Накладываемый цвет вместе с его alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L65252)

  TODO: custom pixel formats Maybe we can store pixel format info in Olivec_Canvas

  **Фрагмент исходного примера:**

  ```c
              z1 = 1.0f/z1;
              if (z1 >= 1.0) {
                  z1 -= 1.0;
                  uint32_t v = z1*255;
                  if (v > 255) v = 255;
                  olivec_blend_color(&OLIVEC_PIXEL(oc1, x, y), (v<<(3*8)));
              }
          }
      }

      return oc1;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

  Источник: [olive.c:527](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L527) · [olive.c:418](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_b8fc14b5872f4673).

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
