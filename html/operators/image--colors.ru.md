# Цвета, палитры и форматы пикселей

Цвета, палитры и форматы пикселей — библиотеки cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb и tPNG.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L77065) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2337) | Работа с PNG и распаковка DEFLATE. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71783) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73183) | Декодирование baseline JPEG в буферы библиотеки. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73281) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| tPNG | [Справка](../../docs/core_catalog/bindings/graphics_tpng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_tpng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L83291) | Декодирование PNG из буфера байтов в выделенную память RGBA с отдельными выходами ширины и высоты. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L68633) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L74883) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L75145)

  Создайте structure палитры с указанным количеством записей цвета.

  **Результат:** новая structure SDL_Palette в случае успеха или NULL в случае неудачи (например, если не хватило memory); позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L75145):**

  ```lm2
  image\sdl\CreatePalette(input_ncolors)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Записи палитры инициализируются белым цветом.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyPalette
  са: SDL_SetPaletteColors
  са: SDL_SetSurfacePalette

  </details>

  **Реализация C:** [SDL_pixels.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-1160)

  Источник: [SDL_pixels.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1246) · [SDL_pixels.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7dda4db35d658cee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreatePalette](https://wiki.libsdl.org/SDL3/SDL_CreatePalette) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76422)

  Создайте палитру и свяжите ее с поверхностью.

  **Результат:** новая structure SDL_Palette в случае успеха или NULL в случае неудачи (например, если поверхность не имела индексного format); позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76422):**

  ```lm2
  image\sdl\CreateSurfacePalette(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function создает палитру, совместимую с предоставленной поверхностью. Затем палитра возвращается для изменения, и поверхность будет автоматически использовать новую палитру в будущих операциях. Вам не нужно уничтожать возвращенную палитру, она будет освобождена, когда reference count достигнет 0, обычно при уничтожении поверхности.

  Растровые поверхности (с format SDL_PIXELFORMAT_INDEX1LSB или SDL_PIXELFORMAT_INDEX1MSB) будут иметь палитру, инициализированную с 0 как белая и 1 как черная. Другие поверхности получат палитру, инициализированную белым цветом в каждой записи.

  Если эта function вызывается для поверхности, у которой уже есть палитра, на ее замену будет создана новая палитра.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetPaletteColors

  </details>

  **Реализация C:** [SDL_surface.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-384)

  Источник: [SDL_surface.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L309) · [SDL_surface.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d04bb859fa5eb67b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_CreateSurfacePalette) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L76331)

  Освободите палитру, созданную с помощью SDL_CreatePalette().

  **Форма вызова [`SDL_DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L76331):**

  ```lm2
  image\sdl\DestroyPalette(input_palette)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: эту function можно безопасно вызывать из любого thread, если палитра не изменяется и не уничтожается в другом thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreatePalette

  </details>

  **Реализация C:** [SDL_pixels.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-1213)

  Источник: [SDL_pixels.h:1283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1283) · [SDL_pixels.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1295)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4959884ef39a8f6f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyPalette](https://wiki.libsdl.org/SDL3/SDL_DestroyPalette) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76429)

  Получите палитру, используемую поверхностью.

  **Результат:** pointer на палитру, используемую поверхностью, или NULL, если палитра не используется.

  **Форма вызова [`SDL_GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76429):**

  ```lm2
  image\sdl\GetSurfacePalette(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetSurfacePalette

  </details>

  **Реализация C:** [SDL_surface.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-455)

  Источник: [SDL_surface.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L363) · [SDL_surface.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b04dc56627df119).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_GetSurfacePalette) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L75405)

  Установите диапазон цветов в палитре.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L75405):**

  ```lm2
  image\sdl\SetPaletteColors(input_palette input_colors input_firstcolor input_ncolors)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: эту function можно безопасно вызывать из любого thread, если палитра не изменяется и не уничтожается в другом thread.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_pixels.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-1188)

  Источник: [SDL_pixels.h:1266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1266) · [SDL_pixels.h:1281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc593b0ce3b0ddad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetPaletteColors](https://wiki.libsdl.org/SDL3/SDL_SetPaletteColors) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75823)

  Установите палитру, используемую поверхностью.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75823):**

  ```lm2
  image\sdl\SetSurfacePalette(input_surface input_palette)
  ```

  <a id="worked-capi_eaf1c6c6cb2a0346"></a>
  **Пример на LMX · `SDL_SetSurfacePalette`**

  Сохраним ответ `SetSurfacePalette` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\SetSurfacePalette(surface palette)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установка палитры сохраняет внутреннюю ссылку на палитру, которую впоследствии можно безопасно уничтожить.

  Одну палитру можно использовать на многих поверхностях.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreatePalette
  са: SDL_GetSurfacePalette

  </details>

  **Реализация C:** [SDL_surface.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-424)

  Источник: [SDL_surface.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L340) · [SDL_surface.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eaf1c6c6cb2a0346).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_SetSurfacePalette) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2586)

  конвертирует изображение из палитры в стандартное изображение RGBA, бесплатно вызывая cp_image_t::pix после завершения

  **Форма вызова [`cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2586):**

  ```lm2
  image\cute_png\cp_depallete_indexed_image(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1551)

  Источник: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_97f6352b0124b7f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L72839)

  возвращает true только в том случае, если существует палитра и в палитре есть значение с альфа < 255. Просматривает палитру, чтобы проверить это.

  **Форма вызова [`lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L72839):**

  ```lm2
  image\lodepng\lodepng_has_palette_alpha(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3071)

  Источник: [lodepng.h:450](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L450) · [lodepng.h:452](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_6e0d2b2b7b32df77).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_has_palette_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452)

- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L72857)

  у него есть палитра? (только цветотип 3)

  **Форма вызова [`lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L72857):**

  ```lm2
  image\lodepng\lodepng_is_palette_type(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3067)

  Источник: [lodepng.h:448](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L448) · [lodepng.h:449](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e83b982bac299758).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_is_palette_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449)

- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L72143)

  добавить цвет 1 в палитру

  **Форма вызова [`lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L72143):**

  ```lm2
  image\lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3033)

  Источник: [lodepng.h:435](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L435) · [lodepng.h:436](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_88412c455afefd04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_palette_add](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436)

- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L72704)

  **Форма вызова [`lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L72704):**

  ```lm2
  image\lodepng\lodepng_palette_clear(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3027)

  Источник: [lodepng.h:434](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434) · [lodepng.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ac0d0dc6a5142870).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_palette_clear](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434)

<a id="family-colors-layout"></a>
### Каналы и формат пикселя

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Представление пикселя: состав и порядок каналов, тип компонента и разрядность. Выбирайте его для фактически передаваемых данных. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Битовые маски каналов и число битов на пиксель. Они описывают размещение компонентов в упакованном значении. |
| `info`, `color`, `source`, `dest` | Описание цветового режима; source/dest задают исходное и целевое описание при копировании. |
| `w`, `h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |

- [`image\GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L75167)

  Преобразуйте один из перечисленных format пикселей в значение bpp и mask RGBA.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L75167):**

  ```lm2
  image\sdl\GetMasksForPixelFormat(input_format input_bpp input_Rmask input_Gmask input_Bmask input_Amask)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPixelFormatForMasks

  </details>

  **Реализация C:** [SDL_pixels.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-227)

  Источник: [SDL_pixels.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1187) · [SDL_pixels.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1205)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26c17346633e4a81).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetMasksForPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetMasksForPixelFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L74976)

  Создайте structure SDL_PixelFormatDetails, соответствующую format пикселей.

  **Результат:** pointer на structure SDL_PixelFormatDetails или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L74976):**

  ```lm2
  image\sdl\GetPixelFormatDetails(input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращаемая structure может быть получена из общего глобального cache (т. е. не выделена заново) и, следовательно, не должна изменяться, особенно палитра. Могут возникнуть странные ошибки, такие как `Blit combination not supported`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_pixels.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-775)

  Источник: [SDL_pixels.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1229) · [SDL_pixels.h:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1244)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e495d56dd825924f).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPixelFormatDetails](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatDetails) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L75230)

  Преобразуйте значение bpp и mask RGBA в перечислимый format пикселей.

  **Результат:** значение SDL_PixelFormat, соответствующее mask format, или SDL_PIXELFORMAT_UNKNOWN, если совпадений нет.

  **Форма вызова [`SDL_GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L75230):**

  ```lm2
  image\sdl\GetPixelFormatForMasks(input_bpp input_Rmask input_Gmask input_Bmask input_Amask)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вернет `SDL_PIXELFORMAT_UNKNOWN`, если преобразование невозможно.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetMasksForPixelFormat

  </details>

  **Реализация C:** [SDL_pixels.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-467)

  Источник: [SDL_pixels.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1207) · [SDL_pixels.h:1227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a43aebb44abde1e0).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPixelFormatForMasks](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatForMasks) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L74964)

  Получите удобочитаемое имя format пикселей.

  **Результат:** удобочитаемое имя указанного format пикселей или "SDL_PIXELFORMAT_UNKNOWN", если format не распознается.

  **Форма вызова [`SDL_GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L74964):**

  ```lm2
  image\sdl\GetPixelFormatName(input_format)
  ```

  <a id="worked-capi_008137ac04619b58"></a>
  **Пример на LMX · `SDL_GetPixelFormatName`**

  У изображения три байта на пиксель в порядке красный, зелёный, синий. Получим имя формата по его коду SDL.

  ```lm2
  PixelLabel:
      return: const_char_ptr
      run:
          image\sdl\SDL_PixelFormat: format 0x17101803
          return: image\sdl\GetPixelFormatName(format)
  ```

  Код соответствует SDL_PIXELFORMAT_RGB24. Альфа-канала в этом формате нет.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_pixels.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-152)

  Источник: [SDL_pixels.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1174) · [SDL_pixels.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_008137ac04619b58).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetPixelFormatName](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72693)

  **Форма вызова [`lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72693):**

  ```lm2
  image\lodepng\lodepng_color_mode_cleanup(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2979)

  Источник: [lodepng.h:428](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428) · [lodepng.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_fc57ef08b0f98dba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428)

- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L72124)

  return value — это error code (0 означает отсутствие ошибки)

  **Форма вызова [`lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L72124):**

  ```lm2
  image\lodepng\lodepng_color_mode_copy(input_dest input_source)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2983)

  Источник: [lodepng.h:429](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L429) · [lodepng.h:430](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_18d4416629671d8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)

- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L72699)

  function инициализации, очистки и копирования для использования с этой структурой

  **Форма вызова [`lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L72699):**

  ```lm2
  image\lodepng\lodepng_color_mode_init(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2952)

  Источник: [lodepng.h:426](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L426) · [lodepng.h:427](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_55414170957336cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427)

- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L71994)

  Создает временный LodePNGColorMode, который не требует очистки (без палитры).

  **Форма вызова [`lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L71994):**

  ```lm2
  image\lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2994)

  Источник: [lodepng.h:431](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L431) · [lodepng.h:432](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e327dbdff60bc235).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_make](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432)

- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L72825)

  получить общее количество bit на пиксель на основе типа цвета и глубины цвета в структуре

  **Форма вызова [`lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L72825):**

  ```lm2
  image\lodepng\lodepng_get_bpp(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3051)

  Источник: [lodepng.h:439](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L439) · [lodepng.h:440](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_40c443e47b01356f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_get_bpp](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440)

- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L72832)

  получить количество используемых цветовых каналов на основе типа цвета в структуре. Если используется палитра, она считается каналом 1.

  **Форма вызова [`lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L72832):**

  ```lm2
  image\lodepng\lodepng_get_channels(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3055)

  Источник: [lodepng.h:441](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L441) · [lodepng.h:443](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_37cb345e892fbf98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_get_channels](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443)

- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L72684)

  Возвращает размер в byte buffer необработанного изображения с заданной шириной, высотой и цветовым режимом.

  **Форма вызова [`lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L72684):**

  ```lm2
  image\lodepng\lodepng_get_raw_size(input_w input_h input_color)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3091)

  Источник: [lodepng.h:461](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L461) · [lodepng.h:462](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_0038fb10a1c85897).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_get_raw_size](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462)

<a id="example-capi_40c443e47b01356f"></a>
#### Пример на LMX · `lodepng_get_bpp`

Подготовим режим RGBA с глубиной 8 бит на каждый из четырёх каналов цвета и прозрачности.

```lm2
PixelBits:
    @image\lodepng\const_LodePNGColorMode: colorMode
    return: uint
    run:
        return: image\lodepng\lodepng_get_bpp(colorMode)
```

Один пиксель требует 32 бита. Это четыре байта данных до сжатия.

[`lodepng_get_bpp`](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_40c443e47b01356f) · [Исходные данные](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L60)

**Практические примеры**

- [Прочитать серый PNG как RGBA](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#scenario-png-gray-to-rgba)
- [Сохранить цвет и прозрачность в PNG](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#scenario-png-rgba-roundtrip)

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

- [`image\ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L75307)

  Скопируйте блок пикселей одного format в другой format.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L75307):**

  ```lm2
  image\sdl\ConvertPixels(input_width input_height input_src_format input_src input_src_pitch input_dst_format input_dst input_dst_pitch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: одни и те же пиксели назначения не должны использоваться из двух thread одновременно. Безопасно использовать одни и те же исходные пиксели из нескольких thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ConvertPixelsAndColorspace

  </details>

  **Реализация C:** [SDL_surface.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2455)

  Источник: [SDL_surface.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1151) · [SDL_surface.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe149d9bb052e4a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ConvertPixels](https://wiki.libsdl.org/SDL3/SDL_ConvertPixels) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75281)

  Скопируйте блок пикселей одного format и цветового пространства в другой format и цветовое пространство.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75281):**

  ```lm2
  image\sdl\ConvertPixelsAndColorspace(input_width input_height input_src_format input_src_colorspace input_src_properties input_src input_src_pitch input_dst_format input_dst_colorspace input_dst_properties input_dst input_dst_pitch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  безопасность thread: одни и те же пиксели назначения не должны использоваться из двух thread одновременно. Безопасно использовать одни и те же исходные пиксели из нескольких thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ConvertPixels

  </details>

  **Реализация C:** [SDL_surface.c:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2368)

  Источник: [SDL_surface.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1175) · [SDL_surface.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a81003e6ab2cf3c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ConvertPixelsAndColorspace](https://wiki.libsdl.org/SDL3/SDL_ConvertPixelsAndColorspace) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L75462)

  Скопируйте существующую поверхность на новую поверхность указанного format.

  **Результат:** новая structure SDL_Surface, которая создается, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L75462):**

  ```lm2
  image\sdl\ConvertSurface(input_surface input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function используется для оптимизации изображений для более быстрого *повторного* копирования. Это достигается путем преобразования оригинала и сохранения результата как новой поверхности. Новую оптимизированную поверхность можно затем использовать в качестве источника для будущих блитов, что сделает их быстрее.

  Если вы конвертируете в индексированную поверхность и хотите сопоставить цвета с палитрой, вместо этого вы можете использовать SDL_ConvertSurfaceAndColorspace().

  Если исходная поверхность имеет альтернативные изображения, новая поверхность также будет иметь ссылку на них.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ConvertSurfaceAndColorspace
  са: SDL_DestroySurface

  </details>

  **Реализация C:** [SDL_surface.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2336)

  Источник: [SDL_surface.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1093) · [SDL_surface.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ce4c5477724a807).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ConvertSurface](https://wiki.libsdl.org/SDL3/SDL_ConvertSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75483)

  Скопируйте существующую поверхность на новую поверхность указанного format и цветового пространства.

  **Результат:** новая structure SDL_Surface, которая создается, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75483):**

  ```lm2
  image\sdl\ConvertSurfaceAndColorspace(input_surface input_format input_palette input_colorspace input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function преобразует существующую поверхность в новый format и цветовое пространство и возвращает новую поверхность. Это позволит выполнить любое необходимое преобразование format пикселей и цветового пространства.

  Если исходная поверхность имеет альтернативные изображения, новая поверхность также будет иметь ссылку на них.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ConvertSurface
  са: SDL_DestroySurface

  </details>

  **Реализация C:** [SDL_surface.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2176)

  Источник: [SDL_surface.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1122) · [SDL_surface.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_283ca5c4b407141f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ConvertSurfaceAndColorspace](https://wiki.libsdl.org/SDL3/SDL_ConvertSurfaceAndColorspace) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRGB`](../../docs/core_catalog/bindings/image.lm2#L75209)

  Получите значения RGB из пикселя в указанном format.

  **Форма вызова [`SDL_GetRGB`](../../docs/core_catalog/bindings/image.lm2#L75209):**

  ```lm2
  image\sdl\GetRGB(input_pixelvalue input_format input_palette input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует весь bit 8 [диапазон 0..255]  при преобразовании компонентов цвета из format пикселей с менее чем 8 bit на каждый компонент RGB (например, полностью белый пиксель в format 16-bit RGB565 вернет [0xff, 0xff, 0xff], а не [0xf8, 0xfc, 0xf8]).

  безопасность thread: эту function можно безопасно вызывать из любого thread, если палитра не изменяется.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  са: SDL_GetRGBA
  са: SDL_MapRGB
  са: SDL_MapRGBA

  </details>

  **Реализация C:** [SDL_pixels.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-1406)

  Источник: [SDL_pixels.h:1374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1374) · [SDL_pixels.h:1400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f68912f09d1ab75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRGB](https://wiki.libsdl.org/SDL3/SDL_GetRGB) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L75189)

  Получите значения RGBA из пикселя в указанном format.

  **Форма вызова [`SDL_GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L75189):**

  ```lm2
  image\sdl\GetRGBA(input_pixelvalue input_format input_palette input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function использует весь bit 8 [диапазон 0..255]  при преобразовании компонентов цвета из format пикселей с менее чем 8 bit на каждый компонент RGB (например, полностью белый пиксель в format 16-bit RGB565 вернет [0xff, 0xff, 0xff], а не [0xf8, 0xfc, 0xf8]).

  Если поверхность не имеет альфа-компонента, альфа будет возвращена как 0xff (100% непрозрачности).

  безопасность thread: эту function можно безопасно вызывать из любого thread, если палитра не изменяется.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  са: SDL_GetRGB
  са: SDL_MapRGB
  са: SDL_MapRGBA

  </details>

  **Реализация C:** [SDL_pixels.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-1455)

  Источник: [SDL_pixels.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1402) · [SDL_pixels.h:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_826202c117b8e394).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRGBA](https://wiki.libsdl.org/SDL3/SDL_GetRGBA) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75865)

  Получите дополнительное значение альфа, используемое в операциях блитирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75865):**

  ```lm2
  image\sdl\GetSurfaceAlphaMod(input_surface input_alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceColorMod
  са: SDL_SetSurfaceAlphaMod

  </details>

  **Реализация C:** [SDL_surface.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-864)

  Источник: [SDL_surface.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L906) · [SDL_surface.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L921)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e652e8a40cc5f4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceAlphaMod](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceAlphaMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapRGB`](../../docs/core_catalog/bindings/image.lm2#L76210)

  Сопоставьте тройку RGB со значением непрозрачного пикселя для данного format пикселей.

  **Результат:** значение пикселя.

  **Форма вызова [`SDL_MapRGB`](../../docs/core_catalog/bindings/image.lm2#L76210):**

  ```lm2
  image\sdl\MapRGB(input_format input_palette input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function сопоставляет значение цвета RGB с указанным format пикселей и возвращает значение пикселя, наилучшим образом приближающее заданное значение цвета RGB для данного format пикселей.

  Если format имеет палитру (bit 8), будет возвращен index ближайшего соответствующего цвета в палитре.

  Если указанный format пикселей имеет альфа-компонент, он будет возвращен в виде всех bit 1 (полностью непрозрачных).

  Если format пикселя bpp (глубина цвета) меньше 32-bpp, то неиспользуемые старшие bit return value можно безопасно игнорировать (например, в format 16-bpp return value может быть присвоено Uint16 и аналогично Uint8 для format 8-bpp).

  Найдите значение непрозрачного пикселя, соответствующее тройке RGB.

  безопасность thread: эту function можно безопасно вызывать из любого thread, если палитра не изменяется.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  са: SDL_GetRGB
  са: SDL_MapRGBA
  са: SDL_MapSurfaceRGB

  </details>

  **Реализация C:** [SDL_pixels.c:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-1349)

  Источник: [SDL_pixels.c:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_pixels.c#L1348) · [SDL_pixels.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b8f5135dfe28497).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_MapRGB](https://wiki.libsdl.org/SDL3/SDL_MapRGB) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L76232)

  Сопоставьте четверку RGBA со значением пикселя для данного format пикселей.

  **Результат:** значение пикселя.

  **Форма вызова [`SDL_MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L76232):**

  ```lm2
  image\sdl\MapRGBA(input_format input_palette input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function сопоставляет значение цвета RGBA с указанным format пикселей и возвращает значение пикселя, наилучшим образом приближающее заданное значение цвета RGBA для данного format пикселей.

  Если указанный format пикселей не имеет альфа-компонента, значение альфа будет игнорироваться (как и в format с палитрой).

  Если format имеет палитру (bit 8), будет возвращен index ближайшего соответствующего цвета в палитре.

  Если format пикселя bpp (глубина цвета) меньше 32-bpp, то неиспользуемые старшие bit return value можно безопасно игнорировать (например, в format 16-bpp return value может быть присвоено Uint16 и аналогично Uint8 для format 8-bpp).

  Найдите значение пикселя, соответствующее четверке RGBA.

  безопасность thread: эту function можно безопасно вызывать из любого thread, если палитра не изменяется.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  са: SDL_GetRGBA
  са: SDL_MapRGB
  са: SDL_MapSurfaceRGBA

  </details>

  **Реализация C:** [SDL_pixels.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=ru#line-1378)

  Источник: [SDL_pixels.c:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_pixels.c#L1377) · [SDL_pixels.h:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d3f241d5ad0b7d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_MapRGBA](https://wiki.libsdl.org/SDL3/SDL_MapRGBA) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L75515)

  Сопоставьте тройку RGB со значением непрозрачного пикселя поверхности.

  **Результат:** значение пикселя.

  **Форма вызова [`SDL_MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L75515):**

  ```lm2
  image\sdl\MapSurfaceRGB(input_surface input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function сопоставляет значение цвета RGB с указанным format пикселей и возвращает значение пикселя, наилучшим образом приближающее заданное значение цвета RGB для данного format пикселей.

  Если поверхность имеет палитру, будет возвращен index ближайшего совпадающего цвета в палитре.

  Если format пикселей поверхности имеет альфа-компонент, он будет возвращен как все bit 1 (полностью непрозрачные).

  Если format пикселя bpp (глубина цвета) меньше 32-bpp, то неиспользуемые старшие bit return value можно безопасно игнорировать (например, в format 16-bpp return value может быть присвоено Uint16 и аналогично Uint8 для format 8-bpp).

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MapSurfaceRGBA

  </details>

  **Реализация C:** [SDL_surface.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2745)

  Источник: [SDL_surface.h:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1590) · [SDL_surface.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1621)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e602f718773fd47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_MapSurfaceRGB](https://wiki.libsdl.org/SDL3/SDL_MapSurfaceRGB) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L75552)

  Сопоставьте четверку RGBA со значением пикселя поверхности.

  **Результат:** значение пикселя.

  **Форма вызова [`SDL_MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L75552):**

  ```lm2
  image\sdl\MapSurfaceRGBA(input_surface input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function сопоставляет значение цвета RGBA с указанным format пикселей и возвращает значение пикселя, наилучшим образом приближающее заданное значение цвета RGBA для данного format пикселей.

  Если format пикселей поверхности не имеет альфа-компонента, значение альфа будет игнорироваться (как и в format с палитрой).

  Если поверхность имеет палитру, будет возвращен index ближайшего совпадающего цвета в палитре.

  Если format пикселя bpp (глубина цвета) меньше 32-bpp, то неиспользуемые старшие bit return value можно безопасно игнорировать (например, в format 16-bpp return value может быть присвоено Uint16 и аналогично Uint8 для format 8-bpp).

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MapSurfaceRGB

  </details>

  **Реализация C:** [SDL_surface.c:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2750)

  Источник: [SDL_surface.h:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1623) · [SDL_surface.h:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79d8e5a08e1d55f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_MapSurfaceRGBA](https://wiki.libsdl.org/SDL3/SDL_MapSurfaceRGBA) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L75336)

  Предварительно умножьте альфу на блок пикселей.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L75336):**

  ```lm2
  image\sdl\PremultiplyAlpha(input_width input_height input_src_format input_src input_src_pitch input_dst_format input_dst input_dst_pitch input_linear)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это безопасно использовать с src == dst, но не для других перекрывающихся областей.

  безопасность thread: одни и те же пиксели назначения не должны использоваться из двух thread одновременно. Безопасно использовать одни и те же исходные пиксели из нескольких thread.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:2664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2664)

  Источник: [SDL_surface.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1208) · [SDL_surface.h:1232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b87bf489a29ced97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PremultiplyAlpha](https://wiki.libsdl.org/SDL3/SDL_PremultiplyAlpha) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L75754)

  Предварительно умножьте альфу на поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L75754):**

  ```lm2
  image\sdl\PremultiplySurfaceAlpha(input_surface input_linear)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это безопасно использовать с src == dst, но не для других перекрывающихся областей.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2674)

  Источник: [SDL_surface.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1234) · [SDL_surface.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04f73bf5d9c2c249).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PremultiplySurfaceAlpha](https://wiki.libsdl.org/SDL3/SDL_PremultiplySurfaceAlpha) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75497)

  Установите дополнительное значение альфа, используемое в операциях копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75497):**

  ```lm2
  image\sdl\SetSurfaceAlphaMod(input_surface input_alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда эта поверхность копируется, во время операции копирования исходное значение альфа модулируется этим значением альфа в соответствии со следующей формулой:

  `srcA = srcA * (alpha / 255)`

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceAlphaMod
  са: SDL_SetSurfaceColorMod

  </details>

  **Реализация C:** [SDL_surface.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-842)

  Источник: [SDL_surface.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L883) · [SDL_surface.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L904)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61457c8ba6505295).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfaceAlphaMod](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceAlphaMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L70466)

  Заполняет 'matrix' для данного YUVColorSpace.

  **Форма вызова [`SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L70466):**

  ```lm2
  image\libwebp\SharpYuvComputeConversionMatrix(input_yuv_color_space input_matrix)
  ```

  **Реализация C:** [sharpyuv_csp.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=ru#line-22)

  Источник: [sharpyuv_csp.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L37) · [sharpyuv_csp.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_17429466862cc877).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L69821)

  Преобразует RGB в YUV420 с использованием алгоритма понижающей дискретизации, который минимизирует артефакты, вызванные субдискретизацией цветности. Это медленнее, чем стандартная понижающая дискретизация (усреднение значений 4 UV ). Предполагается, что изображение будет подвергнуто повышению дискретизации с использованием билинейного фильтра.

  **Форма вызова [`SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L69821):**

  ```lm2
  image\libwebp\SharpYuvConvert(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_yuv_matrix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразует RGB в YUV420 с использованием алгоритма понижающей дискретизации, который минимизирует артефакты, вызванные субдискретизацией цветности. Это медленнее, чем стандартная понижающая дискретизация (усреднение значений 4 UV ). Предполагается, что изображение будет подвергнуто повышению дискретизации с использованием билинейного фильтра.

  Если вместо этого используется ближайший сосед, изображение с повышенным разрешением может выглядеть хуже, чем при стандартном понижении разрешения. r_ptr, g_ptr, b_ptr:  pointer на исходные каналы r, g и b. Должен указывать на buffer uint8_t, если rgb_bit_depth — это 8, или на buffer uint16_t в противном случае. каналы r, g и b. Если rgb_bit_depth > 8, оно должно быть кратно 2. каналы r, g и b.

  Если rgb_bit_depth > 8, оно должно быть кратно 2. Примечание. Входной bit 16 усекается до bit 14 перед преобразованием в yuv. y_ptr, u_ptr, v_ptr: pointer на каналы назначения y, u и v.

  Должен указывать на buffer uint8_t, если yuv_bit_depth — это 8, или на buffer uint16_t в противном случае. y_stride, u_stride, v_stride: Расстояние в byte между двумя соседними по вертикали пикселями в каналах y, u и v. Если yuv_bit_depth > 8, , они должны быть кратны 2. ширина, высота: ширина и высота изображения в пикселях зависят от входного rgb_bit_depth. Эта function вызывает SharpYuvConvertWithOptions с function передачи по умолчанию kSharpYuvTransferFunctionSrgb.

  </details>

  **Реализация C:** [sharpyuv.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-482)

  Источник: [sharpyuv.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L113) · [sharpyuv.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_aa936809a761bd06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L69861)

  **Форма вызова [`SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L69861):**

  ```lm2
  image\libwebp\SharpYuvConvertWithOptions(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_options)
  ```

  **Реализация C:** [sharpyuv.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-510)

  Источник: [sharpyuv.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_a3f16b6895972261).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L68662)

  Возвращает pointer на матрицу для одного из предопределенных цветовых пространств.

  **Форма вызова [`SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L68662):**

  ```lm2
  image\libwebp\SharpYuvGetConversionMatrix(input_matrix_type)
  ```

  <a id="worked-capi_5306b2a0a522c21d"></a>
  **Пример на LMX · `SharpYuvGetConversionMatrix`**

  Сохраним адрес, возвращённый `SharpYuvGetConversionMatrix`, и проверим его перед обращением к данным.

  ```lm2
  @image\libwebp\const_SharpYuvConversionMatrix: address image\libwebp\SharpYuvGetConversionMatrix(matrix_type)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [sharpyuv_csp.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=ru#line-99)

  Источник: [sharpyuv_csp.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L57) · [sharpyuv_csp.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_5306b2a0a522c21d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L71056)

  Возвращает номер версии библиотеки, упакованный в шестнадцатеричном формате. См. SHARPYUV_VERSION.

  **Форма вызова [`SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L71056):**

  ```lm2
  image\libwebp\SharpYuvGetVersion()
  ```

  **Реализация C:** [sharpyuv.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-29)

  Источник: [sharpyuv.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L64) · [sharpyuv.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_923c374bd2f7b612).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70480)

  Всегда следует вызывать для инициализации новой structure SharpYuvOptions перед изменением. Перед использованием object 'options' необходимо, чтобы функция SharpYuvOptionsInit() завершилась успешно.

  **Форма вызова [`SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70480):**

  ```lm2
  image\libwebp\SharpYuvOptionsInit(input_yuv_matrix input_options)
  ```

  **Реализация в заголовке:** [sharpyuv.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=ru#line-163)

  Источник: [sharpyuv.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L160) · [sharpyuv.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_59aa25eea6cdbcaa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70495)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70495):**

  ```lm2
  image\libwebp\SharpYuvOptionsInitInternal(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sharpyuv.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=ru#line-495)

  Источник: [sharpyuv.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L156) · [sharpyuv.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ec3ae1364141ef06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2575)

  Предварительно обработайте пиксели, чтобы преобразовать данные изображения в предварительно умноженный альфа-format. Ресурс: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

  **Форма вызова [`cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2575):**

  ```lm2
  image\cute_png\cp_premultiply(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1654)

  Источник: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_1a750512c208ee2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L72819)

  Проверьте, указывает ли данная информация о цвете на возможность наличия непрозрачных пикселей в изображении PNG. Возвращает true, если изображение может иметь полупрозрачные или невидимые пиксели (оно все равно будет непрозрачным, если такие пиксели не используются). Возвращает false, если изображение может иметь только непрозрачные пиксели. Более подробно, он возвращает true только в том случае, если это type цвета с альфа-каналом или палитра с непрозрачными значениями, или если "key_defined" имеет значение true.

  **Форма вызова [`lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L72819):**

  ```lm2
  image\lodepng\lodepng_can_have_alpha(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3079)

  Источник: [lodepng.h:453](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L453) · [lodepng.h:460](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_c16e3d5f567de123).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_can_have_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460)

- [`image\lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L72616)

  Преобразует необработанный buffer из одного type цвета в другой type цвета на основе структур LodePNGColorMode для описания type входного и выходного цвета. См. справочное руководство в конце этого заголовочного файла, чтобы узнать, какие преобразования цветов поддерживаются. return value = error code LodePNG (0, если все прошло нормально, ошибка, если преобразование не поддерживается). Выходной buffer должен иметь размер (w * h * bpp + 7) / 8, , где bpp — это количество bit на пиксель выходного цветового type (lodepng_get_bpp).

  **Форма вызова [`lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L72616):**

  ```lm2
  image\lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразует необработанный buffer из одного type цвета в другой type цвета на основе структур LodePNGColorMode для описания type входного и выходного цвета. См. справочное руководство в конце этого заголовочного файла, чтобы узнать, какие преобразования цветов поддерживаются. return value = error code LodePNG (0, если все прошло нормально, ошибка, если преобразование не поддерживается). Выходной buffer должен иметь размер (w * h * bpp + 7) / 8, , где bpp — это количество bit на пиксель выходного цветового type (lodepng_get_bpp).

  Для изображений < 8 bpp в конце не должно быть bit заполнения. Для 16-bit на цвет канала используется format с прямым порядком байтов, как это делает PNG. return value — это error code LodePNG.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:3882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3882)

  Источник: [lodepng.h:796](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L796) · [lodepng.h:807](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_332d60c1ae3fab47).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_convert](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807)

- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L72845)

  у него есть альфа-канал? (только цветотип 2 или 6)

  **Форма вызова [`lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L72845):**

  ```lm2
  image\lodepng\lodepng_is_alpha_type(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3063)

  Источник: [lodepng.h:446](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L446) · [lodepng.h:447](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_30f6ba5737c95875).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_is_alpha_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447)

- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L77244)

  указать, следует ли нам обрабатывать изображения iPhone обратно в канонический format или просто передавать их через "as-is"

  **Форма вызова [`stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L77244):**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb(input_flag_true_if_should_convert)
  ```

  **Реализация в заголовке:** [stb_image.h:5082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5082)

  Источник: [stb_image.h:577](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L577) · [stb_image.h:579](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0648a58f911d6bc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_convert_iphone_png_to_rgb](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)

- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L78273)

  **Форма вызова [`stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L78273):**

  ```lm2
  image\stb\stbi_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  **Реализация в заголовке:** [stb_image.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1389)

  Источник: [stb_image.h:479](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479) · [stb_image.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_da7cb34b0f3634d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_convert_wchar_to_utf8](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479)

- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77216)

  **Форма вызова [`stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77216):**

  ```lm2
  image\stb\stbi_hdr_to_ldr_gamma(input_gamma)
  ```

  **Реализация в заголовке:** [stb_image.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1644)

  Источник: [stb_image.h:510](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b1abc6016d0def3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_hdr_to_ldr_gamma](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77221)

  **Форма вызова [`stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77221):**

  ```lm2
  image\stb\stbi_ldr_to_hdr_gamma(input_gamma)
  ```

  **Реализация в заголовке:** [stb_image.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1638)

  Источник: [stb_image.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e788f47e5c5540ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_ldr_to_hdr_gamma](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L79502)

  Возвращает фрагментный shader (в настоящее время только для GLSL). Вы можете переопределить расчеты освещения и запотевания, добавив данные в конец этих расчетов; дополнительную информацию см. в документации #define.

  **Форма вызова [`stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L79502):**

  ```lm2
  image\stb\stbvox_get_fragment_shader_alpha_only()
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1981)

  Источник: [stb_voxel_render.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L520) · [stb_voxel_render.h:525](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6e1739c7604a1c10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L83306)

  Возвращает buffer необработанных данных, содержащий 32-битный buffer данных RGBA. Должно быть освобождено.

  **Форма вызова [`tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L83306):**

  ```lm2
  image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
  ```

  **Реализация C:** [tpng.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=ru#line-262)

  Источник: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tpng.ru.md#method-capi_fccffc9fb2add23b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: tpng: tpng_get_rgba](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)

  <a id="scenario-more_systems_tpng_rgba"></a>
  **Прочитать прозрачность из PNG**

  Передадим tPNG два пикселя PNG: непрозрачный красный и наполовину прозрачный зелёный. Буфер результата содержит RGBA независимо от способа хранения PNG.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsTpngRgba:
      return: int
      run:
          uint: width 0
          uint: height 0
          []uchar: expected [255 0 0 255 0 255 0 128]
          @uchar: rgba image\tpng\tpng_get_rgba(@SystemsFixtures\png[0] length(SystemsFixtures\png) @width @height)
          Standard\assert(rgba != 0 && width = 2 && height = 1)
          Standard\assert(Standard\memcmp(rgba @expected[0] 8) = 0)
          Standard\free(rgba)
          Standard\puts("PNG: opaque red and translucent green")
          return: 0
  ```

  Размер равен 2 × 1, каналы красного пикселя — (255, 0, 0, 255), зелёного — (0, 255, 0, 128). Буфер освобождается приложением.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.lm3&lang=ru&ref=main#line-1)

- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L77249)

  **Форма вызова [`stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L77249):**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb_thread(input_flag_true_if_should_convert)
  ```

  **Реализация в заголовке:** [stb_image.h:5100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5100)

  Источник: [stb_image.h:588](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588) · [stb_image.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_69a41aa08169ad1b).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_convert_iphone_png_to_rgb_thread](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588)

<a id="example-capi_fccffc9fb2add23b"></a>
#### Пример на LMX · `tpng_get_rgba`

Вместо сигнатуры PNG передадим восемь нулевых байтов. В полях ширины и высоты заранее запишем 99.

```lm2
TryPng:
    const_uint8_t_ptr: signature
    @uint32_t: width
    @uint32_t: height
    return: @uint8_t
    run:
        uint32_t: size 8
        return: image\tpng\tpng_get_rgba(signature size width height)
```

Декодер вернёт пустой указатель и обнулит оба поля. Так размеры предыдущего изображения не попадут в результат.

[`tpng_get_rgba`](../../docs/core_catalog/bindings/help/graphics_tpng.ru.md#method-capi_fccffc9fb2add23b) · [Исходные данные](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L93)

**Практические примеры**

- [Прочитать прозрачность из PNG](../../docs/core_catalog/bindings/help/graphics_tpng.ru.md#scenario-more_systems_tpng_rgba)

<a id="family-colors-surface-color"></a>
### Цветовой ключ и настройка поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface` | Поверхность, свойство которой читается или меняется. |
| `r`, `g`, `b` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `key`, `enabled` | Цветовой ключ и его включение: пиксели выбранного цвета исключаются при переносе. |
| `colorspace` | Идентификатор цветового пространства поверхности. |

- [`image\GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75851)

  Получите ключ цвета (прозрачный пиксель) для поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75851):**

  ```lm2
  image\sdl\GetSurfaceColorKey(input_surface input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цветовой ключ — это пиксель format, используемого поверхностью, сгенерированный SDL_MapRGB().

  Если на поверхности не включен цветовой ключ, эта function возвращает false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetSurfaceColorKey
  са: SDL_SurfaceHasColorKey

  </details>

  **Реализация C:** [SDL_surface.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-680)

  Источник: [SDL_surface.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L814) · [SDL_surface.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L834)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5e96ff883299726).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceColorKey](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorKey) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75883)

  Получите дополнительное значение цвета, умноженное на операции блитирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75883):**

  ```lm2
  image\sdl\GetSurfaceColorMod(input_surface input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceAlphaMod
  са: SDL_SetSurfaceColorMod

  </details>

  **Реализация C:** [SDL_surface.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-815)

  Источник: [SDL_surface.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L863) · [SDL_surface.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6939738bc43bed99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceColorMod](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L76367)

  Получите цветовое пространство, используемое поверхностью.

  **Результат:** цветовое пространство, используемое поверхностью, или SDL_COLORSPACE_UNKNOWN, если поверхность — NULL.

  **Форма вызова [`SDL_GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L76367):**

  ```lm2
  image\sdl\GetSurfaceColorspace(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цветовое пространство по умолчанию равно SDL_COLORSPACE_SRGB_LINEAR для format с плавающей запятой, SDL_COLORSPACE_HDR10 для битовых format 10, SDL_COLORSPACE_SRGB для других поверхностей RGB и SDL_COLORSPACE_BT709_FULL для texture YUV.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetSurfaceColorspace

  </details>

  **Реализация C:** [SDL_surface.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-318)

  Источник: [SDL_surface.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L289) · [SDL_surface.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c3ab4c95a4639b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceColorspace](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorspace) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75770)

  Установите цветовой ключ (прозрачный пиксель) на поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75770):**

  ```lm2
  image\sdl\SetSurfaceColorKey(input_surface input_enabled input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цветовой ключ определяет значение пикселя, которое будет считаться прозрачным при блитировании. Например, это можно использовать, чтобы указать, что голубые пиксели должны считаться прозрачными и, следовательно, не отображаться.

  Это пиксель format, используемого поверхностью, сгенерированный SDL_MapRGB().

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceColorKey
  са: SDL_SetSurfaceRLE
  са: SDL_SurfaceHasColorKey

  </details>

  **Реализация C:** [SDL_surface.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-641)

  Источник: [SDL_surface.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L770) · [SDL_surface.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_083bae8c26e20b08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfaceColorKey](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorKey) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75532)

  Установите дополнительное значение цвета, умноженное на операции блитирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75532):**

  ```lm2
  image\sdl\SetSurfaceColorMod(input_surface input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда эта поверхность копируется, во время операции копирования каждый исходный цветовой канал модулируется соответствующим значением цвета в соответствии со следующей формулой:

  `srcC = srcC * (color / 255)`

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceColorMod
  са: SDL_SetSurfaceAlphaMod

  </details>

  **Реализация C:** [SDL_surface.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-791)

  Источник: [SDL_surface.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L836) · [SDL_surface.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e859034e21feb6a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfaceColorMod](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L75433)

  Установите цветовое пространство, используемое поверхностью.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L75433):**

  ```lm2
  image\sdl\SetSurfaceColorspace(input_surface input_colorspace)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установка цветового пространства не меняет пиксели, а только то, как они интерпретируются в операциях с цветом.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceColorspace

  </details>

  **Реализация C:** [SDL_surface.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-308)

  Источник: [SDL_surface.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L268) · [SDL_surface.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aebb3ef3ec4d3d37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfaceColorspace](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorspace) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L76403)

  Возвращает, имеет ли поверхность цветовой ключ.

  **Результат:** true, если поверхность имеет цветовой ключ, в противном случае — false.

  **Форма вызова [`SDL_SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L76403):**

  ```lm2
  image\sdl\SurfaceHasColorKey(input_surface)
  ```

  <a id="worked-capi_3ca8508bb4e2012a"></a>
  **Пример на LMX · `SDL_SurfaceHasColorKey`**

  Сохраним ответ `SurfaceHasColorKey` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\SurfaceHasColorKey(surface)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Безопасно передать NULL `surface` here; он вернет ложь.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetSurfaceColorKey
  са: SDL_GetSurfaceColorKey

  </details>

  **Реализация C:** [SDL_surface.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-667)

  Источник: [SDL_surface.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L797) · [SDL_surface.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ca8508bb4e2012a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SurfaceHasColorKey](https://wiki.libsdl.org/SDL3/SDL_SurfaceHasColorKey) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-colors-statistics"></a>
### Состав цвета и статистика изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `image`, `w`, `h` | Исходные пиксели и размеры изображения. |
| `info`, `mode_in` | Описание цветового режима, по которому читаются пиксели или проверяется тип цвета. |
| `stats` | Изменяемая статистика цветов, накапливаемая при анализе изображения. |

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L72713)

  **Форма вызова [`lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L72713):**

  ```lm2
  image\lodepng\lodepng_color_stats_init(input_stats)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4015)

  Источник: [lodepng.h:897](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897) · [lodepng.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L897)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_9d4781193cb53721).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_stats_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897)

- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L72163)

  Получите LodePNGColorStats изображения. Статистика уже должна быть запущена. Возвращает error code (например, сбой выделения) или 0, если все в порядке.

  **Форма вызова [`lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L72163):**

  ```lm2
  image\lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4050)

  Источник: [lodepng.h:899](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L899) · [lodepng.h:901](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_e1ee1c6a5ff07ba3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_compute_color_stats](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901)

- [`image\njIsColor`](../../docs/core_catalog/bindings/image.lm2#L73238)

  njIsColor: Возвращает 1, если последнее декодированное изображение является цветным (RGB), или 0, если это изображение в оттенках серого. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

  **Форма вызова [`njIsColor`](../../docs/core_catalog/bindings/image.lm2#L73238):**

  ```lm2
  image\nanojpeg\njIsColor()
  ```

  **Реализация C:** [nanojpeg.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-913)

  Источник: [nanojpeg.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L148) · [nanojpeg.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_782971db28315e2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L72851)

  это type оттенков серого? (только цветотип 0 или 4)

  **Форма вызова [`lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L72851):**

  ```lm2
  image\lodepng\lodepng_is_greyscale_type(input_info)
  ```

  <a id="worked-capi_d1be6f62220fd214"></a>
  **Пример на LMX · `lodepng_is_greyscale_type`**

  Сохраним ответ `lodepng_is_greyscale_type` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  uint: flag image\lodepng\lodepng_is_greyscale_type(info)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3059)

  Источник: [lodepng.h:444](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L444) · [lodepng.h:445](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_d1be6f62220fd214).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_is_greyscale_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445)

<a id="family-colors-blend"></a>
### Смешивание цветов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c1` | Адрес изменяемого упакованного цвета. Результат смешивания записывается сюда. |
| `c2` | Накладываемый цвет вместе с его alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L73748)

  TODO: пользовательские format пикселей. Возможно, мы сможем хранить информацию о format пикселей в Olivec_Canvas.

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

  Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

  **Форма вызова [`olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L73748):**

  ```lm2
  image\olive\olivec_blend_color(input_c1 input_c2)
  ```

  <a id="worked-capi_b8fc14b5872f4673"></a>
  **Пример на LMX · `olivec_blend_color`**

  Посчитаем вызовы `olivec_blend_color` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\olive\olivec_blend_color(c1 c2)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [olive.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-535)

  Источник: [olive.c:527](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L527) · [olive.c:418](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_b8fc14b5872f4673).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_blend_color](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
