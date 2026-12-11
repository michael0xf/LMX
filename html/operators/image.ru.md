# Изображения

Изображения — библиотеки cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec и tPNG.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L77065) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2337) | Работа с PNG и распаковка DEFLATE. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71783) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73183) | Декодирование baseline JPEG в буферы библиотеки. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73281) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L74883) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Штрихкоды](image-barcode.ru.md) — `image\barcode`.
- [Захват изображений](image-capture.ru.md) — `image\capture`.
- [QR-коды](image-code.ru.md) — `image\code`.
- [Графика и GPU](image-gpu.ru.md) — `image\gpu`.
- [Изображения в HDF5](image-hdf5.ru.md) — `image\hdf5`.
- [Графические сцены](image-scene.ru.md) — `image\scene`.
- [Спрайты](image-sprite.ru.md) — `image\sprite`.
- [Векторные изображения SVG](image-svg.ru.md) — `image\svg`.
- [Изображения TIFF](image-tiff.ru.md) — `image\tiff`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Декодирование и чтение](image--decoding.ru.md) | 112 |
| [Цвета, палитры и форматы пикселей](image--colors.ru.md) | 66 |
| [Плитки, воксели и связность](image--tiles.ru.md) | 54 |
| [Кадры и анимация](image--animation.ru.md) | 66 |
| [Метаданные и части файла](image--metadata.ru.md) | 59 |
| [Кодирование и запись](image--encoding.ru.md) | 107 |
| [Контексты, память и диагностика](image--utilities.ru.md) | 85 |

## Содержание

- [Поверхности и пиксельные буферы](#purpose-surfaces)
- [Прямоугольники, области и примитивы](#purpose-geometry)
- [Размер, масштаб и фильтрация](#purpose-resize)

<a id="purpose-surfaces"></a>
## Поверхности и пиксельные буферы

Поверхность хранит размеры, формат пикселей и доступ к их памяти. Создайте или загрузите поверхность, выполните преобразования и освободите её после использования; при копировании области учитывайте формат и шаг строки.

Два непрозрачных пикселя в плотно упакованном RGBA8: красный и зелёный. Размер строки здесь — восемь байтов.

```lmx
Pixels:
    size_t: width 2
    size_t: height 1
    [8]u8: rgba [255 0 0 255 0 255 0 255]
```

<a id="family-surfaces-create"></a>
### Создание и освобождение поверхностей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `width`, `height` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `pitch` | Шаг от начала одной строки до начала следующей в байтах. Он учитывает как пиксели, так и промежутки между строками. |
| `format` | Представление пикселя: состав и порядок каналов, тип компонента и разрядность. Выбирайте его для фактически передаваемых данных. |
| `pixels` | Память пикселей для создания поверхности поверх существующего буфера; сохраняйте её до конца использования поверхности. |

- [`image\CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L75247)

  Выделите новую поверхность с определенным format пикселей.

  **Результат:** новая structure SDL_Surface, которая создается, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L75247):**

  ```lm2
  image\sdl\CreateSurface(input_width input_height input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пиксели новой поверхности инициализируются нулями.

  Создайте пустую поверхность соответствующей глубины, используя заданный format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateSurfaceFrom
  са: SDL_DestroySurface

  </details>

  **Реализация C:** [SDL_surface.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-195)

  Источник: [SDL_surface.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L192) · [SDL_surface.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b834c71246af6d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateSurface](https://wiki.libsdl.org/SDL3/SDL_CreateSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\CreateSurfaceFrom`](../../docs/core_catalog/bindings/image.lm2#L75357)

  Выделите новую поверхность с определенным format пикселей и существующими данными пикселей.

  **Результат:** новая structure SDL_Surface, которая создается, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateSurfaceFrom`](../../docs/core_catalog/bindings/image.lm2#L75357):**

  ```lm2
  image\sdl\CreateSurfaceFrom(input_width input_height input_format input_pixels input_pitch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Копирование данных пикселей не производится. Данные пикселей не управляются автоматически; вы должны освободить поверхность, прежде чем освобождать данные пикселей.

  Шаг — это offset в byte от одного ряда пикселей к другому, например.
  `width*4` для `SDL_PIXELFORMAT_RGBA8888`.

  Вы можете передать NULL для пикселей и 0 для шага, чтобы создать поверхность, которую вы позже заполните допустимыми значениями.

  Создайте поверхность RGB из существующего buffer memory, используя заданный format перечисления SDL_PIXELFORMAT_*.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateSurface
  са: SDL_DestroySurface

  </details>

  **Реализация C:** [SDL_surface.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-253)

  Источник: [SDL_surface.c:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L249) · [SDL_surface.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00e5e79faeab20dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateSurfaceFrom](https://wiki.libsdl.org/SDL3/SDL_CreateSurfaceFrom) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L76438)

  Освободите поверхность.

  **Форма вызова [`SDL_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L76438):**

  ```lm2
  image\sdl\DestroySurface(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этой function можно безопасно передать NULL.

  Освободите поверхность, созданную вышеуказанной function.

  потокобезопасность: никакой другой thread не должен использовать поверхность, когда она освобождена.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateSurface
  са: SDL_CreateSurfaceFrom

  </details>

  **Реализация C:** [SDL_surface.c:3069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-3069)

  Источник: [SDL_surface.c:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L3066) · [SDL_surface.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7e433af554a6353).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroySurface](https://wiki.libsdl.org/SDL3/SDL_DestroySurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\DuplicateSurface`](../../docs/core_catalog/bindings/image.lm2#L76343)

  Создает новую поверхность, идентичную существующей поверхности.

  **Результат:** копия поверхности или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_DuplicateSurface`](../../docs/core_catalog/bindings/image.lm2#L76343):**

  ```lm2
  image\sdl\DuplicateSurface(input_surface)
  ```

  <a id="worked-capi_9e071683c79ced76"></a>
  **Пример на LMX · `SDL_DuplicateSurface`**

  Сохраним адрес, возвращённый `DuplicateSurface`, и проверим его перед обращением к данным.

  ```lm2
  @image\sdl\SDL_Surface: address image\sdl\DuplicateSurface(surface)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если исходная поверхность имеет альтернативные изображения, новая поверхность также будет иметь ссылку на них.

  Возвращенную поверхность следует освободить с помощью SDL_DestroySurface().

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroySurface

  </details>

  **Реализация C:** [SDL_surface.c:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2221)

  Источник: [SDL_surface.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1050) · [SDL_surface.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e071683c79ced76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DuplicateSurface](https://wiki.libsdl.org/SDL3/SDL_DuplicateSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-surfaces-copy"></a>
### Копирование и заполнение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface`, `src`, `dst`, `source`, `dest`, `img`, `oc` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `srcrect`, `dstrect`, `x`, `y`, `w`, `h` | Координаты и прямоугольники обрабатываемой области. Исходная и целевая области задаются в координатах своих изображений. |
| `color`, `r`, `g`, `b`, `a` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `sprite` | Спрайт, пиксели которого переносятся на холст. |
| `angle`, `flip`, `scale`, `scaleMode` | Поворот, отражение, масштаб и способ фильтрации при изменении размера. |
| `top_height`, `bottom_height`, `left_width`, `right_width` | Размеры краёв для девятичастного масштабирования; центральная область масштабируется отдельно. |

- [`image\BlitSurface`](../../docs/core_catalog/bindings/image.lm2#L76012)

  Выполняет быстрый перенос от исходной поверхности к целевой поверхности с обрезкой.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BlitSurface`](../../docs/core_catalog/bindings/image.lm2#L76012):**

  ```lm2
  image\sdl\BlitSurface(input_src input_srcrect input_dst input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `srcrect` или `dstrect` — это NULL, вся поверхность (`src` или `dst`) копируется с обеспечением отсечения до `dst->clip_rect`.

  function blit не следует вызывать на заблокированной поверхности.

  Семантика блита для поверхностей со смешением и без него и цветовым ключом определяется следующим образом:

  ```
  RGBA->RGB:
  Source surface blend mode set to SDL_BLENDMODE_BLEND:
  alpha-blend (using the source alpha-channel and per-surface alpha)
  SDL_SRCCOLORKEY ignored.
  Source surface blend mode set to SDL_BLENDMODE_NONE:
  copy RGB.
  if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
  RGB values of the source color key, ignoring alpha in the
  comparison.

  RGB->RGBA:
  Source surface blend mode set to SDL_BLENDMODE_BLEND:
  alpha-blend (using the source per-surface alpha)
  Source surface blend mode set to SDL_BLENDMODE_NONE:
  copy RGB, set destination alpha to source per-surface alpha value.
  both:
  if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
  source color key.

  RGBA->RGBA:
  Source surface blend mode set to SDL_BLENDMODE_BLEND:
  alpha-blend (using the source alpha-channel and per-surface alpha)
  SDL_SRCCOLORKEY ignored.
  Source surface blend mode set to SDL_BLENDMODE_NONE:
  copy all of RGBA to the destination.
  if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
  RGB values of the source color key, ignoring alpha in the
  comparison.

  RGB->RGB:
  Source surface blend mode set to SDL_BLENDMODE_BLEND:
  alpha-blend (using the source per-surface alpha)
  Source surface blend mode set to SDL_BLENDMODE_NONE:
  copy RGB.
  both:
  if SDL_SRCCOLORKEY set, only copy the pixels that do not match the
  source color key.
  ```

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurfaceScaled

  </details>

  **Реализация C:** [SDL_surface.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1026)

  Источник: [SDL_surface.h:1331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1331) · [SDL_surface.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b7fa07421a45bb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_BlitSurface](https://wiki.libsdl.org/SDL3/SDL_BlitSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurface9Grid`](../../docs/core_catalog/bindings/image.lm2#L75991)

  Выполните масштабированный блит с использованием алгоритма сетки 9 до целевой поверхности, которая может иметь другой format.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BlitSurface9Grid`](../../docs/core_catalog/bindings/image.lm2#L75991):**

  ```lm2
  image\sdl\BlitSurface9Grid(input_src input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_scaleMode input_dst input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пиксели исходной поверхности разбиваются на сетку 3x3, используя разные размеры углов для каждого угла, а стороны и центр составляют оставшиеся пиксели. Затем углы масштабируются с помощью `scale` и вписываются в углы целевого прямоугольника. Затем стороны и центр растягиваются на место, чтобы покрыть оставшийся целевой прямоугольник.

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurface

  </details>

  **Реализация C:** [SDL_surface.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1587)

  Источник: [SDL_surface.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1554) · [SDL_surface.h:1588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba0da467e7d1e5b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_BlitSurface9Grid](https://wiki.libsdl.org/SDL3/SDL_BlitSurface9Grid) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceTiled`](../../docs/core_catalog/bindings/image.lm2#L76024)

  Выполните мозаичный блит до целевой поверхности, которая может иметь другой format.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BlitSurfaceTiled`](../../docs/core_catalog/bindings/image.lm2#L76024):**

  ```lm2
  image\sdl\BlitSurfaceTiled(input_src input_srcrect input_dst input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пиксели в `srcrect` будут повторяться столько раз, сколько необходимо для полного заполнения `dstrect`.

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurface

  </details>

  **Реализация C:** [SDL_surface.c:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1362)

  Источник: [SDL_surface.h:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1500) · [SDL_surface.h:1523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1523)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6945a99db09cc76b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_BlitSurfaceTiled](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceTiled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceUnchecked`](../../docs/core_catalog/bindings/image.lm2#L76035)

  Выполняйте только поверхностный блиттинг на низком уровне.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BlitSurfaceUnchecked`](../../docs/core_catalog/bindings/image.lm2#L76035):**

  ```lm2
  image\sdl\BlitSurfaceUnchecked(input_src input_srcrect input_dst input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полуприватная function копирования, которая выполняет низкоуровневое копирование поверхности, предполагая, что входные прямоугольники уже были обрезаны.

  Настройте размытие между двумя поверхностями — разделите его на три части:
  Верхняя часть, SDL_BlitSurface(), выполняет обрезку и проверку прямоугольника.  Нижняя часть является pointer на function ускоренного блитинга низкого уровня.

  Эти части разделены и каждая используется внутри библиотеки в оптимальных местах.  Они экспортируются, поэтому, если вы точно знаете, что делаете, вы можете оптимизировать свой код, вызвав тот, который вам нужен.

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurface

  </details>

  **Реализация C:** [SDL_surface.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1016)

  Источник: [SDL_surface.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1005) · [SDL_surface.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de48f9552a146265).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_BlitSurfaceUnchecked](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceUnchecked) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ClearSurface`](../../docs/core_catalog/bindings/image.lm2#L75608)

  Очистите поверхность определенным цветом с точностью с плавающей запятой.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ClearSurface`](../../docs/core_catalog/bindings/image.lm2#L75608):**

  ```lm2
  image\sdl\ClearSurface(input_surface input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function обрабатывает все format поверхностей и игнорирует любой прямоугольник обрезки.

  Если поверхность имеет вид YUV, предполагается, что цвет находится в цветовом пространстве sRGB, в противном случае предполагается, что цвет находится в цветовом пространстве поверхности.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2687)

  Источник: [SDL_surface.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1252) · [SDL_surface.h:1273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1273)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85c9bef8f650e14b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ClearSurface](https://wiki.libsdl.org/SDL3/SDL_ClearSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\FlipSurface`](../../docs/core_catalog/bindings/image.lm2#L75447)

  Перевернуть поверхность вертикально или горизонтально.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FlipSurface`](../../docs/core_catalog/bindings/image.lm2#L75447):**

  ```lm2
  image\sdl\FlipSurface(input_surface input_flip)
  ```

  <a id="worked-capi_bbdb65bfaabc7fe9"></a>
  **Пример на LMX · `SDL_FlipSurface`**

  Сохраним ответ `FlipSurface` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\FlipSurface(surface flip)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1839)

  Источник: [SDL_surface.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1006) · [SDL_surface.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1019)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbdb65bfaabc7fe9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FlipSurface](https://wiki.libsdl.org/SDL3/SDL_FlipSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RotateSurface`](../../docs/core_catalog/bindings/image.lm2#L75588)

  Возвращает копию поверхности, повернутой на несколько градусов по часовой стрелке.

  **Результат:** повернутая копия поверхности или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_RotateSurface`](../../docs/core_catalog/bindings/image.lm2#L75588):**

  ```lm2
  image\sdl\RotateSurface(input_surface input_angle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Угол поворота может быть отрицательным при вращении против часовой стрелки.

  Если поворот не кратен 90 градусам, полученная поверхность будет больше исходной, а фон будет заполнен цветовой клавишей, если она доступна, или RGBA 255/255/255/0 , если нет.

  Если для `surface` установлено свойство SDL_PROP_SURFACE_ROTATION_FLOAT, новая копия будет иметь установленное скорректированное значение: если свойство вращения — 90, а `angle` — 30, новая поверхность будет иметь значение свойства 60 (то есть: чтобы быть вертикальной по отношению к гравитации, эта поверхность должна вращаться). 60 больше градусов). Однако обратите внимание, что дальнейшее вращение новой поверхности в этом примере приведет к неожиданным результатам, поскольку размер изображения будет изменен и дополнен, чтобы соответствовать углу в градусах, отличному от 90.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_surface.c:2181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2181)

  Источник: [SDL_surface.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1021) · [SDL_surface.h:1048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff34f7f20e896699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RotateSurface](https://wiki.libsdl.org/SDL3/SDL_RotateSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\cp_flip_image_horizontal`](../../docs/core_catalog/bindings/image.lm2#L2563)

  **Форма вызова [`cp_flip_image_horizontal`](../../docs/core_catalog/bindings/image.lm2#L2563):**

  ```lm2
  image\cute_png\cp_flip_image_horizontal(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1359)

  Источник: [cute_png.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_87b5c4379f0af786).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_info_copy`](../../docs/core_catalog/bindings/image.lm2#L72242)

  return value — это error code (0 означает отсутствие ошибки)

  **Форма вызова [`lodepng_info_copy`](../../docs/core_catalog/bindings/image.lm2#L72242):**

  ```lm2
  image\lodepng\lodepng_info_copy(input_dest input_source)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3417)

  Источник: [lodepng.h:776](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L776) · [lodepng.h:777](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_bac932605d2c4710).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_info_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)

- [`image\lodepng_state_copy`](../../docs/core_catalog/bindings/image.lm2#L72255)

  return value — это error code (0 означает отсутствие ошибки)

  **Форма вызова [`lodepng_state_copy`](../../docs/core_catalog/bindings/image.lm2#L72255):**

  ```lm2
  image\lodepng\lodepng_state_copy(input_dest input_source)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5661)

  Источник: [lodepng.h:975](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L975) · [lodepng.h:976](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_75c730d77e3b3d6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_state_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)

- [`image\olivec_fill`](../../docs/core_catalog/bindings/image.lm2#L73665)

  **Фрагмент исходного примера:**

  ```c
  {
      angle += 0.25*PI*dt;

      Olivec_Canvas oc = olivec_canvas(pixels, WIDTH, HEIGHT, WIDTH);

      olivec_fill(oc, BACKGROUND_COLOR);
      for (int ix = 0; ix < GRID_COUNT; ++ix) {
          for (int iy = 0; iy < GRID_COUNT; ++iy) {
              for (int iz = 0; iz < GRID_COUNT; ++iz) {
                  float x = ix*GRID_PAD - GRID_SIZE/2;
                  float y = iy*GRID_PAD - GRID_SIZE/2;
                  float z = Z_START + iz*GRID_PAD;

  ```

  Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

  **Форма вызова [`olivec_fill`](../../docs/core_catalog/bindings/image.lm2#L73665):**

  ```lm2
  image\olive\olivec_fill(input_oc input_color)
  ```

  **Реализация C:** [olive.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-554)

  Источник: [olive.c:419](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419) · [dots3d.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_df883c9ef71b0a37).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_fill](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419)

- [`image\olivec_sprite_copy`](../../docs/core_catalog/bindings/image.lm2#L73410)

  **Форма вызова [`olivec_sprite_copy`](../../docs/core_catalog/bindings/image.lm2#L73410):**

  ```lm2
  image\olive\olivec_sprite_copy(input_oc input_x input_y input_w input_h input_sprite)
  ```

  **Реализация C:** [olive.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-932)

  Источник: [olive.c:435](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435) · [olive.c:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_1a8016188a31f69b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_sprite_copy](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435)

<a id="family-surfaces-access"></a>
### Доступ к памяти поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface` | Поверхность, память которой блокируется для прямого доступа к пикселям. После работы с пикселями передайте ту же поверхность в UnlockSurface. |

- [`image\LockSurface`](../../docs/core_catalog/bindings/image.lm2#L76389)

  Настройте поверхность для прямого доступа к пикселям.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_LockSurface`](../../docs/core_catalog/bindings/image.lm2#L76389):**

  ```lm2
  image\sdl\LockSurface(input_surface)
  ```

  <a id="worked-capi_9e1c11198c5ed9fb"></a>
  **Пример на LMX · `SDL_LockSurface`**

  Сохраним ответ `LockSurface` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\LockSurface(surface)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Между вызовами SDL_LockSurface() / SDL_UnlockSurface(),  вы можете писать и читать `surface->pixels`, используя format пикселей, хранящийся в `surface->format`. Как только вы закончите доступ к поверхности, вам следует использовать SDL_UnlockSurface(), чтобы освободить ее.

  Не все поверхности требуют фиксации. Если `SDL_MUSTLOCK(surface)` оценивается как 0, то вы можете читать и писать на поверхность в любое время, и format пикселей поверхности не изменится.

  Заблокируйте поверхность для прямого доступа к пикселям

  thread-safe: эту function можно вызывать в разных thread с разными поверхностями. Блокировка, упомянутая этой function, делает пиксели доступными для прямого доступа, а не thread-safe блокировкой.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_MUSTLOCK
  са: SDL_UnlockSurface

  </details>

  **Реализация C:** [SDL_surface.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1729)

  Источник: [SDL_surface.c:1726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1726) · [SDL_surface.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e1c11198c5ed9fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LockSurface](https://wiki.libsdl.org/SDL3/SDL_LockSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\UnlockSurface`](../../docs/core_catalog/bindings/image.lm2#L76450)

  Отпустите поверхность после прямого доступа к пикселям.

  **Форма вызова [`SDL_UnlockSurface`](../../docs/core_catalog/bindings/image.lm2#L76450):**

  ```lm2
  image\sdl\UnlockSurface(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разблокировать ранее заблокированную поверхность

  thread-safe: эта function не является thread-safe. Блокировка, упомянутая этой function, делает пиксели доступными для прямого доступа, а не thread-safe блокировкой.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockSurface

  </details>

  **Реализация C:** [SDL_surface.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1756)

  Источник: [SDL_surface.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1753) · [SDL_surface.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c13ec13e3c50459).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnlockSurface](https://wiki.libsdl.org/SDL3/SDL_UnlockSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-surfaces-settings"></a>
### Параметры поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface`, `image` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `blendMode`, `enabled` | Режим смешивания и включение выбранного свойства поверхности. |
| `count` | Место для количества возвращённых альтернативных изображений. |

- [`image\AddSurfaceAlternateImage`](../../docs/core_catalog/bindings/image.lm2#L76356)

  Добавьте альтернативную версию поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddSurfaceAlternateImage`](../../docs/core_catalog/bindings/image.lm2#L76356):**

  ```lm2
  image\sdl\AddSurfaceAlternateImage(input_surface input_image)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function добавляет альтернативную версию этой поверхности, обычно используемую для контента с высокими представлениями DPI, такими как курсоры или значки. Размер, format и содержимое не обязательно должны совпадать с исходной поверхностью, и эти альтернативные версии не будут обновляться при изменении исходной поверхности.

  Эта function добавляет ссылку на альтернативную версию, поэтому вам следует вызвать SDL_DestroySurface() для изображения после этого вызова.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RemoveSurfaceAlternateImages
  са: SDL_GetSurfaceImages
  са: SDL_SurfaceHasAlternateImages

  </details>

  **Реализация C:** [SDL_surface.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-464)

  Источник: [SDL_surface.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L378) · [SDL_surface.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da59074a3c2d01ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_AddSurfaceAlternateImage](https://wiki.libsdl.org/SDL3/SDL_AddSurfaceAlternateImage) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75784)

  Получите режим наложения, используемый для операций копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75784):**

  ```lm2
  image\sdl\GetSurfaceBlendMode(input_surface input_blendMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetSurfaceBlendMode

  </details>

  **Реализация C:** [SDL_surface.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-927)

  Источник: [SDL_surface.h:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L944) · [SDL_surface.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6fe5c0bdc520fbe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceBlendMode](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceBlendMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceImages`](../../docs/core_catalog/bindings/image.lm2#L76097)

  Получите array, включающий все версии поверхности.

  **Результат:** завершенный array pointer NULL SDL_Surface или NULL в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации. Его следует освободить с помощью SDL_free(), когда он больше не нужен.

  **Форма вызова [`SDL_GetSurfaceImages`](../../docs/core_catalog/bindings/image.lm2#L76097):**

  ```lm2
  image\sdl\GetSurfaceImages(input_surface input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает все версии поверхности, причем поверхность запрашивается как первый элемент в возвращаемом array.

  Освобождение array поверхностей не влияет на поверхности в array.
  На них по-прежнему ссылается запрашиваемая поверхность, и они будут очищены обычным способом.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddSurfaceAlternateImage
  са: SDL_RemoveSurfaceAlternateImages
  са: SDL_SurfaceHasAlternateImages

  </details>

  **Реализация C:** [SDL_surface.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-494)

  Источник: [SDL_surface.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L422) · [SDL_surface.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aeba1cf708f9c7a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceImages](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceImages) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceProperties`](../../docs/core_catalog/bindings/image.lm2#L76378)

  Получите свойства, связанные с поверхностью.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetSurfaceProperties`](../../docs/core_catalog/bindings/image.lm2#L76378):**

  ```lm2
  image\sdl\GetSurfaceProperties(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства понимаются SDL:

  - `SDL_PROP_SURFACE_SDR_WHITE_POINT_FLOAT`:  для HDR10 и поверхностей с плавающей запятой, это определяет значение 100% диффузного белого, при этом более высокие значения отображаются в запасе расширенного динамического диапазона. По умолчанию это 203 для поверхностей HDR10 и 1.0 для поверхностей с плавающей запятой.
  - `SDL_PROP_SURFACE_HDR_HEADROOM_FLOAT`: для HDR10 и поверхностей с плавающей запятой определяет максимальный динамический диапазон, используемый содержимым, с точки зрения точки белого SDR. По умолчанию это 0.0, что отключает отображение тонов.
  - `SDL_PROP_SURFACE_TONEMAP_OPERATOR_STRING`: operator тонального отображения, используемый при сжатии поверхности с высоким динамическим диапазоном на другую с более низким динамическим диапазоном. В настоящее время поддерживается "chrome", который использует то же отображение тонов, которое Chrome использует для содержимого HDR, форму "*=N", где N — масштабный коэффициент с плавающей запятой, применяемый в линейном пространстве, и "none", который отключает отображение тонов. По умолчанию это "chrome".
  - `SDL_PROP_SURFACE_HOTSPOT_X_NUMBER`:  — offset пикселей горячей точки от левого края изображения, если эта поверхность используется в качестве курсора.
  - `SDL_PROP_SURFACE_HOTSPOT_Y_NUMBER`: offset пикселя активной точки от верхнего края изображения, если эта поверхность используется в качестве курсора.
  - `SDL_PROP_SURFACE_ROTATION_FLOAT`: на сколько градусов данные поверхности должны быть повернуты по часовой стрелке, чтобы изображение было перевернуто. По умолчанию 0. Используется камерой API, если мобильное устройство ориентировано иначе, чем обеспечивает его камера (т. е. камера всегда обеспечивает портретные изображения, но телефон удерживается в альбомной ориентации). Начиная с SDL 3.4.0.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-295)

  Источник: [SDL_surface.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L221) · [SDL_surface.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3ff48f2a9938158).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceProperties](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RemoveSurfaceAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76444)

  Удалите все альтернативные версии поверхности.

  **Форма вызова [`SDL_RemoveSurfaceAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76444):**

  ```lm2
  image\sdl\RemoveSurfaceAlternateImages(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function удаляет ссылку из всех альтернативных версий, уничтожая их, если это последняя ссылка на них.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddSurfaceAlternateImage
  са: SDL_GetSurfaceImages
  са: SDL_SurfaceHasAlternateImages

  </details>

  **Реализация C:** [SDL_surface.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-592)

  Источник: [SDL_surface.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L450) · [SDL_surface.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65f2c0a89ffc67df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RemoveSurfaceAlternateImages](https://wiki.libsdl.org/SDL3/SDL_RemoveSurfaceAlternateImages) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75419)

  Установите режим наложения, используемый для операций копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L75419):**

  ```lm2
  image\sdl\SetSurfaceBlendMode(input_surface input_blendMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы скопировать поверхность на другую поверхность (или texture) без смешивания с существующими данными, режим наложения поверхности SOURCE должен быть установлен на `SDL_BLENDMODE_NONE`.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceBlendMode

  </details>

  **Реализация C:** [SDL_surface.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-879)

  Источник: [SDL_surface.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L923) · [SDL_surface.h:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L942)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_adca27232af044f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfaceBlendMode](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceBlendMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceRLE`](../../docs/core_catalog/bindings/image.lm2#L75740)

  Установите подсказку ускорения RLE для поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetSurfaceRLE`](../../docs/core_catalog/bindings/image.lm2#L75740):**

  ```lm2
  image\sdl\SetSurfaceRLE(input_surface input_enabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если включен RLE, цветной ключ и альфа-смешение выполняются намного быстрее, но перед прямым доступом к пикселям поверхность должна быть заблокирована.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurface
  са: SDL_LockSurface
  са: SDL_UnlockSurface

  </details>

  **Реализация C:** [SDL_surface.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-608)

  Источник: [SDL_surface.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L732) · [SDL_surface.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c766df9738e9d84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfaceRLE](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceRLE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SurfaceHasAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76396)

  Возвращает информацию о том, имеются ли у поверхности альтернативные версии.

  **Результат:** true, если доступны альтернативные версии, или false в противном случае.

  **Форма вызова [`SDL_SurfaceHasAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L76396):**

  ```lm2
  image\sdl\SurfaceHasAlternateImages(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddSurfaceAlternateImage
  са: SDL_RemoveSurfaceAlternateImages
  са: SDL_GetSurfaceImages

  </details>

  **Реализация C:** [SDL_surface.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-485)

  Источник: [SDL_surface.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L406) · [SDL_surface.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9aba7463a927f3be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SurfaceHasAlternateImages](https://wiki.libsdl.org/SDL3/SDL_SurfaceHasAlternateImages) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SurfaceHasRLE`](../../docs/core_catalog/bindings/image.lm2#L76410)

  Возвращает, включена ли поверхность RLE.

  **Результат:** true, если поверхность включена RLE, в противном случае — false.

  **Форма вызова [`SDL_SurfaceHasRLE`](../../docs/core_catalog/bindings/image.lm2#L76410):**

  ```lm2
  image\sdl\SurfaceHasRLE(input_surface)
  ```

  <a id="worked-capi_88c9b1946c8b541d"></a>
  **Пример на LMX · `SDL_SurfaceHasRLE`**

  Сохраним ответ `SurfaceHasRLE` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\SurfaceHasRLE(surface)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Безопасно передать NULL `surface` here; он вернет ложь.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetSurfaceRLE

  </details>

  **Реализация C:** [SDL_surface.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-628)

  Источник: [SDL_surface.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L754) · [SDL_surface.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L768)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88c9b1946c8b541d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SurfaceHasRLE](https://wiki.libsdl.org/SDL3/SDL_SurfaceHasRLE) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\njGetImageSize`](../../docs/core_catalog/bindings/image.lm2#L73224)

  njGetImageSize: Возвращает размер (в byte) данных изображения, возвращаемых функцией njGetImage(). Если njDecode() завершился неудачно, результат njGetImageSize() не определен.

  **Форма вызова [`njGetImageSize`](../../docs/core_catalog/bindings/image.lm2#L73224):**

  ```lm2
  image\nanojpeg\njGetImageSize()
  ```

  **Реализация C:** [nanojpeg.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-915)

  Источник: [nanojpeg.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L162) · [nanojpeg.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_6f2a7ce8bcc9359a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

<a id="family-surfaces-canvas"></a>
### Холст, подобласти и спрайты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `oc` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `width`, `height`, `w`, `h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `x`, `y` | Координаты и прямоугольники обрабатываемой области. Исходная и целевая области задаются в координатах своих изображений. |
| `pixels` | Начало массива пикселей холста. |
| `stride` | Расстояние между строками Olivec в пикселях. |
| `sprite` | Исходный холст спрайта для смешивания. |

- [`image\olivec_canvas`](../../docs/core_catalog/bindings/image.lm2#L73736)

  **Фрагмент исходного примера:**

  ```c

  Olivec_Canvas vc_render(float dt)
  {
      angle += 0.25*PI*dt;

      Olivec_Canvas oc = olivec_canvas(pixels, WIDTH, HEIGHT, WIDTH);

      olivec_fill(oc, BACKGROUND_COLOR);
      for (int ix = 0; ix < GRID_COUNT; ++ix) {
          for (int iy = 0; iy < GRID_COUNT; ++iy) {
              for (int iz = 0; iz < GRID_COUNT; ++iz) {
                  float x = ix*GRID_PAD - GRID_SIZE/2;
                  float y = iy*GRID_PAD - GRID_SIZE/2;
  ```

  Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

  **Форма вызова [`olivec_canvas`](../../docs/core_catalog/bindings/image.lm2#L73736):**

  ```lm2
  image\olive\olivec_canvas(input_pixels input_width input_height input_stride)
  ```

  **Реализация C:** [olive.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-469)

  Источник: [olive.c:415](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415) · [dots3d.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_4d08bfbc3e4edc02).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_canvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415)

  <a id="scenario-more_systems_olive_clipped_rect"></a>
  **Обрезать прямоугольник по краю изображения**

  Создадим изображение 4 × 3 из 32-битных пикселей и нарисуем непрозрачный прямоугольник, начинающийся за левым краем.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsOliveClippedRect:
      return: int
      run:
          [12]uint: pixels
          image\olive\Olivec_Canvas: canvas image\olive\olivec_canvas(@pixels[0] 4 3 4)
          image\olive\olivec_fill(canvas 0xff000000)
          image\olive\olivec_rect(canvas, -1, 1, 3, 2, 0xff0000ff)
          int: y 0
          while: y < 3
              int: x 0
              while: x < 4
                  uint: expected 0xff000000
                  if: y >= 1 && x < 2
                      expected := 0xff0000ff
                  Standard\assert(pixels[y * 4 + x] = expected)
                  x += 1
              y += 1
          Standard\puts("clipped rectangle: 4 pixels")
          return: 0
  ```

  Закрашены ровно четыре видимых пикселя в двух нижних строках. Остальные сохраняют цвет фона.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_olive_clipped_rect.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_olive_clipped_rect.lm3&lang=ru&ref=main#line-1)

- [`image\olivec_sprite_blend`](../../docs/core_catalog/bindings/image.lm2#L73400)

  **Форма вызова [`olivec_sprite_blend`](../../docs/core_catalog/bindings/image.lm2#L73400):**

  ```lm2
  image\olive\olivec_sprite_blend(input_oc input_x input_y input_w input_h input_sprite)
  ```

  <a id="worked-capi_53acd31effbfe88a"></a>
  **Пример на LMX · `olivec_sprite_blend`**

  Посчитаем вызовы `olivec_sprite_blend` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\olive\olivec_sprite_blend(oc x y w h sprite)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [olive.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-911)

  Источник: [olive.c:434](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434) · [olive.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_53acd31effbfe88a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_sprite_blend](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434)

- [`image\olivec_subcanvas`](../../docs/core_catalog/bindings/image.lm2#L73362)

  **Фрагмент исходного примера:**

  ```c
      vc_term_resize_char_canvas(oc.width, oc.height);
  }

  for (size_t y = 0; y < vc_term_scaled_down_height; ++y) {
      for (size_t x = 0; x < vc_term_scaled_down_width; ++x) {
          Olivec_Canvas soc = olivec_subcanvas(oc, x*VC_TERM_SCALE_DOWN_FACTOR, y*VC_TERM_SCALE_DOWN_FACTOR, VC_TERM_SCALE_DOWN_FACTOR, VC_TERM_SCALE_DOWN_FACTOR);
          uint32_t cp = vc_term_compress_pixels_chunk(soc);
          int r = OLIVEC_RED(cp);
          int g = OLIVEC_GREEN(cp);
          int b = OLIVEC_BLUE(cp);
          int a = OLIVEC_ALPHA(cp);
          r = a*r/255;
          g = a*g/255;
  ```

  Лицензия примера — MIT.

  **Форма вызова [`olivec_subcanvas`](../../docs/core_catalog/bindings/image.lm2#L73362):**

  ```lm2
  image\olive\olivec_subcanvas(input_oc input_x input_y input_w input_h)
  ```

  **Реализация C:** [olive.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-517)

  Источник: [olive.c:416](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416) · [vc.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/vc.c#L528)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_7b79d42358deb4c8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_subcanvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416)

<a id="family-surfaces-stretch"></a>
### Растяжение поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src`, `dst` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `srcrect`, `dstrect` | Координаты и прямоугольники обрабатываемой области. Исходная и целевая области задаются в координатах своих изображений. |
| `scaleMode` | Фильтр изменения размера: метод применяет его при переносе исходного прямоугольника в целевой. |

- [`image\StretchSurface`](../../docs/core_catalog/bindings/image.lm2#L76082)

  Выполните растянутую копию пикселя с одной поверхности на другую.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_StretchSurface`](../../docs/core_catalog/bindings/image.lm2#L76082):**

  ```lm2
  image\sdl\StretchSurface(input_src input_srcrect input_dst input_dstrect input_scaleMode)
  ```

  <a id="worked-capi_5e151f02904689d3"></a>
  **Пример на LMX · `SDL_StretchSurface`**

  Сохраним ответ `StretchSurface` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\StretchSurface(src srcrect dst dstrect scaleMode)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_BlitSurfaceScaled

  </details>

  **Реализация C:** [SDL_stretch.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stretch.c&lang=ru#line-28)

  Источник: [SDL_surface.h:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1477) · [SDL_surface.h:1498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e151f02904689d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StretchSurface](https://wiki.libsdl.org/SDL3/SDL_StretchSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-geometry"></a>
## Прямоугольники, области и примитивы

Прямоугольники задают области изображения, а операции рисования меняют пиксели холста. Для холста шириной W и высотой H допустимы координаты от 0 до W − 1 и от 0 до H − 1.

<a id="family-geometry-regions"></a>
### Прямоугольники и пересечения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `A`, `B`, `a`, `b` | Два прямоугольника для сравнения, пересечения или объединения. |
| `r`, `p`, `frect` | Проверяемый прямоугольник и точка; frect получает прямоугольник с координатами float. |
| `rect`, `rects`, `clip`, `result` | Прямоугольник/массив областей, ограничивающая область и прямоугольник результата. GetSurfaceClipRect записывает rect; SetSurfaceClipRect читает его. |
| `count`, `num_rects`, `points` | Количество прямоугольников или точек в соответствующем массиве; points задаёт точки охватываемой области. |
| `context`, `canvas_width`, `canvas_height`, `nr`, `epsilon` | Контекст упаковки, размеры холста, выходной нормализованный прямоугольник и допуск сравнения координат. |
| `surface`, `dst`, `oc` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `x`, `y`, `w`, `h` | Координаты и прямоугольники обрабатываемой области. Исходная и целевая области задаются в координатах своих изображений. |
| `color` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `X1`, `Y1`, `X2`, `Y2` | Координаты концов отрезка; операция пересечения с прямоугольником обновляет их. |

- [`image\FillSurfaceRect`](../../docs/core_catalog/bindings/image.lm2#L75915)

  Выполните быструю заливку прямоугольника определенным цветом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FillSurfaceRect`](../../docs/core_catalog/bindings/image.lm2#L75915):**

  ```lm2
  image\sdl\FillSurfaceRect(input_dst input_rect input_color)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `color` должен быть пикселем format, используемого поверхностью, и может быть сгенерирован с помощью SDL_MapRGB() или SDL_MapRGBA(). Если значение цвета содержит альфа-компонент, то место назначения просто заполняется этой альфа-информацией, смешивание не происходит.

  Если в месте назначения установлен прямоугольник клипа (установлен с помощью SDL_SetSurfaceClipRect()), то эта function будет заполняться на основе пересечения прямоугольника клипа и `rect`.

  Эта function выполняет быстрое заполнение данного прямоугольника 'color'.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_FillSurfaceRects

  </details>

  **Реализация C:** [SDL_fillrect.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_fillrect.c&lang=ru#line-302)

  Источник: [SDL_fillrect.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_fillrect.c#L299) · [SDL_surface.h:1275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5529e806cd22aa69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FillSurfaceRect](https://wiki.libsdl.org/SDL3/SDL_FillSurfaceRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\FillSurfaceRects`](../../docs/core_catalog/bindings/image.lm2#L75958)

  Выполните быструю заливку набора прямоугольников определенным цветом.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_FillSurfaceRects`](../../docs/core_catalog/bindings/image.lm2#L75958):**

  ```lm2
  image\sdl\FillSurfaceRects(input_dst input_rects input_count input_color)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `color` должен быть пикселем format, используемого поверхностью, и может быть сгенерирован с помощью SDL_MapRGB() или SDL_MapRGBA(). Если значение цвета содержит альфа-компонент, то место назначения просто заполняется этой альфа-информацией, смешивание не происходит.

  Если в месте назначения установлен прямоугольник клипа (установлен с помощью SDL_SetSurfaceClipRect()), то эта function будет заполняться на основе пересечения прямоугольника клипа и `rect`.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_FillSurfaceRect

  </details>

  **Реализация C:** [SDL_fillrect.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_fillrect.c&lang=ru#line-320)

  Источник: [SDL_surface.h:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1303) · [SDL_surface.h:1329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1329)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7910f2e5528358cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_FillSurfaceRects](https://wiki.libsdl.org/SDL3/SDL_FillSurfaceRects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectAndLineIntersection`](../../docs/core_catalog/bindings/image.lm2#L76321)

  Вычислить пересечение прямоугольника и отрезка.

  **Результат:** true, если есть пересечение, и false в противном случае.

  **Форма вызова [`SDL_GetRectAndLineIntersection`](../../docs/core_catalog/bindings/image.lm2#L76321):**

  ```lm2
  image\sdl\GetRectAndLineIntersection(input_rect input_X1 input_Y1 input_X2 input_Y2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function используется для обрезки сегмента линии в прямоугольник. Сегмент линии, полностью находящийся внутри прямоугольника или не пересекающийся, останется неизменным. Сегмент линии, пересекающий прямоугольник с одного или обоих концов, будет обрезан до границы прямоугольника, а новые координаты будут сохранены в `X1`, `Y1`, `X2`,  и/или `Y2` при необходимости.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect_impl.h:313 (SDL_INTERSECTRECTANDLINE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=ru#line-313)

  Источник: [SDL_rect.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L285) · [SDL_rect.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_277bf1ec1ccd3669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectAndLineIntersection](https://wiki.libsdl.org/SDL3/SDL_GetRectAndLineIntersection) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectAndLineIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76190)

  Вычислите пересечение прямоугольника и отрезка линии с точностью float.

  **Результат:** true, если есть пересечение, и false в противном случае.

  **Форма вызова [`SDL_GetRectAndLineIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76190):**

  ```lm2
  image\sdl\GetRectAndLineIntersectionFloat(input_rect input_X1 input_Y1 input_X2 input_Y2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function используется для обрезки сегмента линии в прямоугольник. Сегмент линии, полностью находящийся внутри прямоугольника или не пересекающийся, останется неизменным. Сегмент линии, пересекающий прямоугольник с одного или обоих концов, будет обрезан до границы прямоугольника, а новые координаты будут сохранены в `X1`, `Y1`, `X2`,  и/или `Y2` при необходимости.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  Источник: [SDL_rect.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L499) · [SDL_rect.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_384d1eda67b1f478).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectAndLineIntersectionFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectAndLineIntersectionFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectEnclosingPoints`](../../docs/core_catalog/bindings/image.lm2#L76250)

  Вычислите минимальный прямоугольник, охватывающий набор точек.

  **Результат:** true, если какие-либо точки были заключены в рамки, или false, если все точки находились за пределами прямоугольника отсечения.

  **Форма вызова [`SDL_GetRectEnclosingPoints`](../../docs/core_catalog/bindings/image.lm2#L76250):**

  ```lm2
  image\sdl\GetRectEnclosingPoints(input_points input_count input_clip input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `clip` не NULL, то учитываются только точки внутри прямоугольника отсечения.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect_impl.h:196 (SDL_ENCLOSEPOINTS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=ru#line-196)

  Источник: [SDL_rect.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L264) · [SDL_rect.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6360442198ab2ea4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectEnclosingPoints](https://wiki.libsdl.org/SDL3/SDL_GetRectEnclosingPoints) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectEnclosingPointsFloat`](../../docs/core_catalog/bindings/image.lm2#L76115)

  Вычислите минимальный прямоугольник, охватывающий набор точек, с точностью float.

  **Результат:** true, если какие-либо точки были заключены в рамки, или false, если все точки находились за пределами прямоугольника отсечения.

  **Форма вызова [`SDL_GetRectEnclosingPointsFloat`](../../docs/core_catalog/bindings/image.lm2#L76115):**

  ```lm2
  image\sdl\GetRectEnclosingPointsFloat(input_points input_count input_clip input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `clip` не NULL, то учитываются только точки внутри прямоугольника отсечения.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  Источник: [SDL_rect.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L477) · [SDL_rect.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b496aa033b88de04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectEnclosingPointsFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectEnclosingPointsFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76292)

  Вычислите пересечение двух прямоугольников.

  **Результат:** true, если есть пересечение, и false в противном случае.

  **Форма вызова [`SDL_GetRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76292):**

  ```lm2
  image\sdl\GetRectIntersection(input_A input_B input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `result` равен NULL, эта function вернет false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasRectIntersection

  </details>

  **Реализация в заголовке:** [SDL_rect_impl.h:85 (SDL_INTERSECTRECT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=ru#line-85)

  Источник: [SDL_rect.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L229) · [SDL_rect.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82ef3dccbbe72076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectIntersection](https://wiki.libsdl.org/SDL3/SDL_GetRectIntersection) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

  <a id="scenario-more_systems_sdl_rect_intersection"></a>
  **Найти область пересечения прямоугольников**

  Два прямоугольника описывают области изображения. Найдём их общую часть средствами SDL без создания окна или инициализации видеосистемы.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsSdlRectIntersection:
      return: int
      run:
          image\sdl\SDL_Rect: first
          image\sdl\SDL_Rect: second
          image\sdl\SDL_Rect: overlap
          first\x := 0
          first\y := 0
          first\w := 10
          first\h := 8
          second\x := 6
          second\y := 3
          second\w := 10
          second\h := 10
          Standard\assert(image\sdl\GetRectIntersection(@first @second @overlap))
          Standard\assert(overlap\x = 6 && overlap\y = 3 && overlap\w = 4 && overlap\h = 5)
          second\x := 20
          Standard\assert(image\sdl\HasRectIntersection(@first @second) = 0)
          Standard\assert(image\sdl\GetRectIntersection(@first @second @overlap) = 0)
          Standard\puts("SDL rectangle intersection = (6,3), 4x5")
          return: 0
  ```

  Пересечение начинается в (6, 3) и имеет размер 4 × 5. После переноса второго прямоугольника вправо общей области нет.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sdl_rect_intersection.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sdl_rect_intersection.lm3&lang=ru&ref=main#line-1)

- [`image\GetRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76161)

  Вычислите пересечение двух прямоугольников с точностью float.

  **Результат:** true, если есть пересечение, и false в противном случае.

  **Форма вызова [`SDL_GetRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76161):**

  ```lm2
  image\sdl\GetRectIntersectionFloat(input_A input_B input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `result` равен NULL, эта function вернет false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_HasRectIntersectionFloat

  </details>

  Источник: [SDL_rect.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L442) · [SDL_rect.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4aa595084225e8f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectIntersectionFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectIntersectionFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectUnion`](../../docs/core_catalog/bindings/image.lm2#L76301)

  Вычислить объединение двух прямоугольников.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRectUnion`](../../docs/core_catalog/bindings/image.lm2#L76301):**

  ```lm2
  image\sdl\GetRectUnion(input_A input_B input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect_impl.h:137 (SDL_UNIONRECT)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=ru#line-137)

  Источник: [SDL_rect.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L248) · [SDL_rect.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8a445521ecacdcc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectUnion](https://wiki.libsdl.org/SDL3/SDL_GetRectUnion) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRectUnionFloat`](../../docs/core_catalog/bindings/image.lm2#L76170)

  Вычислите объединение двух прямоугольников с точностью float.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRectUnionFloat`](../../docs/core_catalog/bindings/image.lm2#L76170):**

  ```lm2
  image\sdl\GetRectUnionFloat(input_A input_B input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  Источник: [SDL_rect.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L461) · [SDL_rect.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca570da01f65227f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRectUnionFloat](https://wiki.libsdl.org/SDL3/SDL_GetRectUnionFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75837)

  Получите обтравочный прямоугольник для поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75837):**

  ```lm2
  image\sdl\GetSurfaceClipRect(input_surface input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда `surface` является местом назначения блита, рисуется только область внутри прямоугольника клипа.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetSurfaceClipRect

  </details>

  **Реализация C:** [SDL_surface.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-990)

  Источник: [SDL_surface.h:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L984) · [SDL_surface.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1004)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af34d5eb8e98567b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSurfaceClipRect](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceClipRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\HasRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76502)

  Определите, пересекаются ли два прямоугольника.

  **Результат:** true, если есть пересечение, и false в противном случае.

  **Форма вызова [`SDL_HasRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L76502):**

  ```lm2
  image\sdl\HasRectIntersection(input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если любой pointer равен NULL, function вернет false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRectIntersection

  </details>

  **Реализация в заголовке:** [SDL_rect_impl.h:37 (SDL_HASINTERSECTION)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_rect_impl.h&lang=ru#line-37)

  Источник: [SDL_rect.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L212) · [SDL_rect.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5c29ab4ea1ee0b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasRectIntersection](https://wiki.libsdl.org/SDL3/SDL_HasRectIntersection) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\HasRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76464)

  Определите, пересекаются ли два прямоугольника с точностью float.

  **Результат:** true, если есть пересечение, и false в противном случае.

  **Форма вызова [`SDL_HasRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L76464):**

  ```lm2
  image\sdl\HasRectIntersectionFloat(input_A input_B)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если любой pointer равен NULL, function вернет false.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRectIntersectionFloat

  </details>

  Источник: [SDL_rect.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L425) · [SDL_rect.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dc8582802856e52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_HasRectIntersectionFloat](https://wiki.libsdl.org/SDL3/SDL_HasRectIntersectionFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PointInRect`](../../docs/core_catalog/bindings/image.lm2#L76264)

  Определите, находится ли точка внутри прямоугольника.

  **Результат:** true, если `p` содержится в `r`, в противном случае — false.

  **Форма вызова [`SDL_PointInRect`](../../docs/core_catalog/bindings/image.lm2#L76264):**

  ```lm2
  image\sdl\PointInRect(input_p input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Точка считается частью прямоугольника, если `p` и `r` не являются NULL, а координаты x и y `p` находятся >= в верхнем левом углу прямоугольника и < x+w и y+h прямоугольника. Таким образом, прямоугольник 1x1 рассматривает точку (0,0)
   как "inside", а (0,1) ) как нет.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-158)

  Источник: [SDL_rect.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L137) · [SDL_rect.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20e87a0d37832af6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PointInRect](https://wiki.libsdl.org/SDL3/SDL_PointInRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PointInRectFloat`](../../docs/core_catalog/bindings/image.lm2#L76129)

  Определите, находится ли точка внутри прямоугольника с плавающей запятой.

  **Результат:** true, если `p` содержится в `r`, в противном случае — false.

  **Форма вызова [`SDL_PointInRectFloat`](../../docs/core_catalog/bindings/image.lm2#L76129):**

  ```lm2
  image\sdl\PointInRectFloat(input_p input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Точка считается частью прямоугольника, если `p` и `r` не являются NULL, а координаты x и y `p` находятся >= в верхнем левом углу прямоугольника и <= x+w и y+h прямоугольника. Таким образом, прямоугольник 1x1 учитывает точки (0,0)  и (0,1) as "inside" и (0,2) ) - нет.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-331)

  Источник: [SDL_rect.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L310) · [SDL_rect.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b54baadcfa4eb88e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_PointInRectFloat](https://wiki.libsdl.org/SDL3/SDL_PointInRectFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectEmpty`](../../docs/core_catalog/bindings/image.lm2#L76526)

  Определите, имеет ли прямоугольник площадь.

  **Результат:** true, если прямоугольник имеет вид "empty", в противном случае — false.

  **Форма вызова [`SDL_RectEmpty`](../../docs/core_catalog/bindings/image.lm2#L76526):**

  ```lm2
  image\sdl\RectEmpty(input_r)
  ```

  <a id="worked-capi_5158685a8abf0c25"></a>
  **Пример на LMX · `SDL_RectEmpty`**

  Сохраним ответ `RectEmpty` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\RectEmpty(r)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этой function прямоугольник считается "empty", если `r` равен NULL или если ширина и/или высота `r` <= 0.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-182)

  Источник: [SDL_rect.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L164) · [SDL_rect.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5158685a8abf0c25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RectEmpty](https://wiki.libsdl.org/SDL3/SDL_RectEmpty) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectEmptyFloat`](../../docs/core_catalog/bindings/image.lm2#L76488)

  Определите, занимает ли прямоугольник с плавающей запятой место.

  **Результат:** true, если прямоугольник имеет вид "empty", в противном случае — false.

  **Форма вызова [`SDL_RectEmptyFloat`](../../docs/core_catalog/bindings/image.lm2#L76488):**

  ```lm2
  image\sdl\RectEmptyFloat(input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этой function прямоугольник считается "empty", если `r` равен NULL или если ширина и/или высота `r` < 0.0f.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-355)

  Источник: [SDL_rect.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L337) · [SDL_rect.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e4b182a7cf6a03c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RectEmptyFloat](https://wiki.libsdl.org/SDL3/SDL_RectEmptyFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectToFRect`](../../docs/core_catalog/bindings/image.lm2#L76276)

  Преобразование SDL_Rect в SDL_FRect

  **Форма вызова [`SDL_RectToFRect`](../../docs/core_catalog/bindings/image.lm2#L76276):**

  ```lm2
  image\sdl\RectToFRect(input_rect input_frect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-129)

  Источник: [SDL_rect.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L118) · [SDL_rect.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bfb0453c131512e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RectToFRect](https://wiki.libsdl.org/SDL3/SDL_RectToFRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectsEqual`](../../docs/core_catalog/bindings/image.lm2#L76515)

  Определите, равны ли два прямоугольника.

  **Результат:** true, если прямоугольники равны, и false в противном случае.

  **Форма вызова [`SDL_RectsEqual`](../../docs/core_catalog/bindings/image.lm2#L76515):**

  ```lm2
  image\sdl\RectsEqual(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прямоугольники считаются равными, если оба они не NULL и все их x, y, ширина и высота совпадают.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_rect.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-206)

  Источник: [SDL_rect.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L187) · [SDL_rect.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8cb12d90c5337b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RectsEqual](https://wiki.libsdl.org/SDL3/SDL_RectsEqual) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectsEqualEpsilon`](../../docs/core_catalog/bindings/image.lm2#L76145)

  Определите, равны ли два прямоугольника с плавающей запятой в пределах некоторого заданного эпсилона.

  **Результат:** true, если прямоугольники равны, и false в противном случае.

  **Форма вызова [`SDL_RectsEqualEpsilon`](../../docs/core_catalog/bindings/image.lm2#L76145):**

  ```lm2
  image\sdl\RectsEqualEpsilon(input_a input_b input_epsilon)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прямоугольники считаются равными, если оба они не равны NULL и каждый из их x, y, ширины и высоты находится в пределах `epsilon` друг от друга. Если вы не знаете, какое значение использовать для `epsilon`, вместо этого вам следует вызвать function SDL_RectsEqualFloat.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RectsEqualFloat

  </details>

  **Реализация в заголовке:** [SDL_rect.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-385)

  Источник: [SDL_rect.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L360) · [SDL_rect.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1495063b837d3d73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RectsEqualEpsilon](https://wiki.libsdl.org/SDL3/SDL_RectsEqualEpsilon) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\RectsEqualFloat`](../../docs/core_catalog/bindings/image.lm2#L76477)

  Определите, равны ли два прямоугольника с плавающей запятой в пределах эпсилона по умолчанию.

  **Результат:** true, если прямоугольники равны, и false в противном случае.

  **Форма вызова [`SDL_RectsEqualFloat`](../../docs/core_catalog/bindings/image.lm2#L76477):**

  ```lm2
  image\sdl\RectsEqualFloat(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прямоугольники считаются равными, если оба они не равны NULL и каждый из их x, y, ширины и высоты находится в пределах SDL_FLT_EPSILON друг от друга. Часто это разумный способ сравнить два прямоугольника с плавающей запятой и справиться с небольшими различиями в точности вычислений с плавающей запятой, которые имеют тенденцию всплывать.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RectsEqualEpsilon

  </details>

  **Реализация в заголовке:** [SDL_rect.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_rect.h&lang=ru#line-420)

  Источник: [SDL_rect.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L395) · [SDL_rect.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_rect.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e9ddef1d318fb82d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RectsEqualFloat](https://wiki.libsdl.org/SDL3/SDL_RectsEqualFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75898)

  Установите прямоугольник отсечения для поверхности.

  **Результат:** true, если прямоугольник пересекает поверхность, в противном случае — false, и блики будут полностью обрезаны.

  **Форма вызова [`SDL_SetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L75898):**

  ```lm2
  image\sdl\SetSurfaceClipRect(input_surface input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда `surface` является местом назначения блита, рисуется только область внутри прямоугольника клипа.

  Обратите внимание, что блики автоматически обрезаются по краям исходной и целевой поверхностей.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetSurfaceClipRect

  </details>

  **Реализация C:** [SDL_surface.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-967)

  Источник: [SDL_surface.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L960) · [SDL_surface.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52532f219bda340f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetSurfaceClipRect](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceClipRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\olivec_normalize_rect`](../../docs/core_catalog/bindings/image.lm2#L73720)

  Целью этой function является создание двух диапазонов x1..x2 и y1..y2, которые гарантированно можно будет безопасно перебирать по холсту размером pixels_width по pixels_height без каких-либо проверок границ.

  **Форма вызова [`olivec_normalize_rect`](../../docs/core_catalog/bindings/image.lm2#L73720):**

  ```lm2
  image\olive\olivec_normalize_rect(input_x input_y input_w input_h input_canvas_width input_canvas_height input_nr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Olivec_Normalized_Rect номер = {0}; if (olivec_normalize_rect(x, y, w, h, WIDTH, HEIGHT, &nr)) { for (int x = nr.x1; x <= nr.x2; ++x) { for (int y = nr.y1; y <= nr.y2; ++y) { OLIVEC_PIXEL(oc, x, y) = 0x69696969; } } } else { // Прямоугольник невидим, потому что он полностью находится за пределами границ }

  </details>

  **Реализация C:** [olive.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-480)

  Источник: [olive.c:449](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L449) · [olive.c:461](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_40b10d4f82dc2b17).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_normalize_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)

- [`image\olivec_rect`](../../docs/core_catalog/bindings/image.lm2#L73637)

  **Форма вызова [`olivec_rect`](../../docs/core_catalog/bindings/image.lm2#L73637):**

  ```lm2
  image\olive\olivec_rect(input_oc input_x input_y input_w input_h input_color)
  ```

  **Реализация C:** [olive.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-563)

  Источник: [olive.c:420](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420) · [olive.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_259a65bacebe7e97).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420)

- [`image\stbrp_pack_rects`](../../docs/core_catalog/bindings/image.lm2#L78948)

  В основном для внутреннего использования, но это максимальное поддерживаемое значение координат.

  **Форма вызова [`stbrp_pack_rects`](../../docs/core_catalog/bindings/image.lm2#L78948):**

  ```lm2
  image\stb\stbrp_pack_rects(input_context input_rects input_num_rects)
  ```

  **Реализация в заголовке — варианты исходников:** [stb_rect_pack.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-547) · [stb_truetype.h:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4043)

  Источник: [stb_rect_pack.h:89](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L89) · [stb_rect_pack.h:91](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_7089a08a9068cff7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

  <a id="scenario-stb-pack-atlas"></a>
  **Уложить прямоугольники в атлас текстур**

  Уложим два квадрата 4×4 и два прямоугольника 8×2 в атлас 8×8. Для работы упаковщику предоставим восемь узлов временного состояния.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/image.lm2"

  StbPackAtlas:
      return: int
      run:
          image\stb\stbrp_context: context
          [8]image\stb\stbrp_node: nodes
          [4]image\stb\stbrp_rect: items
          int: i 0
          while: i < 4
              items[i]\id := i
              items[i]\w := 4
              items[i]\h := 4
              if: i >= 2
                  items[i]\w := 8
                  items[i]\h := 2
              i += 1
          image\stbrp_init_target(@context 8 8 @nodes[0] 8)
          if: image\stbrp_pack_rects(@context @items[0] 4) != 1
              return: 1
          i := 0
          while: i < 4
              if: items[i]\was_packed = 0 || items[i]\x + items[i]\w > 8 || items[i]\y + items[i]\h > 8
                  return: 1
              int: j 0
              while: j < i
                  int: separate items[i]\x + items[i]\w <= items[j]\x || items[j]\x + items[j]\w <= items[i]\x || items[i]\y + items[i]\h <= items[j]\y || items[j]\y + items[j]\h <= items[i]\y
                  if: separate = 0
                      return: 1
                  j += 1
              i += 1
          Standard\puts("stb-pack-atlas: ok")
          return: 0
  ```

  Все четыре элемента получают координаты внутри атласа. Проверка каждой пары подтверждает, что их области не пересекаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=ru&ref=main#line-1)

<a id="family-geometry-drawing"></a>
### Рисование фигур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `rx`, `ry` | Радиус окружности либо радиусы эллипса по двум осям. |
| `width`, `height` | Размеры холста, по которым ограничивается охватывающая область треугольника. |
| `oc` | Холст назначения. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2`, `x3`, `y3`, `w`, `h` | Координаты и прямоугольники обрабатываемой области. Исходная и целевая области задаются в координатах своих изображений. |
| `color`, `c1`, `c2`, `c3` | Цвет или его компоненты. Отдельные каналы и упакованный цвет передаются в представлении, указанном в сигнатуре метода. |
| `cx`, `cy`, `lx`, `ly`, `hx`, `hy`, `nx`, `ny` | Центр, радиусы и границы фигуры в координатах холста. |
| `sprite`, `texture` | Исходные пиксели спрайта или текстуры. |
| `tx1`, `ty1`, `tx2`, `ty2`, `tx3`, `ty3`, `z1`, `z2`, `z3` | Текстурные координаты и глубины вершин для текстурированного треугольника. |

- [`image\olivec_circle`](../../docs/core_catalog/bindings/image.lm2#L73654)

  **Фрагмент исходного примера:**

  ```c

              uint32_t r = ix*255/GRID_COUNT;
              uint32_t g = iy*255/GRID_COUNT;
              uint32_t b = iz*255/GRID_COUNT;
              uint32_t color = 0xFF000000 | (r<<(0*8)) | (g<<(1*8)) | (b<<(2*8));
              olivec_circle(oc, (x + 1)/2*WIDTH, (y + 1)/2*HEIGHT, CIRCLE_RADIUS, color);
          }
      }
  }

  size_t size = 8;
  olivec_text(oc, "aboba", ABOBA_PADDING, HEIGHT - ABOBA_PADDING - olivec_default_font.height*size, olivec_default_font, size, 0xFFFFFFFF);

  ```

  Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

  **Форма вызова [`olivec_circle`](../../docs/core_catalog/bindings/image.lm2#L73654):**

  ```lm2
  image\olive\olivec_circle(input_oc input_cx input_cy input_r input_color)
  ```

  **Реализация C:** [olive.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-612)

  Источник: [olive.c:422](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422) · [dots3d.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_34da2eadac15f32b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_circle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422)

- [`image\olivec_ellipse`](../../docs/core_catalog/bindings/image.lm2#L73600)

  **Форма вызова [`olivec_ellipse`](../../docs/core_catalog/bindings/image.lm2#L73600):**

  ```lm2
  image\olive\olivec_ellipse(input_oc input_cx input_cy input_rx input_ry input_color)
  ```

  **Реализация C:** [olive.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-592)

  Источник: [olive.c:423](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423) · [olive.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_5066820c9d23df8b).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_ellipse](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423)

- [`image\olivec_line`](../../docs/core_catalog/bindings/image.lm2#L73619)

  TODO: линии разной толщины.

  **Форма вызова [`olivec_line`](../../docs/core_catalog/bindings/image.lm2#L73619):**

  ```lm2
  image\olive\olivec_line(input_oc input_x1 input_y1 input_x2 input_y2 input_color)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO: AA для линии

  </details>

  **Реализация C:** [olive.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-644)

  Источник: [olive.c:643](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L643) · [olive.c:424](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_f122704adca9e1c9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_line](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425)

- [`image\olivec_normalize_triangle`](../../docs/core_catalog/bindings/image.lm2#L73780)

  **Форма вызова [`olivec_normalize_triangle`](../../docs/core_catalog/bindings/image.lm2#L73780):**

  ```lm2
  image\olive\olivec_normalize_triangle(input_width input_height input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_lx input_hx input_ly input_hy)
  ```

  **Реализация C:** [olive.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-757)

  Источник: [olive.c:426](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426) · [olive.c:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_c48b262c45308fc4).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_normalize_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426)

- [`image\olivec_pixel_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73381)

  TODO: olivec_pixel_bilinear  не проверяет выход за пределы поля. Но, возможно, этого и не должно быть. Возможно, это ответственность вызывающего function.

  **Форма вызова [`olivec_pixel_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73381):**

  ```lm2
  image\olive\olivec_pixel_bilinear(input_sprite input_nx input_ny input_w input_h)
  ```

  <a id="worked-capi_4722bec7f1f36495"></a>
  **Пример на LMX · `olivec_pixel_bilinear`**

  Сверим ответ `olivec_pixel_bilinear` с контрольным значением `expected` того же типа.

  ```lm2
  uint32_t: observed image\olive\olivec_pixel_bilinear(sprite nx ny w h)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [olive.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-957)

  Источник: [olive.c:955](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L955) · [olive.c:437](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_4722bec7f1f36495).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_pixel_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)

- [`image\olivec_sprite_copy_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73420)

  **Форма вызова [`olivec_sprite_copy_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73420):**

  ```lm2
  image\olive\olivec_sprite_copy_bilinear(input_oc input_x input_y input_w input_h input_sprite)
  ```

  **Реализация C:** [olive.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-997)

  Источник: [olive.c:436](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436) · [olive.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_d78e2fb7afe62b67).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_sprite_copy_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436)

- [`image\olivec_triangle`](../../docs/core_catalog/bindings/image.lm2#L73533)

  TODO: AA для треугольника

  **Форма вызова [`olivec_triangle`](../../docs/core_catalog/bindings/image.lm2#L73533):**

  ```lm2
  image\olive\olivec_triangle(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_color)
  ```

  **Реализация C:** [olive.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-876)

  Источник: [olive.c:875](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L875) · [olive.c:428](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_ef98a55772782ac9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)

- [`image\olivec_triangle3c`](../../docs/core_catalog/bindings/image.lm2#L73560)

  **Фрагмент исходного примера:**

  ```c
      float x2 = WIDTH/8, y2 = HEIGHT/2;
      float x3 = WIDTH*7/8, y3 = HEIGHT*7/8;
      rotate_point(&x1, &y1);
      rotate_point(&x2, &y2);
      rotate_point(&x3, &y3);
      olivec_triangle3c(oc, x1, y1, x2, y2, x3, y3, 0xFF2020FF, 0xFF20FF20, 0xFFFF2020);
  }

  // Circle
  {
      float x = circle_x + circle_dx*dt;
      if (x - CIRCLE_RADIUS < 0 || x + CIRCLE_RADIUS >= WIDTH) {
          circle_dx *= -1;
  ```

  Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

  **Форма вызова [`olivec_triangle3c`](../../docs/core_catalog/bindings/image.lm2#L73560):**

  ```lm2
  image\olive\olivec_triangle3c(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_c1 input_c2 input_c3)
  ```

  **Реализация C:** [olive.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-784)

  Источник: [olive.c:429](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429) · [triangle.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_67b1a70f34528390).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3c](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429)

- [`image\olivec_triangle3uv`](../../docs/core_catalog/bindings/image.lm2#L73488)

  **Форма вызова [`olivec_triangle3uv`](../../docs/core_catalog/bindings/image.lm2#L73488):**

  ```lm2
  image\olive\olivec_triangle3uv(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
  ```

  **Реализация C:** [olive.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-816)

  Источник: [olive.c:431](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431) · [olive.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_a3daab9f275e26b5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3uv](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431)

- [`image\olivec_triangle3uv_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73509)

  **Форма вызова [`olivec_triangle3uv_bilinear`](../../docs/core_catalog/bindings/image.lm2#L73509):**

  ```lm2
  image\olive\olivec_triangle3uv_bilinear(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
  ```

  **Реализация C:** [olive.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-843)

  Источник: [olive.c:432](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432) · [olive.c:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_1cf1fd9093b0bd61).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3uv_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432)

- [`image\olivec_triangle3z`](../../docs/core_catalog/bindings/image.lm2#L73447)

  **Фрагмент исходного примера:**

  ```c

      Vector2 p1 = project_2d_scr(project_3d_2d(v1));
      Vector2 p2 = project_2d_scr(project_3d_2d(v2));
      Vector2 p3 = project_2d_scr(project_3d_2d(v3));

      olivec_triangle3z(zb1, p1.x, p1.y, p2.x, p2.y, p3.x, p3.y, 1.0f/v1.z, 1.0f/v2.z, 1.0f/v3.z);
      olivec_triangle3c(oc1, p1.x, p1.y, p2.x, p2.y, p3.x, p3.y, 0xFF1818FF, 0xFF18FF18, 0xFFFF1818);
  }

  Olivec_Canvas oc2 = olivec_canvas(pixels2, WIDTH, HEIGHT, WIDTH);
  olivec_fill(oc2, 0xFF181818);
  Olivec_Canvas zb2 = olivec_canvas((uint32_t*)zbuffer2, WIDTH, HEIGHT, WIDTH);
  olivec_fill(zb2, 0);
  ```

  Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

  **Форма вызова [`olivec_triangle3z`](../../docs/core_catalog/bindings/image.lm2#L73447):**

  ```lm2
  image\olive\olivec_triangle3z(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_z1 input_z2 input_z3)
  ```

  **Реализация C:** [olive.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-800)

  Источник: [olive.c:430](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430) · [triangle3d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_e6b34a0c406fae41).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3z](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430)

<a id="family-geometry-points"></a>
### Проверка координат

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `oc`, `x`, `y` | Холст и проверяемая точка для olivec_in_bounds. |
| `mm`, `bounds` | Построитель воксельного mesh и выходной массив границ `bounds[2][3]`. |

- [`image\olivec_in_bounds`](../../docs/core_catalog/bindings/image.lm2#L73344)

  **Форма вызова [`olivec_in_bounds`](../../docs/core_catalog/bindings/image.lm2#L73344):**

  ```lm2
  image\olive\olivec_in_bounds(input_oc input_x input_y)
  ```

  **Реализация C:** [olive.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-638)

  Источник: [olive.c:417](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417) · [olive.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_72a92ba9e6bc5650).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_in_bounds](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417)

- [`image\stbvox_get_bounds`](../../docs/core_catalog/bindings/image.lm2#L79252)

  Устанавливает глобальные координаты для этого фрагмента, например, (0,0,0) относительные координаты будут в (x,y,z) в глобальных координатах.

  **Форма вызова [`stbvox_get_bounds`](../../docs/core_catalog/bindings/image.lm2#L79252):**

  ```lm2
  image\stb\stbvox_get_bounds(input_mm input_bounds)
  ```

  <a id="worked-capi_cb83e165e06122e7"></a>
  **Пример на LMX · `stbvox_get_bounds`**

  Посчитаем вызовы `stbvox_get_bounds` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\stb\stbvox_get_bounds(mm bounds)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [stb_voxel_render.h:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3619)

  Источник: [stb_voxel_render.h:481](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L481) · [stb_voxel_render.h:484](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cb83e165e06122e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="example-capi_72a92ba9e6bc5650"></a>
#### Пример на LMX · `olivec_in_bounds`

Проверим, входит ли пиксель (1, 2) в холст шириной 2 и высотой 3.

```lm2
LastPixel:
    image\olive\Olivec_Canvas: canvas
    return: native_bool
    run:
        int: column 1
        int: row 2
        return: image\olive\olivec_in_bounds(canvas column row)
```

Нумерация начинается с нуля. Метод подтверждает, что это последняя допустимая позиция в обеих координатах.

[`olivec_in_bounds`](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_72a92ba9e6bc5650) · [Исходные данные](../../docs/core_catalog/bindings/graphics_olive.help.lm2#L56) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_olive.help.lm2#L71)

**Практические примеры**

- [Обрезать прямоугольник по краю изображения](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#scenario-more_systems_olive_clipped_rect)

<a id="family-geometry-packing"></a>
### Настройка упаковки прямоугольников

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `context`, `nodes`, `num_nodes` | Контекст упаковки, рабочий массив узлов и число доступных узлов. Массив остаётся доступным во время упаковки. |
| `width`, `height` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `allow_out_of_mem`, `heuristic` | Разрешение нехватки рабочих узлов и выбранная эвристика размещения. |

- [`image\stbrp_init_target`](../../docs/core_catalog/bindings/image.lm2#L78933)

  **Форма вызова [`stbrp_init_target`](../../docs/core_catalog/bindings/image.lm2#L78933):**

  ```lm2
  image\stb\stbrp_init_target(input_context input_width input_height input_nodes input_num_nodes)
  ```

  **Реализация в заголовке — варианты исходников:** [stb_rect_pack.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-262) · [stb_truetype.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_truetype.h&lang=ru#line-4032)

  Источник: [stb_rect_pack.h:131](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L131) · [stb_rect_pack.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_rect_pack.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8ef482fd5e940770).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/bindings/image.lm2#L78904)

  Инициализировать упаковщик прямоугольников, чтобы: упаковать прямоугольник размером 'width' на 'height' по размерам, используя временное storage, предоставляемое array 'nodes' длиной 'num_nodes'.

  **Форма вызова [`stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/bindings/image.lm2#L78904):**

  ```lm2
  image\stb\stbrp_setup_allow_out_of_mem(input_context input_allow_out_of_mem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы должны вызывать эту function каждый раз, когда начинаете упаковывать новую цель.

  function "shutdown" нет. memory 'nodes' должна оставаться действительной для следующего вызова (или вызовов) stbrp_pack_rects(), но может быть освобождена после завершения вызова (или вызовов).

  Примечание. Чтобы гарантировать наилучшие результаты, выполните одно из следующих действий:
  1. убедитесь, что 'num_nodes' >= 'width'
   или 2. вызовите stbrp_allow_out_of_mem(), определенный ниже с помощью 'allow_out_of_mem = 1'

  Если вы не выполните ни одно из вышеперечисленных действий, ширина будет квантована до кратных малых целых чисел, чтобы гарантировать, что алгоритму не исчерпается временная memory.

  Если вы сделаете #2, то будет использоваться неквантованный алгоритм, но у алгоритма может не хватить временной memory, и он не сможет упаковать некоторые прямоугольники.

  </details>

  **Реализация в заголовке:** [stb_rect_pack.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-242)

  Источник: [stb_rect_pack.h:132](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L132) · [stb_rect_pack.h:152](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cc91fb9034ef88a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbrp_setup_heuristic`](../../docs/core_catalog/bindings/image.lm2#L78916)

  При необходимости вызовите эту function после инициализации, но перед выполнением какой-либо упаковки, чтобы изменить обработку сценария нехватки временной memory, описанного выше. Если вы снова вызовете init, оно будет сброшено до значения по умолчанию (false).

  **Форма вызова [`stbrp_setup_heuristic`](../../docs/core_catalog/bindings/image.lm2#L78916):**

  ```lm2
  image\stb\stbrp_setup_heuristic(input_context input_heuristic)
  ```

  <a id="worked-capi_00aefcbf38860088"></a>
  **Пример на LMX · `stbrp_setup_heuristic`**

  Вызовем `stbrp_setup_heuristic` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\stb\stbrp_setup_heuristic(context heuristic)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [stb_rect_pack.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_rect_pack.h&lang=ru#line-230)

  Источник: [stb_rect_pack.h:153](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L153) · [stb_rect_pack.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_rect_pack.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_00aefcbf38860088).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-geometry-barycentric"></a>
### Барицентрические координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x1`, `y1`, `x2`, `y2`, `x3`, `y3`, `xp`, `yp` | Три вершины треугольника и проверяемая точка. |
| `u1`, `u2`, `det` | Выходные числители барицентрических координат и определитель. Нормированные координаты получаются делением на det. |

- [`image\olivec_barycentric`](../../docs/core_catalog/bindings/image.lm2#L73696)

  примечание: мы подразумеваем u3 = det - u1 - u2

  **Форма вызова [`olivec_barycentric`](../../docs/core_catalog/bindings/image.lm2#L73696):**

  ```lm2
  image\olive\olivec_barycentric(input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_xp input_yp input_u1 input_u2 input_det)
  ```

  <a id="worked-capi_c8ba4b084c05d9cb"></a>
  **Пример на LMX · `olivec_barycentric`**

  Сохраним ответ `olivec_barycentric` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  native_bool: flag image\olive\olivec_barycentric(x1 y1 x2 y2 x3 y3 xp yp u1 u2 det)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [olive.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-744)

  Источник: [olive.c:743](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L743) · [olive.c:427](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_c8ba4b084c05d9cb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_barycentric](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)

<a id="purpose-resize"></a>
## Размер, масштаб и фильтрация

Масштабирование строит изображение другого размера. Выбор фильтра определяет, как соседние отсчёты участвуют в новом пикселе; формат, число каналов и шаг строк задаются отдельно.

<a id="family-resize-config"></a>
### Фильтры и параметры масштабирования

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `resize` | Контекст масштабирования, который хранит выбранные параметры и рабочие данные. |
| `input_w`, `input_h`, `output_w`, `output_h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `input_pixels`, `output_pixels` | Память изображения или потока. Вход читается, результат записывается в выход; способ хранения пикселей задаёт формат соответствующей операции. |
| `input_stride_in_bytes`, `output_stride_in_bytes` | Шаг от начала одной строки до начала следующей в байтах. Он учитывает как пиксели, так и промежутки между строками. |
| `pixel_layout`, `input_pixel_layout`, `output_pixel_layout`, `data_type`, `input_type`, `output_type` | Представление пикселя: состав и порядок каналов, тип компонента и разрядность. Выбирайте его для фактически передаваемых данных. |
| `horizontal_edge`, `vertical_edge`, `horizontal_filter`, `vertical_filter`, `horizontal_radius`, `vertical_radius`, `horizontal_support`, `vertical_support` | Обработка границ и фильтры по двум осям; радиус и support уточняют область действия пользовательского фильтра. |
| `subx`, `suby`, `subw`, `subh`, `s0`, `t0`, `s1`, `t1` | Исходная подобласть, целевая область или масштаб преобразования. |
| `input_cb`, `output_cb`, `user_data`, `try_splits`, `non_pma_alpha_speed_over_quality` | Обработчики ввода/вывода и их данные, разбиение работы и настройки обработки alpha. Индекс части относится к подготовленному разбиению. |

- [`image\stbir_build_samplers`](../../docs/core_catalog/bindings/image.lm2#L79578)

  ===============================================================

  **Форма вызова [`stbir_build_samplers`](../../docs/core_catalog/bindings/image.lm2#L79578):**

  ```lm2
  image\stb\stbir_build_samplers(input_resize)
  ```

  <a id="worked-capi_3af6b0963c29cc16"></a>
  **Пример на LMX · `stbir_build_samplers`**

  Сверим ответ `stbir_build_samplers` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed image\stb\stbir_build_samplers(resize)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  =========================================================== Вы можете вызвать build_samplers, чтобы предварительно построить все внутренние данные, которые нам нужны для повторной выборки.
  Затем, если вы вызовете resize_extended много раз с одним и тем же размером, вы заплатите стоимость только один раз.
  Если вы позвоните build_samplers, в конечном итоге вам придется позвонить free_samplers.
  --------------------------------

  При этом создаются сэмплеры и выполняется одно распределение.

  </details>

  **Реализация в заголовке:** [stb_image_resize2.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10019)

  Источник: [stb_image_resize2.h:746](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L746) · [stb_image_resize2.h:757](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3af6b0963c29cc16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_build_samplers_with_splits`](../../docs/core_catalog/bindings/image.lm2#L78037)

  =========================================================== Используйте эти function для многопоточности. 1) Сначала вы вызываете stbir_build_samplers_with_splits в main thread 2) Затем stbir_resize_extended_split в каждом thread 3) stbir_free_samplers , когда это делается в main thread --------------------------------

  **Форма вызова [`stbir_build_samplers_with_splits`](../../docs/core_catalog/bindings/image.lm2#L78037):**

  ```lm2
  image\stb\stbir_build_samplers_with_splits(input_resize input_try_splits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это создаст сэмплеры для потоковой обработки.
  Вы можете указать количество thread, которые хотите использовать (try_splits).
  Он возвращает количество разбиений (thread), с помощью которых вы можете его вызвать.
  Это может быть меньше: когда изображение не может быть разделено таким количеством способов или когда оценка сборки говорит, что большее количество thread не поможет.

  </details>

  **Реализация в заголовке:** [stb_image_resize2.h:10003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10003)

  Источник: [stb_image_resize2.h:768](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L768) · [stb_image_resize2.h:781](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L781)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0153428a8ff2c4e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_free_samplers`](../../docs/core_catalog/bindings/image.lm2#L79592)

  Вы должны позвонить сюда, если вы звоните stbir_build_samplers или stbir_build_samplers_with_splits.

  **Форма вызова [`stbir_free_samplers`](../../docs/core_catalog/bindings/image.lm2#L79592):**

  ```lm2
  image\stb\stbir_free_samplers(input_resize)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9993)

  Источник: [stb_image_resize2.h:759](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L759) · [stb_image_resize2.h:760](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L760)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4aef9a118ed58a70).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_init`](../../docs/core_catalog/bindings/image.lm2#L77994)

  API расширенной сложности

  **Форма вызова [`stbir_resize_init`](../../docs/core_catalog/bindings/image.lm2#L77994):**

  ```lm2
  image\stb\stbir_resize_init(input_resize input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Во-первых, вы всегда должны вызывать stbir_resize_init в structure изменения размера перед любыми другими вызовами!

  </details>

  **Реализация в заголовке:** [stb_image_resize2.h:9731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9731)

  Источник: [stb_image_resize2.h:684](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L684) · [stb_image_resize2.h:688](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1fe61da615a9aed5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_buffer_ptrs`](../../docs/core_catalog/bindings/image.lm2#L78011)

  **Форма вызова [`stbir_set_buffer_ptrs`](../../docs/core_catalog/bindings/image.lm2#L78011):**

  ```lm2
  image\stb\stbir_set_buffer_ptrs(input_resize input_input_pixels input_input_stride_in_bytes input_output_pixels input_output_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9777)

  Источник: [stb_image_resize2.h:700](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_08200c0bdf2b84ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_datatypes`](../../docs/core_catalog/bindings/image.lm2#L78159)

  **Форма вызова [`stbir_set_datatypes`](../../docs/core_catalog/bindings/image.lm2#L78159):**

  ```lm2
  image\stb\stbir_set_datatypes(input_resize input_input_type input_output_type)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9750)

  Источник: [stb_image_resize2.h:697](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L697) · [stb_image_resize2.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L697)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a51dff097f65b289).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_edgemodes`](../../docs/core_catalog/bindings/image.lm2#L78173)

  **Форма вызова [`stbir_set_edgemodes`](../../docs/core_catalog/bindings/image.lm2#L78173):**

  ```lm2
  image\stb\stbir_set_edgemodes(input_resize input_horizontal_edge input_vertical_edge)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9788)

  Источник: [stb_image_resize2.h:710](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L710) · [stb_image_resize2.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a507970306830b55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_filter_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78133)

  Старая версия callback фильтра (для обратной совместимости) — для нового кода используйте stbir_set_filter_callbacks_new.

  **Форма вызова [`stbir_set_filter_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78133):**

  ```lm2
  image\stb\stbir_set_filter_callbacks(input_resize input_horizontal_filter input_horizontal_support input_vertical_filter input_vertical_support)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9824)

  Источник: [stb_image_resize2.h:734](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L734) · [stb_image_resize2.h:735](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_807d4f994d675e39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_filter_callbacks_new`](../../docs/core_catalog/bindings/image.lm2#L78113)

  **Форма вызова [`stbir_set_filter_callbacks_new`](../../docs/core_catalog/bindings/image.lm2#L78113):**

  ```lm2
  image\stb\stbir_set_filter_callbacks_new(input_resize input_horizontal_filter input_horizontal_support input_horizontal_radius input_vertical_filter input_vertical_support input_vertical_radius)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9804)

  Источник: [stb_image_resize2.h:732](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L732) · [stb_image_resize2.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L732)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_dcf819341bbba78a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_filters`](../../docs/core_catalog/bindings/image.lm2#L78187)

  **Форма вызова [`stbir_set_filters`](../../docs/core_catalog/bindings/image.lm2#L78187):**

  ```lm2
  image\stb\stbir_set_filters(input_resize input_horizontal_filter input_vertical_filter)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9796)

  Источник: [stb_image_resize2.h:712](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L712) · [stb_image_resize2.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_d5f73500c85f6c54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_input_subrect`](../../docs/core_catalog/bindings/image.lm2#L78219)

  **Форма вызова [`stbir_set_input_subrect`](../../docs/core_catalog/bindings/image.lm2#L78219):**

  ```lm2
  image\stb\stbir_set_input_subrect(input_resize input_s0 input_t0 input_s1 input_t1)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9856)

  Источник: [stb_image_resize2.h:738](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L738) · [stb_image_resize2.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a8fd8a9c6520e220).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/bindings/image.lm2#L78023)

  **Форма вызова [`stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/bindings/image.lm2#L78023):**

  ```lm2
  image\stb\stbir_set_non_pm_alpha_speed_over_quality(input_resize input_non_pma_alpha_speed_over_quality)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9849)

  Источник: [stb_image_resize2.h:745](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L745) · [stb_image_resize2.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_763d5770bb2dd361).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_output_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78071)

  **Форма вызова [`stbir_set_output_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78071):**

  ```lm2
  image\stb\stbir_set_output_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9876)

  Источник: [stb_image_resize2.h:739](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L739) · [stb_image_resize2.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4aeb4be2ab780d7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_pixel_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78146)

  **Форма вызова [`stbir_set_pixel_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78146):**

  ```lm2
  image\stb\stbir_set_pixel_callbacks(input_resize input_input_cb input_output_cb)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9758)

  Источник: [stb_image_resize2.h:698](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L698) · [stb_image_resize2.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L698)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9be0ea0f30ac903e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_pixel_layouts`](../../docs/core_catalog/bindings/image.lm2#L78201)

  **Форма вызова [`stbir_set_pixel_layouts`](../../docs/core_catalog/bindings/image.lm2#L78201):**

  ```lm2
  image\stb\stbir_set_pixel_layouts(input_resize input_input_pixel_layout input_output_pixel_layout)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9840)

  Источник: [stb_image_resize2.h:709](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L709) · [stb_image_resize2.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f73351b628826de0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78080)

  **Форма вызова [`stbir_set_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L78080):**

  ```lm2
  image\stb\stbir_set_pixel_subrect(input_resize input_subx input_suby input_subw input_subh)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9891)

  Источник: [stb_image_resize2.h:737](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L737) · [stb_image_resize2.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_99465efdbabc57e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_set_user_data`](../../docs/core_catalog/bindings/image.lm2#L78091)

  **Форма вызова [`stbir_set_user_data`](../../docs/core_catalog/bindings/image.lm2#L78091):**

  ```lm2
  image\stb\stbir_set_user_data(input_resize input_user_data)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:9770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-9770)

  Источник: [stb_image_resize2.h:699](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cd86b3d562392281).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-resize-resize"></a>
### Выполнение масштабирования

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `resize` | Контекст масштабирования, который хранит выбранные параметры и рабочие данные. |
| `width`, `height`, `input_w`, `input_h`, `output_w`, `output_h` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `input_pixels`, `output_pixels` | Память изображения или потока. Вход читается, результат записывается в выход; способ хранения пикселей задаёт формат соответствующей операции. |
| `input_stride_in_bytes`, `output_stride_in_bytes` | Шаг от начала одной строки до начала следующей в байтах. Он учитывает как пиксели, так и промежутки между строками. |
| `pixel_layout`, `data_type`, `pixel_type` | Представление пикселя: состав и порядок каналов, тип компонента и разрядность. Выбирайте его для фактически передаваемых данных. |
| `edge`, `filter`, `scaleMode` | Обработка границ и фильтры по двум осям; радиус и support уточняют область действия пользовательского фильтра. |
| `src`, `srcrect`, `dst`, `dstrect`, `surface`, `scale` | Исходная подобласть, целевая область или масштаб преобразования. |
| `split_count`, `split_num`, `split_start`, `out_info` | Обработчики ввода/вывода и их данные, разбиение работы и настройки обработки alpha. Индекс части относится к подготовленному разбиению. |

- [`image\BlitSurfaceScaled`](../../docs/core_catalog/bindings/image.lm2#L76057)

  Выполните масштабированное копирование на целевую поверхность, которая может иметь другой format.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BlitSurfaceScaled`](../../docs/core_catalog/bindings/image.lm2#L76057):**

  ```lm2
  image\sdl\BlitSurfaceScaled(input_src input_srcrect input_dst input_dstrect input_scaleMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurface

  </details>

  **Реализация C:** [SDL_surface.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1128)

  Источник: [SDL_surface.h:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1428) · [SDL_surface.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ba7c50ea4da61fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_BlitSurfaceScaled](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceScaled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceTiledWithScale`](../../docs/core_catalog/bindings/image.lm2#L75940)

  Выполните масштабированный и мозаичный блит до целевой поверхности, которая может иметь другой format.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BlitSurfaceTiledWithScale`](../../docs/core_catalog/bindings/image.lm2#L75940):**

  ```lm2
  image\sdl\BlitSurfaceTiledWithScale(input_src input_srcrect input_scale input_scaleMode input_dst input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пиксели в `srcrect` будут масштабироваться и повторяться столько раз, сколько необходимо для полного заполнения `dstrect`.

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurface

  </details>

  **Реализация C:** [SDL_surface.c:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1469)

  Источник: [SDL_surface.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1525) · [SDL_surface.h:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1552)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be0742510a002cdc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_BlitSurfaceTiledWithScale](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceTiledWithScale) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\BlitSurfaceUncheckedScaled`](../../docs/core_catalog/bindings/image.lm2#L76069)

  Выполняйте только масштабированный блиттинг на низком уровне.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_BlitSurfaceUncheckedScaled`](../../docs/core_catalog/bindings/image.lm2#L76069):**

  ```lm2
  image\sdl\BlitSurfaceUncheckedScaled(input_src input_srcrect input_dst input_dstrect input_scaleMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это получастная function, которая выполняет низкоуровневое копирование поверхности, предполагая, что входные прямоугольники уже обрезаны.

  Это получастная function копирования, которая выполняет только низкоуровневое копирование с поверхностным масштабированием.

  Потокобезопасность: только один thread должен использовать поверхности `src` и `dst` в любой момент времени.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BlitSurfaceScaled

  </details>

  **Реализация C:** [SDL_surface.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-1248)

  Источник: [SDL_surface.c:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_surface.c#L1244) · [SDL_surface.h:1452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1452)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56598812b15c060a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_BlitSurfaceUncheckedScaled](https://wiki.libsdl.org/SDL3/SDL_BlitSurfaceUncheckedScaled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ScaleSurface`](../../docs/core_catalog/bindings/image.lm2#L75626)

  Создает новую поверхность, идентичную существующей поверхности, масштабированную до нужного размера.

  **Результат:** копия поверхности или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ScaleSurface`](../../docs/core_catalog/bindings/image.lm2#L75626):**

  ```lm2
  image\sdl\ScaleSurface(input_surface input_width input_height input_scaleMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенную поверхность следует освободить с помощью SDL_DestroySurface().

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroySurface

  </details>

  **Реализация C:** [SDL_surface.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2231)

  Источник: [SDL_surface.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1071) · [SDL_surface.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db260b444aefaaa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ScaleSurface](https://wiki.libsdl.org/SDL3/SDL_ScaleSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\stbi_hdr_to_ldr_scale`](../../docs/core_catalog/bindings/image.lm2#L77229)

  **Форма вызова [`stbi_hdr_to_ldr_scale`](../../docs/core_catalog/bindings/image.lm2#L77229):**

  ```lm2
  image\stb\stbi_hdr_to_ldr_scale(input_scale)
  ```

  **Реализация в заголовке:** [stb_image.h:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1645)

  Источник: [stb_image.h:511](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0017123b4dd58aa7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_hdr_to_ldr_scale](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L511)

- [`image\stbi_ldr_to_hdr_scale`](../../docs/core_catalog/bindings/image.lm2#L77234)

  **Форма вызова [`stbi_ldr_to_hdr_scale`](../../docs/core_catalog/bindings/image.lm2#L77234):**

  ```lm2
  image\stb\stbi_ldr_to_hdr_scale(input_scale)
  ```

  **Реализация в заголовке:** [stb_image.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1639)

  Источник: [stb_image.h:516](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_73d10a9ddf44a605).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_ldr_to_hdr_scale](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L516)

- [`image\stbir_resize`](../../docs/core_catalog/bindings/image.lm2#L77817)

  средний API

  **Форма вызова [`stbir_resize`](../../docs/core_catalog/bindings/image.lm2#L77817):**

  ```lm2
  image\stb\stbir_resize(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_layout input_data_type input_edge input_filter)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:10186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10186)

  Источник: [stb_image_resize2.h:601](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L601) · [stb_image_resize2.h:602](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b014bfb1105a2983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_build_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77941)

  используйте после вызова stbir_resize_extended (или stbir_build_samplers или stbir_build_samplers_with_splits)

  **Форма вызова [`stbir_resize_build_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77941):**

  ```lm2
  image\stb\stbir_resize_build_profile_info(input_out_info input_resize)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:10198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10198)

  Источник: [stb_image_resize2.h:875](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L875) · [stb_image_resize2.h:876](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1188ed2139a37eec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_extended`](../../docs/core_catalog/bindings/image.lm2#L79583)

  **Форма вызова [`stbir_resize_extended`](../../docs/core_catalog/bindings/image.lm2#L79583):**

  ```lm2
  image\stb\stbir_resize_extended(input_resize)
  ```

  <a id="worked-capi_e256e4651278c9a2"></a>
  **Пример на LMX · `stbir_resize_extended`**

  Сверим ответ `stbir_resize_extended` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed image\stb\stbir_resize_extended(resize)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [stb_image_resize2.h:10024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10024)

  Источник: [stb_image_resize2.h:765](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L765)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e256e4651278c9a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_extended_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77948)

  использовать после вызова stbir_resize_extended

  **Форма вызова [`stbir_resize_extended_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77948):**

  ```lm2
  image\stb\stbir_resize_extended_profile_info(input_out_info input_resize)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:10250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10250)

  Источник: [stb_image_resize2.h:878](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L878) · [stb_image_resize2.h:879](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_815bd6999038b718).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_extended_split`](../../docs/core_catalog/bindings/image.lm2#L78053)

  Эта function выполняет разделение изменения размера (вы вызываете эту function для каждого разделения в нескольких thread). Разделение — это часть выходного пиксельного пространства изменения размера.

  **Форма вызова [`stbir_resize_extended_split`](../../docs/core_catalog/bindings/image.lm2#L78053):**

  ```lm2
  image\stb\stbir_resize_extended_split(input_resize input_split_start input_split_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что вы должны вызвать stbir_build_samplers_with_splits перед stbir_resize_extended_split!

  Обычно вы всегда будете называть stbir_resize_extended_split с split_start как thread_index и "1" для split_count.
  Но если у вас возникла странная ситуация, когда вам MIGHT нужны thread 8, а иногда только thread 4, вы можете использовать 0,2,4,6  для split_start и использовать "2" для split_count каждый раз, чтобы превратиться в Изменение размера резьбы 4. (Это необычно).

  </details>

  **Реализация в заголовке:** [stb_image_resize2.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10062)

  Источник: [stb_image_resize2.h:783](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L783) · [stb_image_resize2.h:794](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_03897341e6f0702f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_float_linear`](../../docs/core_catalog/bindings/image.lm2#L77744)

  **Форма вызова [`stbir_resize_float_linear`](../../docs/core_catalog/bindings/image.lm2#L77744):**

  ```lm2
  image\stb\stbir_resize_float_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:10176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10176)

  Источник: [stb_image_resize2.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L549) · [stb_image_resize2.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ff6fed144300de9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_split_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77964)

  использовать после вызова stbir_resize_extended_split

  **Форма вызова [`stbir_resize_split_profile_info`](../../docs/core_catalog/bindings/image.lm2#L77964):**

  ```lm2
  image\stb\stbir_resize_split_profile_info(input_out_info input_resize input_split_start input_split_num)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:10212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10212)

  Источник: [stb_image_resize2.h:881](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L881) · [stb_image_resize2.h:882](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L882)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8fb79974020cb91d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_uint8_linear`](../../docs/core_catalog/bindings/image.lm2#L77770)

  **Форма вызова [`stbir_resize_uint8_linear`](../../docs/core_catalog/bindings/image.lm2#L77770):**

  ```lm2
  image\stb\stbir_resize_uint8_linear(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
  ```

  **Реализация в заголовке:** [stb_image_resize2.h:10157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10157)

  Источник: [stb_image_resize2.h:545](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L545) · [stb_image_resize2.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image_resize2.h#L545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1819c98f201f7a77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbir_resize_uint8_srgb`](../../docs/core_catalog/bindings/image.lm2#L77784)

  =========================================================== Простое-сложное API

  **Форма вызова [`stbir_resize_uint8_srgb`](../../docs/core_catalog/bindings/image.lm2#L77784):**

  ```lm2
  image\stb\stbir_resize_uint8_srgb(input_input_pixels input_input_w input_input_h input_input_stride_in_bytes input_output_pixels input_output_w input_output_h input_output_stride_in_bytes input_pixel_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если output_pixels равен NULL (0), , то мы выделим buffer и вернем его вам.
  --------------------------------

  </details>

  **Реализация в заголовке:** [stb_image_resize2.h:10166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_resize2.h&lang=ru#line-10166)

  Источник: [stb_image_resize2.h:535](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L535) · [stb_image_resize2.h:541](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image_resize2.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3d54da49d518a8c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

[Все группы операторов](../operators.ru.md)
