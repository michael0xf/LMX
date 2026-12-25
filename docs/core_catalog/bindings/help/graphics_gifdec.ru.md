# graphics:gifdec — справка по методам

Закреплённая версия исходников: `1dcbae193635`. Лицензия: Заявление о передаче в общественное достояние в исходном README.

<a id="example"></a>
## Пример на LMX · `gd_is_bgcolor`

В активной палитре GIF фону соответствует цвет с компонентами 10, 20 и 30. Передадим их тремя байтами в порядке красный, зелёный, синий.

```lm2
IsBackground:
    gif :@image.gifdec\gd_GIF
    rgb :@[]uint8_t
    return: int
    run:
        return: image.gifdec\gd_is_bgcolor(gif rgb)
```

Результат 1 означает совпадение с фоном текущей палитры.

[`gd_is_bgcolor`](#method-capi_f3edcc8f2606fd75)

## Практические примеры

- [Прочитать кадр GIF и вернуться к началу](#scenario-more_systems_gif_single_frame)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_4de055fe79192dc9"></a>
## `gd_close_gif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | Открытый декодер GIF и состояние текущего кадра анимации. † |

```c
void gd_close_gif ( gd_GIF * gif )
```

**Нативный результат:** `void`.

**Форма вызова [`gd_close_gif`](../image.lm2#L2554):**

```lm2
image.gifdec\gd_close_gif(input_gif)
```

**Реализация C:** [gifdec.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-525)

Источник: [gifdec.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-50) · [LMX adapter: image.lm2:2550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550) · [gifdec.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-50) · [LMX adapter: image.lm2:2550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_d4936fc32c91ea9e"></a>
## `gd_get_frame`

Вернуть 1, если получен frame; 0, если есть прицеп GIF; -1 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | Открытый декодер GIF и состояние текущего кадра анимации. † |

**Тип результата LMX:** `int`.

```c
int gd_get_frame ( gd_GIF * gif )
```

**Нативный результат:** `int`.

**Форма вызова [`gd_get_frame`](../image.lm2#L2546):**

```lm2
image.gifdec\gd_get_frame(input_gif)
```

**Реализация C:** [gifdec.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-486)

Источник: [gifdec.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-484) · [gifdec.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-46) · [LMX adapter: image.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2540) · [gifdec.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-46) · [LMX adapter: image.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2540)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_f3edcc8f2606fd75"></a>
## `gd_is_bgcolor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | Открытый декодер GIF и состояние текущего кадра анимации. † |
| `color` | `@[]uint8_t` | Цвет RGB для сравнения с фоновым цветом GIF. † |

**Тип результата LMX:** `int`.

```c
int gd_is_bgcolor ( gd_GIF * gif , uint8_t color [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`gd_is_bgcolor`](../image.lm2#L2535):**

```lm2
image.gifdec\gd_is_bgcolor(input_gif input_color)
```

**Реализация C:** [gifdec.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-513)

Источник: [gifdec.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-48) · [LMX adapter: image.lm2:2528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2528) · [gifdec.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-48) · [LMX adapter: image.lm2:2528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2528)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_3f53eb9c0fa1f275"></a>
## `gd_open_gif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const: @char` | Путь к открываемому GIF-файлу. † |

**Тип результата LMX:** `@gd_GIF`.

```c
gd_GIF * gd_open_gif ( const char * fname )
```

**Нативный результат:** `gd_GIF *`.

**Форма вызова [`gd_open_gif`](../image.lm2#L2512):**

```lm2
image.gifdec\gd_open_gif(input_fname)
```

**Реализация C:** [gifdec.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-41)

Источник: [gifdec.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-45) · [LMX adapter: image.lm2:2507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2507) · [gifdec.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-45) · [LMX adapter: image.lm2:2507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2507)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="scenario-more_systems_gif_single_frame"></a>
**Прочитать кадр GIF и вернуться к началу**

Запишем минимальный GIF с красным пикселем во временный файл. gifdec читает кадры последовательно; палитра преобразуется в RGB.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsGifSingleFrame:
    return: int
    run:
        file :@standard.File standard.fopen("pixel.gif" "wb")
        standard.assert(file != 0 && standard.fwrite(@(more_systems_media.SystemsFixtures\gif[0]) 1 length(more_systems_media.SystemsFixtures\gif) file) = length(more_systems_media.SystemsFixtures\gif))
        standard.assert(standard.fclose(file) = 0)
        gif :@image.gifdec\gd_GIF image.gifdec\gd_open_gif("pixel.gif")
        standard.assert(gif != 0 && gif\width = 1 && gif\height = 1)
        rgb :[3]uchar
        standard.assert(image.gifdec\gd_get_frame(gif) = 1)
        image.gifdec\gd_render_frame(gif @rgb[0])
        standard.assert(rgb[0] = 255 && rgb[1] = 0 && rgb[2] = 0)
        standard.assert(image.gifdec\gd_get_frame(gif) = 0)
        image.gifdec\gd_rewind(gif)
        standard.assert(image.gifdec\gd_get_frame(gif) = 1)
        image.gifdec\gd_close_gif(gif)
        standard.assert(standard.remove("pixel.gif") = 0)
        standard.puts("GIF: red frame, end, rewind")
        return: 0
```

Первый кадр даёт (255, 0, 0), затем наступает конец. После перемотки тот же кадр снова доступен.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7201a249ce2ea2f3"></a>
## `gd_render_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | Открытый декодер GIF и состояние текущего кадра анимации. † |
| `buffer` | `@uint8_t` | Целевой буфер пикселей RGB для скомпонованного текущего кадра. † |

```c
void gd_render_frame ( gd_GIF * gif , uint8_t * buffer )
```

**Нативный результат:** `void`.

**Форма вызова [`gd_render_frame`](../image.lm2#L2523):**

```lm2
image.gifdec\gd_render_frame(input_gif input_buffer)
```

**Реализация C:** [gifdec.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-506)

Источник: [gifdec.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-47) · [LMX adapter: image.lm2:2517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2517) · [gifdec.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-47) · [LMX adapter: image.lm2:2517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2517)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_873df9178571cf2c"></a>
## `gd_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | Открытый декодер GIF и состояние текущего кадра анимации. † |

```c
void gd_rewind ( gd_GIF * gif )
```

**Нативный результат:** `void`.

**Форма вызова [`gd_rewind`](../image.lm2#L2559):**

```lm2
image.gifdec\gd_rewind(input_gif)
```

**Реализация C:** [gifdec.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-519)

Источник: [gifdec.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-49) · [LMX adapter: image.lm2:2550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550) · [gifdec.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-49) · [LMX adapter: image.lm2:2550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)
