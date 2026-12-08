# graphics:olive — справка по методам

Закреплённая версия исходников: `e2a3edb585ea`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_c8ba4b084c05d9cb"></a>
## `olivec_barycentric`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `x3` | `int` | Горизонтальная координата вершины 3. † |
| `y3` | `int` | Вертикальная координата вершины 3. † |
| `xp` | `int` | Горизонтальная координата точки, проверяемой относительно треугольника. † |
| `yp` | `int` | Вертикальная координата точки, проверяемой относительно треугольника. † |
| `u1` | `@int` | Место возврата первого ненормализованного барицентрического числителя. † |
| `u2` | `@int` | Место возврата второго ненормализованного барицентрического числителя. † |
| `det` | `@int` | Место возврата определителя треугольника, нормирующего барицентрические координаты. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool olivec_barycentric ( int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int xp , int yp , int * u1 , int * u2 , int * det )
```

примечание: мы подразумеваем u3 = det - u1 - u2

**Нативный результат:** `bool`.

**Форма вызова [`olivec_barycentric`](../image.lm2#L73696):**

```lm2
image\olive\olivec_barycentric(input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_xp input_yp input_u1 input_u2 input_det)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-744)

Источник: [olive.c:743](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L743) · [olive.c:427](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427) · [olive.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L427)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_barycentric](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)


<a id="method-capi_b8fc14b5872f4673"></a>
## `olivec_blend_color`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c1` | `@uint32_t` | Целевой упакованный цвет, обновляемый альфа-смешиванием. † |
| `c2` | `uint32_t` | Исходный упакованный цвет, накладываемый на целевой. † |

```c
static inline void olivec_blend_color ( uint32_t * c1 , uint32_t c2 )
```

TODO: пользовательские format пикселей. Возможно, мы сможем хранить информацию о format пикселей в Olivec_Canvas.

**Нативный результат:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

**Форма вызова [`olivec_blend_color`](../image.lm2#L73748):**

```lm2
image\olive\olivec_blend_color(input_c1 input_c2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-535)

Источник: [olive.c:527](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L527) · [olive.c:418](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418) · [triangle3d.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L108) · [olive.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L418)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_blend_color](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418)


<a id="method-capi_4d08bfbc3e4edc02"></a>
## `olivec_canvas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pixels` | `@uint32_t` | Память пикселей, предоставляемая новым представлением холста. † |
| `width` | `size_t` | Ширина холста в пикселях. † |
| `height` | `size_t` | Высота холста в пикселях. † |
| `stride` | `size_t` | Расстояние между началами строк, измеренное в элементах-пикселях uint32_t. † |

**Тип результата LMX:** `Olivec_Canvas`.

```c
static inline Olivec_Canvas olivec_canvas ( uint32_t * pixels , size_t width , size_t height , size_t stride )
```

**Нативный результат:** `Olivec_Canvas`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

**Форма вызова [`olivec_canvas`](../image.lm2#L73736):**

```lm2
image\olive\olivec_canvas(input_pixels input_width input_height input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-469)

Источник: [olive.c:415](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415) · [dots3d.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L27) · [olive.c:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L415)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_canvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415)


<a id="method-capi_34da2eadac15f32b"></a>
## `olivec_circle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `cx` | `int` | Горизонтальная координата центра фигуры. † |
| `cy` | `int` | Вертикальная координата центра фигуры. † |
| `r` | `int` | Радиус окружности. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_circle ( Olivec_Canvas oc , int cx , int cy , int r , uint32_t color )
```

**Нативный результат:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

**Форма вызова [`olivec_circle`](../image.lm2#L73654):**

```lm2
image\olive\olivec_circle(input_oc input_cx input_cy input_r input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-612)

Источник: [olive.c:422](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422) · [dots3d.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L59) · [olive.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L422)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_circle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422)


<a id="method-capi_5066820c9d23df8b"></a>
## `olivec_ellipse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `cx` | `int` | Горизонтальная координата центра фигуры. † |
| `cy` | `int` | Вертикальная координата центра фигуры. † |
| `rx` | `int` | Горизонтальный радиус эллипса. † |
| `ry` | `int` | Вертикальный радиус эллипса. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_ellipse ( Olivec_Canvas oc , int cx , int cy , int rx , int ry , uint32_t color )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_ellipse`](../image.lm2#L73600):**

```lm2
image\olive\olivec_ellipse(input_oc input_cx input_cy input_rx input_ry input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-592)

Источник: [olive.c:423](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423) · [olive.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L423)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_ellipse](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423)


<a id="method-capi_df883c9ef71b0a37"></a>
## `olivec_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_fill ( Olivec_Canvas oc , uint32_t color )
```

**Нативный результат:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

**Форма вызова [`olivec_fill`](../image.lm2#L73665):**

```lm2
image\olive\olivec_fill(input_oc input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-554)

Источник: [olive.c:419](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419) · [dots3d.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L29) · [olive.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L419)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_fill](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419)


<a id="method-capi_e48062f17698344a"></a>
## `olivec_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |
| `thiccness` | `size_t` | Толщина прямоугольной рамки. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_frame ( Olivec_Canvas oc , int x , int y , int w , int h , size_t thiccness , uint32_t color )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_frame`](../image.lm2#L73581):**

```lm2
image\olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-574)

Источник: [olive.c:421](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421) · [olive.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L421)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_frame](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421)


<a id="method-capi_72a92ba9e6bc5650"></a>
## `olivec_in_bounds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool olivec_in_bounds ( Olivec_Canvas oc , int x , int y )
```

**Нативный результат:** `bool`.

**Форма вызова [`olivec_in_bounds`](../image.lm2#L73344):**

```lm2
image\olive\olivec_in_bounds(input_oc input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-638)

Источник: [olive.c:417](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417) · [olive.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L417)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_in_bounds](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417)


<a id="method-capi_f122704adca9e1c9"></a>
## `olivec_line`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_line ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , uint32_t color )
```

TODO: линии разной толщины.

TODO: AA для линии

**Нативный результат:** `void`.

**Форма вызова [`olivec_line`](../image.lm2#L73619):**

```lm2
image\olive\olivec_line(input_oc input_x1 input_y1 input_x2 input_y2 input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-644)

Источник: [olive.c:643](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L643) · [olive.c:424](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L424) · [olive.c:425](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425) · [olive.c:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L425)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_line](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425)


<a id="method-capi_40b10d4f82dc2b17"></a>
## `olivec_normalize_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |
| `canvas_width` | `size_t` | Ширина холста, используемая при отсечении. † |
| `canvas_height` | `size_t` | Высота холста, используемая при отсечении. † |
| `nr` | `@Olivec_Normalized_Rect` | Структура результата для нормализованного и отсечённого прямоугольника. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool olivec_normalize_rect ( int x , int y , int w , int h , size_t canvas_width , size_t canvas_height , Olivec_Normalized_Rect * nr )
```

Целью этой function является создание двух диапазонов x1..x2 и y1..y2, которые гарантированно можно будет безопасно перебирать по холсту размером pixels_width по pixels_height без каких-либо проверок границ.

Olivec_Normalized_Rect номер = {0}; if (olivec_normalize_rect(x, y, w, h, WIDTH, HEIGHT, &nr)) { for (int x = nr.x1; x <= nr.x2; ++x) { for (int y = nr.y1; y <= nr.y2; ++y) { OLIVEC_PIXEL(oc, x, y) = 0x69696969; } } } else { // Прямоугольник невидим, потому что он полностью находится за пределами границ }

**Нативный результат:** `bool`.

**Форма вызова [`olivec_normalize_rect`](../image.lm2#L73720):**

```lm2
image\olive\olivec_normalize_rect(input_x input_y input_w input_h input_canvas_width input_canvas_height input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-480)

Источник: [olive.c:449](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L449) · [olive.c:461](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461) · [olive.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L461)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_normalize_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)


<a id="method-capi_c48b262c45308fc4"></a>
## `olivec_normalize_triangle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `width` | `size_t` | Ширина холста отсечения. † |
| `height` | `size_t` | Высота холста отсечения. † |
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `x3` | `int` | Горизонтальная координата вершины 3. † |
| `y3` | `int` | Вертикальная координата вершины 3. † |
| `lx` | `@int` | Место возврата отсечённой минимальной координаты x. † |
| `hx` | `@int` | Место возврата отсечённой максимальной координаты x. † |
| `ly` | `@int` | Место возврата отсечённой минимальной координаты y. † |
| `hy` | `@int` | Место возврата отсечённой максимальной координаты y. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool olivec_normalize_triangle ( size_t width , size_t height , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int * lx , int * hx , int * ly , int * hy )
```

**Нативный результат:** `bool`.

**Форма вызова [`olivec_normalize_triangle`](../image.lm2#L73780):**

```lm2
image\olive\olivec_normalize_triangle(input_width input_height input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_lx input_hx input_ly input_hy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-757)

Источник: [olive.c:426](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426) · [olive.c:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L426)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_normalize_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426)


<a id="method-capi_4722bec7f1f36495"></a>
## `olivec_pixel_bilinear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sprite` | `Olivec_Canvas` | Исходный холст с пикселями спрайта. † |
| `nx` | `int` | Горизонтальное положение в сетке масштабируемого спрайта. † |
| `ny` | `int` | Вертикальное положение в сетке масштабируемого спрайта. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t olivec_pixel_bilinear ( Olivec_Canvas sprite , int nx , int ny , int w , int h )
```

TODO: olivec_pixel_bilinear  не проверяет выход за пределы поля. Но, возможно, этого и не должно быть. Возможно, это ответственность вызывающего function.

**Нативный результат:** `uint32_t`.

**Форма вызова [`olivec_pixel_bilinear`](../image.lm2#L73381):**

```lm2
image\olive\olivec_pixel_bilinear(input_sprite input_nx input_ny input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-957)

Источник: [olive.c:955](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L955) · [olive.c:437](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437) · [olive.c:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L437)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_pixel_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)


<a id="method-capi_259a65bacebe7e97"></a>
## `olivec_rect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_rect ( Olivec_Canvas oc , int x , int y , int w , int h , uint32_t color )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_rect`](../image.lm2#L73637):**

```lm2
image\olive\olivec_rect(input_oc input_x input_y input_w input_h input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-563)

Источник: [olive.c:420](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420) · [olive.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L420)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420)


<a id="method-capi_53acd31effbfe88a"></a>
## `olivec_sprite_blend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |
| `sprite` | `Olivec_Canvas` | Исходный холст с пикселями спрайта. † |

```c
static inline void olivec_sprite_blend ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_sprite_blend`](../image.lm2#L73400):**

```lm2
image\olive\olivec_sprite_blend(input_oc input_x input_y input_w input_h input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-911)

Источник: [olive.c:434](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434) · [olive.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L434)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_sprite_blend](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434)


<a id="method-capi_1a8016188a31f69b"></a>
## `olivec_sprite_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |
| `sprite` | `Olivec_Canvas` | Исходный холст с пикселями спрайта. † |

```c
static inline void olivec_sprite_copy ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_sprite_copy`](../image.lm2#L73410):**

```lm2
image\olive\olivec_sprite_copy(input_oc input_x input_y input_w input_h input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-932)

Источник: [olive.c:435](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435) · [olive.c:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L435)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_sprite_copy](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435)


<a id="method-capi_d78e2fb7afe62b67"></a>
## `olivec_sprite_copy_bilinear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |
| `sprite` | `Olivec_Canvas` | Исходный холст с пикселями спрайта. † |

```c
static inline void olivec_sprite_copy_bilinear ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_sprite_copy_bilinear`](../image.lm2#L73420):**

```lm2
image\olive\olivec_sprite_copy_bilinear(input_oc input_x input_y input_w input_h input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-997)

Источник: [olive.c:436](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436) · [olive.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L436)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_sprite_copy_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436)


<a id="method-capi_7b79d42358deb4c8"></a>
## `olivec_subcanvas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `w` | `int` | Запрошенная ширина прямоугольника или масштабируемого спрайта. † |
| `h` | `int` | Запрошенная высота прямоугольника или масштабируемого спрайта. † |

**Тип результата LMX:** `Olivec_Canvas`.

```c
static inline Olivec_Canvas olivec_subcanvas ( Olivec_Canvas oc , int x , int y , int w , int h )
```

**Нативный результат:** `Olivec_Canvas`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN).

**Форма вызова [`olivec_subcanvas`](../image.lm2#L73362):**

```lm2
image\olive\olivec_subcanvas(input_oc input_x input_y input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-517)

Источник: [olive.c:416](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416) · [vc.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/vc.c#L528) · [olive.c:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L416)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_subcanvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416)


<a id="method-capi_91dd8ebf683f2dd3"></a>
## `olivec_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `text` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `x` | `int` | Горизонтальная координата положения или начала прямоугольника. † |
| `y` | `int` | Вертикальная координата положения или начала прямоугольника. † |
| `font` | `Olivec_Font` | Растровый шрифт и размеры его глифов. † |
| `size` | `size_t` | Масштаб, применяемый к пикселям глифов растрового шрифта. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_text ( Olivec_Canvas oc , const char * text , int x , int y , Olivec_Font font , size_t size , uint32_t color )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
            }
        }
    }

    size_t size = 8;
    olivec_text(oc, "aboba", ABOBA_PADDING, HEIGHT - ABOBA_PADDING - olivec_default_font.height*size, olivec_default_font, size, 0xFFFFFFFF);

    return oc;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

**Форма вызова [`olivec_text`](../image.lm2#L73330):**

```lm2
image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-891)

Источник: [olive.c:433](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433) · [dots3d.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L65) · [olive.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L433)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_text](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433)


<a id="method-capi_ef98a55772782ac9"></a>
## `olivec_triangle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `x3` | `int` | Горизонтальная координата вершины 3. † |
| `y3` | `int` | Вертикальная координата вершины 3. † |
| `color` | `uint32_t` | Упакованное значение цвета рисования. † |

```c
static inline void olivec_triangle ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t color )
```

TODO: AA для треугольника

**Нативный результат:** `void`.

**Форма вызова [`olivec_triangle`](../image.lm2#L73533):**

```lm2
image\olive\olivec_triangle(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-876)

Источник: [olive.c:875](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L875) · [olive.c:428](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428) · [olive.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L428)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)


<a id="method-capi_67b1a70f34528390"></a>
## `olivec_triangle3c`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `x3` | `int` | Горизонтальная координата вершины 3. † |
| `y3` | `int` | Вертикальная координата вершины 3. † |
| `c1` | `uint32_t` | Упакованное значение цвета вершины 1. † |
| `c2` | `uint32_t` | Упакованное значение цвета вершины 2. † |
| `c3` | `uint32_t` | Упакованное значение цвета вершины 3. † |

```c
static inline void olivec_triangle3c ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t c1 , uint32_t c2 , uint32_t c3 )
```

**Нативный результат:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

**Форма вызова [`olivec_triangle3c`](../image.lm2#L73560):**

```lm2
image\olive\olivec_triangle3c(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_c1 input_c2 input_c3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-784)

Источник: [olive.c:429](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429) · [triangle.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle.c#L49) · [olive.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L429)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3c](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429)


<a id="method-capi_a3daab9f275e26b5"></a>
## `olivec_triangle3uv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `x3` | `int` | Горизонтальная координата вершины 3. † |
| `y3` | `int` | Вертикальная координата вершины 3. † |
| `tx1` | `float` | Горизонтальная текстурная координата вершины 1. † |
| `ty1` | `float` | Вертикальная текстурная координата вершины 1. † |
| `tx2` | `float` | Горизонтальная текстурная координата вершины 2. † |
| `ty2` | `float` | Вертикальная текстурная координата вершины 2. † |
| `tx3` | `float` | Горизонтальная текстурная координата вершины 3. † |
| `ty3` | `float` | Вертикальная текстурная координата вершины 3. † |
| `z1` | `float` | Значение глубины вершины 1, используемое при интерполяции. † |
| `z2` | `float` | Значение глубины вершины 2, используемое при интерполяции. † |
| `z3` | `float` | Значение глубины вершины 3, используемое при интерполяции. † |
| `texture` | `Olivec_Canvas` | Исходный холст, используемый как текстура треугольника. † |

```c
static inline void olivec_triangle3uv ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_triangle3uv`](../image.lm2#L73488):**

```lm2
image\olive\olivec_triangle3uv(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-816)

Источник: [olive.c:431](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431) · [olive.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L431)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3uv](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431)


<a id="method-capi_1cf1fd9093b0bd61"></a>
## `olivec_triangle3uv_bilinear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `x3` | `int` | Горизонтальная координата вершины 3. † |
| `y3` | `int` | Вертикальная координата вершины 3. † |
| `tx1` | `float` | Горизонтальная текстурная координата вершины 1. † |
| `ty1` | `float` | Вертикальная текстурная координата вершины 1. † |
| `tx2` | `float` | Горизонтальная текстурная координата вершины 2. † |
| `ty2` | `float` | Вертикальная текстурная координата вершины 2. † |
| `tx3` | `float` | Горизонтальная текстурная координата вершины 3. † |
| `ty3` | `float` | Вертикальная текстурная координата вершины 3. † |
| `z1` | `float` | Значение глубины вершины 1, используемое при интерполяции. † |
| `z2` | `float` | Значение глубины вершины 2, используемое при интерполяции. † |
| `z3` | `float` | Значение глубины вершины 3, используемое при интерполяции. † |
| `texture` | `Olivec_Canvas` | Исходный холст, используемый как текстура треугольника. † |

```c
static inline void olivec_triangle3uv_bilinear ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Нативный результат:** `void`.

**Форма вызова [`olivec_triangle3uv_bilinear`](../image.lm2#L73509):**

```lm2
image\olive\olivec_triangle3uv_bilinear(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-843)

Источник: [olive.c:432](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432) · [olive.c:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L432)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3uv_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432)


<a id="method-capi_e6b34a0c406fae41"></a>
## `olivec_triangle3z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `x1` | `int` | Горизонтальная координата вершины 1. † |
| `y1` | `int` | Вертикальная координата вершины 1. † |
| `x2` | `int` | Горизонтальная координата вершины 2. † |
| `y2` | `int` | Вертикальная координата вершины 2. † |
| `x3` | `int` | Горизонтальная координата вершины 3. † |
| `y3` | `int` | Вертикальная координата вершины 3. † |
| `z1` | `float` | Значение глубины вершины 1, используемое при интерполяции. † |
| `z2` | `float` | Значение глубины вершины 2, используемое при интерполяции. † |
| `z3` | `float` | Значение глубины вершины 3, используемое при интерполяции. † |

```c
static inline void olivec_triangle3z ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float z1 , float z2 , float z3 )
```

**Нативный результат:** `void`.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Интерактивный терминал с ANSI-последовательностями.

**Форма вызова [`olivec_triangle3z`](../image.lm2#L73447):**

```lm2
image\olive\olivec_triangle3z(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_z1 input_z2 input_z3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [olive.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-800)

Источник: [olive.c:430](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430) · [triangle3d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L73) · [olive.c:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L430)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_triangle3z](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430)
