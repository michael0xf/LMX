# graphics:olive — справка по методам

Закреплённая версия исходников: `e2a3edb585ea`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_c8ba4b084c05d9cb"></a>
## `olivec_barycentric`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `x3` | `int` | Параметр исходного C-объявления. |
| `y3` | `int` | Параметр исходного C-объявления. |
| `xp` | `int` | Параметр исходного C-объявления. |
| `yp` | `int` | Параметр исходного C-объявления. |
| `u1` | `int *` | Параметр исходного C-объявления. |
| `u2` | `int *` | Параметр исходного C-объявления. |
| `det` | `int *` | Параметр исходного C-объявления. |

```c
static inline bool olivec_barycentric ( int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int xp , int yp , int * u1 , int * u2 , int * det )
```

примечание: мы подразумеваем u3 = det - u1 - u2

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\olive\olivec_barycentric(x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; xp := input_xp; yp := input_yp; u1 := input_u1; u2 := input_u2; det := input_det)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:743](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L743) · [olive.c:427](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)


<a id="method-capi_b8fc14b5872f4673"></a>
## `olivec_blend_color`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c1` | `uint32_t *` | Параметр исходного C-объявления. |
| `c2` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_blend_color ( uint32_t * c1 , uint32_t c2 )
```

TODO: пользовательские format пикселей. Возможно, мы сможем хранить информацию о format пикселей в Olivec_Canvas.

**Native result:** `void`.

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

**Форма вызова:**

```lm2
image\olive\olivec_blend_color(c1 := input_c1; c2 := input_c2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:527](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L527) · [olive.c:418](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418) · [triangle3d.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L108)


<a id="method-capi_4d08bfbc3e4edc02"></a>
## `olivec_canvas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pixels` | `uint32_t *` | Параметр исходного C-объявления. |
| `width` | `size_t` | Параметр исходного C-объявления. |
| `height` | `size_t` | Параметр исходного C-объявления. |
| `stride` | `size_t` | Параметр исходного C-объявления. |

```c
static inline Olivec_Canvas olivec_canvas ( uint32_t * pixels , size_t width , size_t height , size_t stride )
```

**Native result:** `Olivec_Canvas`.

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

**Форма вызова:**

```lm2
image\olive\olivec_canvas(pixels := input_pixels; width := input_width; height := input_height; stride := input_stride)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:415](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415) · [dots3d.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34da2eadac15f32b"></a>
## `olivec_circle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `cx` | `int` | Параметр исходного C-объявления. |
| `cy` | `int` | Параметр исходного C-объявления. |
| `r` | `int` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_circle ( Olivec_Canvas oc , int cx , int cy , int r , uint32_t color )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
image\olive\olivec_circle(oc := input_oc; cx := input_cx; cy := input_cy; r := input_r; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:422](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422) · [dots3d.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5066820c9d23df8b"></a>
## `olivec_ellipse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `cx` | `int` | Параметр исходного C-объявления. |
| `cy` | `int` | Параметр исходного C-объявления. |
| `rx` | `int` | Параметр исходного C-объявления. |
| `ry` | `int` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_ellipse ( Olivec_Canvas oc , int cx , int cy , int rx , int ry , uint32_t color )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_ellipse(oc := input_oc; cx := input_cx; cy := input_cy; rx := input_rx; ry := input_ry; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:423](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df883c9ef71b0a37"></a>
## `olivec_fill`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_fill ( Olivec_Canvas oc , uint32_t color )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
image\olive\olivec_fill(oc := input_oc; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:419](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419) · [dots3d.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e48062f17698344a"></a>
## `olivec_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `thiccness` | `size_t` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_frame ( Olivec_Canvas oc , int x , int y , int w , int h , size_t thiccness , uint32_t color )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_frame(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; thiccness := input_thiccness; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:421](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72a92ba9e6bc5650"></a>
## `olivec_in_bounds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |

```c
static inline bool olivec_in_bounds ( Olivec_Canvas oc , int x , int y )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\olive\olivec_in_bounds(oc := input_oc; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:417](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f122704adca9e1c9"></a>
## `olivec_line`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_line ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , uint32_t color )
```

TODO: линии разной толщины.

TODO: AA для линии

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_line(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:643](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L643) · [olive.c:424](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L424) · [olive.c:425](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425)


<a id="method-capi_40b10d4f82dc2b17"></a>
## `olivec_normalize_rect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `canvas_width` | `size_t` | Параметр исходного C-объявления. |
| `canvas_height` | `size_t` | Параметр исходного C-объявления. |
| `nr` | `Olivec_Normalized_Rect *` | Параметр исходного C-объявления. |

```c
static inline bool olivec_normalize_rect ( int x , int y , int w , int h , size_t canvas_width , size_t canvas_height , Olivec_Normalized_Rect * nr )
```

Целью этой function является создание двух диапазонов x1..x2 и y1..y2, которые гарантированно можно будет безопасно перебирать по холсту размером pixels_width по pixels_height без каких-либо проверок границ.

Olivec_Normalized_Rect номер = {0}; if (olivec_normalize_rect(x, y, w, h, WIDTH, HEIGHT, &nr)) { for (int x = nr.x1; x <= nr.x2; ++x) { for (int y = nr.y1; y <= nr.y2; ++y) { OLIVEC_PIXEL(oc, x, y) = 0x69696969; } } } else { // Прямоугольник невидим, потому что он полностью находится за пределами границ }

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\olive\olivec_normalize_rect(x := input_x; y := input_y; w := input_w; h := input_h; canvas_width := input_canvas_width; canvas_height := input_canvas_height; nr := input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:449](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L449) · [olive.c:461](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)


<a id="method-capi_c48b262c45308fc4"></a>
## `olivec_normalize_triangle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `width` | `size_t` | Параметр исходного C-объявления. |
| `height` | `size_t` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `x3` | `int` | Параметр исходного C-объявления. |
| `y3` | `int` | Параметр исходного C-объявления. |
| `lx` | `int *` | Параметр исходного C-объявления. |
| `hx` | `int *` | Параметр исходного C-объявления. |
| `ly` | `int *` | Параметр исходного C-объявления. |
| `hy` | `int *` | Параметр исходного C-объявления. |

```c
static inline bool olivec_normalize_triangle ( size_t width , size_t height , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int * lx , int * hx , int * ly , int * hy )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
image\olive\olivec_normalize_triangle(width := input_width; height := input_height; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; lx := input_lx; hx := input_hx; ly := input_ly; hy := input_hy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:426](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4722bec7f1f36495"></a>
## `olivec_pixel_bilinear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sprite` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `nx` | `int` | Параметр исходного C-объявления. |
| `ny` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
static inline uint32_t olivec_pixel_bilinear ( Olivec_Canvas sprite , int nx , int ny , int w , int h )
```

TODO: olivec_pixel_bilinear  не проверяет выход за пределы поля. Но, возможно, этого и не должно быть. Возможно, это ответственность вызывающего function.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
image\olive\olivec_pixel_bilinear(sprite := input_sprite; nx := input_nx; ny := input_ny; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:955](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L955) · [olive.c:437](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)


<a id="method-capi_259a65bacebe7e97"></a>
## `olivec_rect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_rect ( Olivec_Canvas oc , int x , int y , int w , int h , uint32_t color )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_rect(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:420](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53acd31effbfe88a"></a>
## `olivec_sprite_blend`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `sprite` | `Olivec_Canvas` | Параметр исходного C-объявления. |

```c
static inline void olivec_sprite_blend ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_sprite_blend(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; sprite := input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:434](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a8016188a31f69b"></a>
## `olivec_sprite_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `sprite` | `Olivec_Canvas` | Параметр исходного C-объявления. |

```c
static inline void olivec_sprite_copy ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_sprite_copy(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; sprite := input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:435](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d78e2fb7afe62b67"></a>
## `olivec_sprite_copy_bilinear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |
| `sprite` | `Olivec_Canvas` | Параметр исходного C-объявления. |

```c
static inline void olivec_sprite_copy_bilinear ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_sprite_copy_bilinear(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; sprite := input_sprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:436](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b79d42358deb4c8"></a>
## `olivec_subcanvas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
static inline Olivec_Canvas olivec_subcanvas ( Olivec_Canvas oc , int x , int y , int w , int h )
```

**Native result:** `Olivec_Canvas`.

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

**Форма вызова:**

```lm2
image\olive\olivec_subcanvas(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:416](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416) · [vc.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/vc.c#L528)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91dd8ebf683f2dd3"></a>
## `olivec_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `text` | `const char *` | Параметр исходного C-объявления. |
| `x` | `int` | Параметр исходного C-объявления. |
| `y` | `int` | Параметр исходного C-объявления. |
| `font` | `Olivec_Font` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_text ( Olivec_Canvas oc , const char * text , int x , int y , Olivec_Font font , size_t size , uint32_t color )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
image\olive\olivec_text(oc := input_oc; text := input_text; x := input_x; y := input_y; font := input_font; size := input_size; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:433](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433) · [dots3d.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef98a55772782ac9"></a>
## `olivec_triangle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `x3` | `int` | Параметр исходного C-объявления. |
| `y3` | `int` | Параметр исходного C-объявления. |
| `color` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_triangle ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t color )
```

TODO: AA для треугольника

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_triangle(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; color := input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:875](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L875) · [olive.c:428](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)


<a id="method-capi_67b1a70f34528390"></a>
## `olivec_triangle3c`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `x3` | `int` | Параметр исходного C-объявления. |
| `y3` | `int` | Параметр исходного C-объявления. |
| `c1` | `uint32_t` | Параметр исходного C-объявления. |
| `c2` | `uint32_t` | Параметр исходного C-объявления. |
| `c3` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void olivec_triangle3c ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t c1 , uint32_t c2 , uint32_t c3 )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
image\olive\olivec_triangle3c(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; c1 := input_c1; c2 := input_c2; c3 := input_c3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:429](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429) · [triangle.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle.c#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3daab9f275e26b5"></a>
## `olivec_triangle3uv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `x3` | `int` | Параметр исходного C-объявления. |
| `y3` | `int` | Параметр исходного C-объявления. |
| `tx1` | `float` | Параметр исходного C-объявления. |
| `ty1` | `float` | Параметр исходного C-объявления. |
| `tx2` | `float` | Параметр исходного C-объявления. |
| `ty2` | `float` | Параметр исходного C-объявления. |
| `tx3` | `float` | Параметр исходного C-объявления. |
| `ty3` | `float` | Параметр исходного C-объявления. |
| `z1` | `float` | Параметр исходного C-объявления. |
| `z2` | `float` | Параметр исходного C-объявления. |
| `z3` | `float` | Параметр исходного C-объявления. |
| `texture` | `Olivec_Canvas` | Параметр исходного C-объявления. |

```c
static inline void olivec_triangle3uv ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_triangle3uv(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; tx1 := input_tx1; ty1 := input_ty1; tx2 := input_tx2; ty2 := input_ty2; tx3 := input_tx3; ty3 := input_ty3; z1 := input_z1; z2 := input_z2; z3 := input_z3; texture := input_texture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:431](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1cf1fd9093b0bd61"></a>
## `olivec_triangle3uv_bilinear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `x3` | `int` | Параметр исходного C-объявления. |
| `y3` | `int` | Параметр исходного C-объявления. |
| `tx1` | `float` | Параметр исходного C-объявления. |
| `ty1` | `float` | Параметр исходного C-объявления. |
| `tx2` | `float` | Параметр исходного C-объявления. |
| `ty2` | `float` | Параметр исходного C-объявления. |
| `tx3` | `float` | Параметр исходного C-объявления. |
| `ty3` | `float` | Параметр исходного C-объявления. |
| `z1` | `float` | Параметр исходного C-объявления. |
| `z2` | `float` | Параметр исходного C-объявления. |
| `z3` | `float` | Параметр исходного C-объявления. |
| `texture` | `Olivec_Canvas` | Параметр исходного C-объявления. |

```c
static inline void olivec_triangle3uv_bilinear ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\olive\olivec_triangle3uv_bilinear(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; tx1 := input_tx1; ty1 := input_ty1; tx2 := input_tx2; ty2 := input_ty2; tx3 := input_tx3; ty3 := input_ty3; z1 := input_z1; z2 := input_z2; z3 := input_z3; texture := input_texture)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:432](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6b34a0c406fae41"></a>
## `olivec_triangle3z`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Параметр исходного C-объявления. |
| `x1` | `int` | Параметр исходного C-объявления. |
| `y1` | `int` | Параметр исходного C-объявления. |
| `x2` | `int` | Параметр исходного C-объявления. |
| `y2` | `int` | Параметр исходного C-объявления. |
| `x3` | `int` | Параметр исходного C-объявления. |
| `y3` | `int` | Параметр исходного C-объявления. |
| `z1` | `float` | Параметр исходного C-объявления. |
| `z2` | `float` | Параметр исходного C-объявления. |
| `z3` | `float` | Параметр исходного C-объявления. |

```c
static inline void olivec_triangle3z ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float z1 , float z2 , float z3 )
```

**Native result:** `void`.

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

**Форма вызова:**

```lm2
image\olive\olivec_triangle3z(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; z1 := input_z1; z2 := input_z2; z3 := input_z3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [olive.c:430](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430) · [triangle3d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
