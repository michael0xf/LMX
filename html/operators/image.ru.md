# Изображения

Изображения — библиотеки cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec и tPNG.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stb.lm3) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | Работа с PNG и распаковка DEFLATE. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Декодирование baseline JPEG в буферы библиотеки. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_olive.lm3) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\SDL_CreateSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44929) — Создать поверхность с указанным форматом пикселей.
- [`image\SDL_CreateSurfaceFrom`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44943) — Создать поверхность с указанным форматом пикселей на основе существующих данных.
- [`image\SDL_DestroySurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45403)
- [`image\SDL_DuplicateSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45618) — Создать копию поверхности.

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

- [`image\SDL_BlitSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43908) — Быстро скопировать исходную поверхность в целевую с отсечением.
- [`image\SDL_BlitSurface9Grid`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43923) — Скопировать поверхность с масштабированием по сетке 3×3; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceTiled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43960) — Скопировать поверхность с повторением плиткой; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceUnchecked`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43992)
- [`image\SDL_ClearSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44146) — Очистить поверхность указанным цветом с компонентами с плавающей точкой.
- [`image\SDL_FlipSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45865) — Отразить поверхность по вертикали или горизонтали.
- [`image\SDL_RotateSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53661)
- [`image\cp_flip_image_horizontal`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L182)
- [`image\lodepng_info_copy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1494)
- [`image\lodepng_state_copy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1683)
- [`image\olivec_fill`](../../docs/core_catalog/bindings/graphics_olive.lm3#L299)
- [`image\olivec_sprite_copy`](../../docs/core_catalog/bindings/graphics_olive.lm3#L452)

<a id="family-surfaces-access"></a>
### Доступ к памяти поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface` | Поверхность, память которой блокируется для прямого доступа к пикселям. После работы с пикселями передайте ту же поверхность в UnlockSurface. |

- [`image\SDL_LockSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51703) — Подготовить поверхность к прямому доступу к пикселям.
- [`image\SDL_UnlockSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56480) — Освободить поверхность после прямого доступа к пикселям.

<a id="family-surfaces-settings"></a>
### Параметры поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `surface`, `image` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `blendMode`, `enabled` | Режим смешивания и включение выбранного свойства поверхности. |
| `count` | Место для количества возвращённых альтернативных изображений. |

- [`image\SDL_AddSurfaceAlternateImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43478) — Добавить альтернативную версию поверхности.
- [`image\SDL_GetSurfaceBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49878) — Получить режим смешивания при переносе пикселей.
- [`image\SDL_GetSurfaceImages`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49944) — Получить массив всех версий поверхности.
- [`image\SDL_GetSurfaceProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49969) — Получить свойства поверхности.
- [`image\SDL_RemoveSurfaceAlternateImages`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53126) — Удалить все альтернативные версии поверхности.
- [`image\SDL_SetSurfaceBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55097) — Задать режим смешивания при копировании поверхностей.
- [`image\SDL_SetSurfaceRLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55178) — Задать использование ускорения RLE для поверхности.
- [`image\SDL_SurfaceHasAlternateImages`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56161)
- [`image\SDL_SurfaceHasRLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56185)
- [`image\njGetImageSize`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L127)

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

- [`image\olivec_canvas`](../../docs/core_catalog/bindings/graphics_olive.lm3#L251)
- [`image\olivec_sprite_blend`](../../docs/core_catalog/bindings/graphics_olive.lm3#L435)
- [`image\olivec_subcanvas`](../../docs/core_catalog/bindings/graphics_olive.lm3#L486)

<a id="family-surfaces-stretch"></a>
### Растяжение поверхности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src`, `dst` | Поверхность или холст. В операциях копирования `src`/`source` задаёт источник, `dst`/`dest` — изменяемое назначение. |
| `srcrect`, `dstrect` | Координаты и прямоугольники обрабатываемой области. Исходная и целевая области задаются в координатах своих изображений. |
| `scaleMode` | Фильтр изменения размера: метод применяет его при переносе исходного прямоугольника в целевой. |

- [`image\SDL_StretchSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56109) — Скопировать пиксели между поверхностями с растяжением.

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

- [`image\SDL_FillSurfaceRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45810) — Быстро залить прямоугольник заданным цветом.
- [`image\SDL_FillSurfaceRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45824) — Быстро залить набор прямоугольников заданным цветом.
- [`image\SDL_GetRectAndLineIntersection`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49175) — Вычислить пересечение прямоугольника и отрезка.
- [`image\SDL_GetRectAndLineIntersectionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49191) — Вычислить пересечение прямоугольника и отрезка с координатами float.
- [`image\SDL_GetRectEnclosingPoints`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49207) — Вычислить минимальный прямоугольник, охватывающий набор точек.
- [`image\SDL_GetRectEnclosingPointsFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49222) — Вычислить минимальный прямоугольник, охватывающий набор точек с координатами float.
- [`image\SDL_GetRectIntersection`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49237) — Вычислить пересечение двух прямоугольников.
- [`image\SDL_GetRectIntersectionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49251) — Вычислить пересечение двух прямоугольников с координатами float.
- [`image\SDL_GetRectUnion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49265) — Вычислить объединение двух прямоугольников.
- [`image\SDL_GetRectUnionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49279) — Вычислить объединение двух прямоугольников с координатами float.
- [`image\SDL_GetSurfaceClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49891) — Получить прямоугольник отсечения поверхности.
- [`image\SDL_HasRectIntersection`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51040) — Проверить пересечение двух прямоугольников.
- [`image\SDL_HasRectIntersectionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51053) — Проверить пересечение двух прямоугольников с координатами float.
- [`image\SDL_PointInRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52317) — Проверить принадлежность точки прямоугольнику.
- [`image\SDL_PointInRectFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52330) — Проверить принадлежность точки прямоугольнику с координатами float.
- [`image\SDL_RectEmpty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52830) — Проверить, пуст ли прямоугольник.
- [`image\SDL_RectEmptyFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52842) — Проверить, пуст ли прямоугольник с координатами float.
- [`image\SDL_RectToFRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52854) — Преобразовать SDL_Rect в SDL_FRect.
- [`image\SDL_RectsEqual`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52867) — Проверить равенство двух прямоугольников.
- [`image\SDL_RectsEqualEpsilon`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52880) — Проверить равенство прямоугольников с координатами float с указанным допуском.
- [`image\SDL_RectsEqualFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52894) — Проверить равенство прямоугольников с координатами float с допуском по умолчанию.
- [`image\SDL_SetSurfaceClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55110) — Задать прямоугольник отсечения поверхности.
- [`image\olivec_normalize_rect`](../../docs/core_catalog/bindings/graphics_olive.lm3#L361)
- [`image\olivec_rect`](../../docs/core_catalog/bindings/graphics_olive.lm3#L418)
- [`image\stbrp_pack_rects`](../../docs/core_catalog/bindings/base_stb.lm3#L4801)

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

- [`image\olivec_circle`](../../docs/core_catalog/bindings/graphics_olive.lm3#L266)
- [`image\olivec_ellipse`](../../docs/core_catalog/bindings/graphics_olive.lm3#L282)
- [`image\olivec_line`](../../docs/core_catalog/bindings/graphics_olive.lm3#L344)
- [`image\olivec_normalize_triangle`](../../docs/core_catalog/bindings/graphics_olive.lm3#L379)
- [`image\olivec_pixel_bilinear`](../../docs/core_catalog/bindings/graphics_olive.lm3#L402)
- [`image\olivec_sprite_copy_bilinear`](../../docs/core_catalog/bindings/graphics_olive.lm3#L469)
- [`image\olivec_triangle`](../../docs/core_catalog/bindings/graphics_olive.lm3#L520)
- [`image\olivec_triangle3c`](../../docs/core_catalog/bindings/graphics_olive.lm3#L539)
- [`image\olivec_triangle3uv`](../../docs/core_catalog/bindings/graphics_olive.lm3#L560)
- [`image\olivec_triangle3uv_bilinear`](../../docs/core_catalog/bindings/graphics_olive.lm3#L588)
- [`image\olivec_triangle3z`](../../docs/core_catalog/bindings/graphics_olive.lm3#L616)

<a id="family-geometry-points"></a>
### Проверка координат

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `oc`, `x`, `y` | Холст и проверяемая точка для olivec_in_bounds. |
| `mm`, `bounds` | Построитель воксельного mesh и выходной массив границ `bounds[2][3]`. |

- [`image\olivec_in_bounds`](../../docs/core_catalog/bindings/graphics_olive.lm3#L330)
- [`image\stbvox_get_bounds`](../../docs/core_catalog/bindings/base_stb.lm3#L6301)

<a id="example-capi_72a92ba9e6bc5650"></a>
#### Пример: `image\olivec_in_bounds`

Проверка, что последняя допустимая координата (1,2) находится внутри холста 2 × 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_olive\capi_72a92ba9e6bc5650(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `oc` | Передаваемый по значению `Olivec_Canvas` для живого буфера пикселей 2×3 с корректным шагом строки; требуется нативное размещение полей структуры. |
| `x` | `1` — Горизонтальная координата пикселя. |
| `y` | `2` — Вертикальная координата пикселя. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L51) · [Тест на LMX](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L68)

<a id="family-geometry-packing"></a>
### Настройка упаковки прямоугольников

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `context`, `nodes`, `num_nodes` | Контекст упаковки, рабочий массив узлов и число доступных узлов. Массив остаётся доступным во время упаковки. |
| `width`, `height` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `allow_out_of_mem`, `heuristic` | Разрешение нехватки рабочих узлов и выбранная эвристика размещения. |

- [`image\stbrp_init_target`](../../docs/core_catalog/bindings/base_stb.lm3#L4785)
- [`image\stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/bindings/base_stb.lm3#L4815)
- [`image\stbrp_setup_heuristic`](../../docs/core_catalog/bindings/base_stb.lm3#L4828)

<a id="family-geometry-barycentric"></a>
### Барицентрические координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `x1`, `y1`, `x2`, `y2`, `x3`, `y3`, `xp`, `yp` | Три вершины треугольника и проверяемая точка. |
| `u1`, `u2`, `det` | Выходные числители барицентрических координат и определитель. Нормированные координаты получаются делением на det. |

- [`image\olivec_barycentric`](../../docs/core_catalog/bindings/graphics_olive.lm3#L216)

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

- [`image\stbir_build_samplers`](../../docs/core_catalog/bindings/base_stb.lm3#L4368)
- [`image\stbir_build_samplers_with_splits`](../../docs/core_catalog/bindings/base_stb.lm3#L4380)
- [`image\stbir_free_samplers`](../../docs/core_catalog/bindings/base_stb.lm3#L4393)
- [`image\stbir_resize_init`](../../docs/core_catalog/bindings/base_stb.lm3#L4500)
- [`image\stbir_set_buffer_ptrs`](../../docs/core_catalog/bindings/base_stb.lm3#L4577)
- [`image\stbir_set_datatypes`](../../docs/core_catalog/bindings/base_stb.lm3#L4593)
- [`image\stbir_set_edgemodes`](../../docs/core_catalog/bindings/base_stb.lm3#L4607)
- [`image\stbir_set_filter_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L4621)
- [`image\stbir_set_filter_callbacks_new`](../../docs/core_catalog/bindings/base_stb.lm3#L4637)
- [`image\stbir_set_filters`](../../docs/core_catalog/bindings/base_stb.lm3#L4655)
- [`image\stbir_set_input_subrect`](../../docs/core_catalog/bindings/base_stb.lm3#L4669)
- [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/bindings/base_stb.lm3#L4685)
- [`image\stbir_set_output_pixel_subrect`](../../docs/core_catalog/bindings/base_stb.lm3#L4698)
- [`image\stbir_set_pixel_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L4714)
- [`image\stbir_set_pixel_layouts`](../../docs/core_catalog/bindings/base_stb.lm3#L4728)
- [`image\stbir_set_pixel_subrect`](../../docs/core_catalog/bindings/base_stb.lm3#L4742)
- [`image\stbir_set_user_data`](../../docs/core_catalog/bindings/base_stb.lm3#L4758)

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

- [`image\SDL_BlitSurfaceScaled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43944) — Скопировать поверхность с масштабированием; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceTiledWithScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43975) — Скопировать поверхность с масштабированием и повторением плиткой; формат назначения может отличаться.
- [`image\SDL_BlitSurfaceUncheckedScaled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44007)
- [`image\SDL_ScaleSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53860) — Создать копию поверхности с масштабированием до указанного размера.
- [`image\stbi_hdr_to_ldr_scale`](../../docs/core_catalog/bindings/base_stb.lm3#L3443)
- [`image\stbi_ldr_to_hdr_scale`](../../docs/core_catalog/bindings/base_stb.lm3#L3691)
- [`image\stbir_resize`](../../docs/core_catalog/bindings/base_stb.lm3#L4405)
- [`image\stbir_resize_build_profile_info`](../../docs/core_catalog/bindings/base_stb.lm3#L4428)
- [`image\stbir_resize_extended`](../../docs/core_catalog/bindings/base_stb.lm3#L4441)
- [`image\stbir_resize_extended_profile_info`](../../docs/core_catalog/bindings/base_stb.lm3#L4453)
- [`image\stbir_resize_extended_split`](../../docs/core_catalog/bindings/base_stb.lm3#L4466)
- [`image\stbir_resize_float_linear`](../../docs/core_catalog/bindings/base_stb.lm3#L4480)
- [`image\stbir_resize_split_profile_info`](../../docs/core_catalog/bindings/base_stb.lm3#L4522)
- [`image\stbir_resize_uint8_linear`](../../docs/core_catalog/bindings/base_stb.lm3#L4537)
- [`image\stbir_resize_uint8_srgb`](../../docs/core_catalog/bindings/base_stb.lm3#L4557)

[Все группы операторов](../operators.ru.md)
