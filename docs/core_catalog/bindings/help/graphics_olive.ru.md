# graphics:olive — справка по методам

Закреплённая версия исходников: `e2a3edb585ea`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `olivec_in_bounds`

Проверим, входит ли пиксель (1, 2) в холст шириной 2 и высотой 3.

```lm2
LastPixel:
    image\olive\Olivec_Canvas: canvas
    return: native_bool
    run:
        int: column := 1
        int: row := 2
        return: image\olive\olivec_in_bounds(canvas column row)
```

Нумерация начинается с нуля. Метод подтверждает, что это последняя допустимая позиция в обеих координатах.

[`olivec_in_bounds`](#method-capi_72a92ba9e6bc5650)

## Практические примеры

- [Обрезать прямоугольник по краю изображения](#scenario-more_systems_olive_clipped_rect)

## Примеры вызовов

[`olivec_barycentric`](#worked-capi_c8ba4b084c05d9cb) · [`olivec_blend_color`](#worked-capi_b8fc14b5872f4673) · [`olivec_frame`](#worked-capi_e48062f17698344a) · [`olivec_pixel_bilinear`](#worked-capi_4722bec7f1f36495)

[`olivec_sprite_blend`](#worked-capi_53acd31effbfe88a)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_c8ba4b084c05d9cb"></a>
## `olivec_barycentric`

примечание: мы подразумеваем u3 = det - u1 - u2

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

**Нативный результат:** `bool`.

**Форма вызова [`olivec_barycentric`](../image.lm2#L73016):**

```lm2
image\olive\olivec_barycentric(input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_xp input_yp input_u1 input_u2 input_det)
```

<a id="worked-capi_c8ba4b084c05d9cb"></a>
**Пример на LMX · `olivec_barycentric`**

Сохраним ответ `olivec_barycentric` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := image\olive\olivec_barycentric(x1 y1 x2 y2 x3 y3 xp yp u1 u2 det)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [olive.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-744)

Источник: [olive.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-743) · [olive.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-427) · [olive.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-427)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:427 (olive: olivec_barycentric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-427)


<a id="method-capi_b8fc14b5872f4673"></a>
## `olivec_blend_color`

TODO: пользовательские format пикселей. Возможно, мы сможем хранить информацию о format пикселей в Olivec_Canvas.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c1` | `@uint32_t` | Целевой упакованный цвет, обновляемый альфа-смешиванием. † |
| `c2` | `uint32_t` | Исходный упакованный цвет, накладываемый на целевой. † |

```c
static inline void olivec_blend_color ( uint32_t * c1 , uint32_t c2 )
```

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

Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

**Форма вызова [`olivec_blend_color`](../image.lm2#L73068):**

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

**Реализация C:** [olive.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-535)

Источник: [olive.c:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-527) · [olive.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-418) · [triangle3d.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Ftriangle3d.c&lang=ru#line-108) · [olive.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-418)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:418 (olive: olivec_blend_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-418)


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

Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

**Форма вызова [`olivec_canvas`](../image.lm2#L73056):**

```lm2
image\olive\olivec_canvas(input_pixels input_width input_height input_stride)
```

**Реализация C:** [olive.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-469)

Источник: [olive.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-415) · [dots3d.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=ru#line-27) · [olive.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-415)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:415 (olive: olivec_canvas)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-415)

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
        image\olive\Olivec_Canvas: canvas := image\olive\olivec_canvas(@pixels[0] 4 3 4)
        image\olive\olivec_fill(canvas 0xff000000)
        image\olive\olivec_rect(canvas, -1, 1, 3, 2, 0xff0000ff)
        int: y := 0
        while: y < 3
            int: x := 0
            while: x < 4
                uint: expected := 0xff000000
                if: y >= 1 && x < 2
                    expected := 0xff0000ff
                Standard\assert(pixels[y * 4 + x] = expected)
                x += 1
            y += 1
        Standard\puts("clipped rectangle: 4 pixels")
        return: 0
```

Закрашены ровно четыре видимых пикселя в двух нижних строках. Остальные сохраняют цвет фона.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_olive_clipped_rect.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_olive_clipped_rect.lm3&lang=ru&ref=main#line-1)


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

Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

**Форма вызова [`olivec_circle`](../image.lm2#L72974):**

```lm2
image\olive\olivec_circle(input_oc input_cx input_cy input_r input_color)
```

**Реализация C:** [olive.c:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-612)

Источник: [olive.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-422) · [dots3d.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=ru#line-59) · [olive.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-422)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:422 (olive: olivec_circle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-422)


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

**Форма вызова [`olivec_ellipse`](../image.lm2#L72920):**

```lm2
image\olive\olivec_ellipse(input_oc input_cx input_cy input_rx input_ry input_color)
```

**Реализация C:** [olive.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-592)

Источник: [olive.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-423) · [olive.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-423)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:423 (olive: olivec_ellipse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-423)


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

Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

**Форма вызова [`olivec_fill`](../image.lm2#L72985):**

```lm2
image\olive\olivec_fill(input_oc input_color)
```

**Реализация C:** [olive.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-554)

Источник: [olive.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-419) · [dots3d.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=ru#line-29) · [olive.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-419)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:419 (olive: olivec_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-419)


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

**Форма вызова [`olivec_frame`](../image.lm2#L72901):**

```lm2
image\olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
```

<a id="worked-capi_e48062f17698344a"></a>
**Пример на LMX · `olivec_frame`**

Посчитаем вызовы `olivec_frame` при обработке очередного элемента.

```lm2
if: hasItem
    image\olive\olivec_frame(oc x y w h thiccness color)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [olive.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-574)

Источник: [olive.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421) · [olive.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:421 (olive: olivec_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421)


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

**Форма вызова [`olivec_in_bounds`](../image.lm2#L72664):**

```lm2
image\olive\olivec_in_bounds(input_oc input_x input_y)
```

**Реализация C:** [olive.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-638)

Источник: [olive.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-417) · [olive.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-417)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:417 (olive: olivec_in_bounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-417)


<a id="method-capi_f122704adca9e1c9"></a>
## `olivec_line`

TODO: линии разной толщины.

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

**Нативный результат:** `void`.

**Форма вызова [`olivec_line`](../image.lm2#L72939):**

```lm2
image\olive\olivec_line(input_oc input_x1 input_y1 input_x2 input_y2 input_color)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TODO: AA для линии

</details>

**Реализация C:** [olive.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-644)

Источник: [olive.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-643) · [olive.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-424) · [olive.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-425) · [olive.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-425)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:425 (olive: olivec_line)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-425)


<a id="method-capi_40b10d4f82dc2b17"></a>
## `olivec_normalize_rect`

Целью этой function является создание двух диапазонов x1..x2 и y1..y2, которые гарантированно можно будет безопасно перебирать по холсту размером pixels_width по pixels_height без каких-либо проверок границ.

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

**Нативный результат:** `bool`.

**Форма вызова [`olivec_normalize_rect`](../image.lm2#L73040):**

```lm2
image\olive\olivec_normalize_rect(input_x input_y input_w input_h input_canvas_width input_canvas_height input_nr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Olivec_Normalized_Rect номер = {0}; if (olivec_normalize_rect(x, y, w, h, WIDTH, HEIGHT, &nr)) { for (int x = nr.x1; x <= nr.x2; ++x) { for (int y = nr.y1; y <= nr.y2; ++y) { OLIVEC_PIXEL(oc, x, y) = 0x69696969; } } } else { // Прямоугольник невидим, потому что он полностью находится за пределами границ }

</details>

**Реализация C:** [olive.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-480)

Источник: [olive.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-449) · [olive.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-461) · [olive.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-461)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:461 (olive: olivec_normalize_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-461)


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

**Форма вызова [`olivec_normalize_triangle`](../image.lm2#L73100):**

```lm2
image\olive\olivec_normalize_triangle(input_width input_height input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_lx input_hx input_ly input_hy)
```

**Реализация C:** [olive.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-757)

Источник: [olive.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-426) · [olive.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-426)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:426 (olive: olivec_normalize_triangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-426)


<a id="method-capi_4722bec7f1f36495"></a>
## `olivec_pixel_bilinear`

TODO: olivec_pixel_bilinear  не проверяет выход за пределы поля. Но, возможно, этого и не должно быть. Возможно, это ответственность вызывающего function.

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

**Нативный результат:** `uint32_t`.

**Форма вызова [`olivec_pixel_bilinear`](../image.lm2#L72701):**

```lm2
image\olive\olivec_pixel_bilinear(input_sprite input_nx input_ny input_w input_h)
```

<a id="worked-capi_4722bec7f1f36495"></a>
**Пример на LMX · `olivec_pixel_bilinear`**

Сверим ответ `olivec_pixel_bilinear` с контрольным значением `expected` того же типа.

```lm2
uint32_t: observed := image\olive\olivec_pixel_bilinear(sprite nx ny w h)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [olive.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-957)

Источник: [olive.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-955) · [olive.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-437) · [olive.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-437)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:437 (olive: olivec_pixel_bilinear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-437)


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

**Форма вызова [`olivec_rect`](../image.lm2#L72957):**

```lm2
image\olive\olivec_rect(input_oc input_x input_y input_w input_h input_color)
```

**Реализация C:** [olive.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-563)

Источник: [olive.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-420) · [olive.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-420)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:420 (olive: olivec_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-420)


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

**Форма вызова [`olivec_sprite_blend`](../image.lm2#L72720):**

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

**Реализация C:** [olive.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-911)

Источник: [olive.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-434) · [olive.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-434)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:434 (olive: olivec_sprite_blend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-434)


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

**Форма вызова [`olivec_sprite_copy`](../image.lm2#L72730):**

```lm2
image\olive\olivec_sprite_copy(input_oc input_x input_y input_w input_h input_sprite)
```

**Реализация C:** [olive.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-932)

Источник: [olive.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-435) · [olive.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-435)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:435 (olive: olivec_sprite_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-435)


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

**Форма вызова [`olivec_sprite_copy_bilinear`](../image.lm2#L72740):**

```lm2
image\olive\olivec_sprite_copy_bilinear(input_oc input_x input_y input_w input_h input_sprite)
```

**Реализация C:** [olive.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-997)

Источник: [olive.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-436) · [olive.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-436)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:436 (olive: olivec_sprite_copy_bilinear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-436)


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

Лицензия примера — MIT.

**Форма вызова [`olivec_subcanvas`](../image.lm2#L72682):**

```lm2
image\olive\olivec_subcanvas(input_oc input_x input_y input_w input_h)
```

**Реализация C:** [olive.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-517)

Источник: [olive.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-416) · [vc.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fvc.c&lang=ru#line-528) · [olive.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-416)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:416 (olive: olivec_subcanvas)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-416)


<a id="method-capi_91dd8ebf683f2dd3"></a>
## `olivec_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oc` | `Olivec_Canvas` | Представление холста с целевыми пикселями, размерами и шагом строки. † |
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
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

Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

**Форма вызова [`olivec_text`](../image.lm2#L72650):**

```lm2
image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
```

**Реализация C:** [olive.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-891)

Источник: [olive.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-433) · [dots3d.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=ru#line-65) · [olive.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-433)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:433 (olive: olivec_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-433)


<a id="method-capi_ef98a55772782ac9"></a>
## `olivec_triangle`

TODO: AA для треугольника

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

**Нативный результат:** `void`.

**Форма вызова [`olivec_triangle`](../image.lm2#L72853):**

```lm2
image\olive\olivec_triangle(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_color)
```

**Реализация C:** [olive.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-876)

Источник: [olive.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-875) · [olive.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-428) · [olive.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-428)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:428 (olive: olivec_triangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-428)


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

Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

**Форма вызова [`olivec_triangle3c`](../image.lm2#L72880):**

```lm2
image\olive\olivec_triangle3c(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_c1 input_c2 input_c3)
```

**Реализация C:** [olive.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-784)

Источник: [olive.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-429) · [triangle.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Ftriangle.c&lang=ru#line-49) · [olive.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-429)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:429 (olive: olivec_triangle3c)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-429)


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

**Форма вызова [`olivec_triangle3uv`](../image.lm2#L72808):**

```lm2
image\olive\olivec_triangle3uv(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

**Реализация C:** [olive.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-816)

Источник: [olive.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-431) · [olive.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-431)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:431 (olive: olivec_triangle3uv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-431)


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

**Форма вызова [`olivec_triangle3uv_bilinear`](../image.lm2#L72829):**

```lm2
image\olive\olivec_triangle3uv_bilinear(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

**Реализация C:** [olive.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-843)

Источник: [olive.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-432) · [olive.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-432)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:432 (olive: olivec_triangle3uv_bilinear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-432)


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

Понадобится интерактивный терминал с поддержкой управляющих последовательностей ANSI. Лицензия примера — MIT.

**Форма вызова [`olivec_triangle3z`](../image.lm2#L72767):**

```lm2
image\olive\olivec_triangle3z(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_z1 input_z2 input_z3)
```

**Реализация C:** [olive.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-800)

Источник: [olive.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-430) · [triangle3d.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Ftriangle3d.c&lang=ru#line-73) · [olive.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-430)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:430 (olive: olivec_triangle3z)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-430)
