# graphics:gifdec — справка по методам

Закреплённая версия исходников: `1dcbae193635`. Лицензия: Заявление о передаче в общественное достояние в исходном README.

<a id="example"></a>
## Пример на LMX · `gd_is_bgcolor`

В активной палитре GIF фону соответствует цвет с компонентами 10, 20 и 30. Передадим их тремя байтами в порядке красный, зелёный, синий.

```lm2
IsBackground:
    @image\gifdec\gd_GIF: gif
    uint8_t_array_3_parameter: rgb
    return: int
    run:
        return: image\gifdec\gd_is_bgcolor(gif rgb)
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

**Форма вызова [`gd_close_gif`](../image.lm2#L2687):**

```lm2
image\gifdec\gd_close_gif(input_gif)
```

**Реализация C:** [gifdec.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-525)

Источник: [gifdec.h:50](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50) · [gifdec.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L50)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_close_gif](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50)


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

**Форма вызова [`gd_get_frame`](../image.lm2#L2679):**

```lm2
image\gifdec\gd_get_frame(input_gif)
```

**Реализация C:** [gifdec.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-486)

Источник: [gifdec.c:484](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.c#L484) · [gifdec.h:46](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46) · [gifdec.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_get_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)


<a id="method-capi_f3edcc8f2606fd75"></a>
## `gd_is_bgcolor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@gd_GIF` | Открытый декодер GIF и состояние текущего кадра анимации. † |
| `color` | `uint8_t_array_3_parameter` | Цвет RGB для сравнения с фоновым цветом GIF. † |

**Тип результата LMX:** `int`.

```c
int gd_is_bgcolor ( gd_GIF * gif , uint8_t color [ 3 ] )
```

**Нативный результат:** `int`.

**Форма вызова [`gd_is_bgcolor`](../image.lm2#L2668):**

```lm2
image\gifdec\gd_is_bgcolor(input_gif input_color)
```

**Реализация C:** [gifdec.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-513)

Источник: [gifdec.h:48](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48) · [gifdec.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L48)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_is_bgcolor](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48)


<a id="method-capi_3f53eb9c0fa1f275"></a>
## `gd_open_gif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const_char_ptr` | Путь к открываемому GIF-файлу. † |

**Тип результата LMX:** `@gd_GIF`.

```c
gd_GIF * gd_open_gif ( const char * fname )
```

**Нативный результат:** `gd_GIF *`.

**Форма вызова [`gd_open_gif`](../image.lm2#L2635):**

```lm2
image\gifdec\gd_open_gif(input_fname)
```

**Реализация C:** [gifdec.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-41)

Источник: [gifdec.h:45](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L45) · [gifdec.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L45)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_open_gif](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L45)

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
        @Standard\File: file Standard\fopen("pixel.gif" "wb")
        Standard\assert(file != 0 && Standard\fwrite(@SystemsFixtures\gif[0] 1 length(SystemsFixtures\gif) file) = length(SystemsFixtures\gif))
        Standard\assert(Standard\fclose(file) = 0)
        @image\gifdec\gd_GIF: gif image\gifdec\gd_open_gif("pixel.gif")
        Standard\assert(gif != 0 && gif\width = 1 && gif\height = 1)
        [3]uchar: rgb
        Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
        image\gifdec\gd_render_frame(gif @rgb[0])
        Standard\assert(rgb[0] = 255 && rgb[1] = 0 && rgb[2] = 0)
        Standard\assert(image\gifdec\gd_get_frame(gif) = 0)
        image\gifdec\gd_rewind(gif)
        Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
        image\gifdec\gd_close_gif(gif)
        Standard\assert(Standard\remove("pixel.gif") = 0)
        Standard\puts("GIF: red frame, end, rewind")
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

**Форма вызова [`gd_render_frame`](../image.lm2#L2656):**

```lm2
image\gifdec\gd_render_frame(input_gif input_buffer)
```

**Реализация C:** [gifdec.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-506)

Источник: [gifdec.h:47](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47) · [gifdec.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L47)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_render_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47)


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

**Форма вызова [`gd_rewind`](../image.lm2#L2692):**

```lm2
image\gifdec\gd_rewind(input_gif)
```

**Реализация C:** [gifdec.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-519)

Источник: [gifdec.h:49](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49) · [gifdec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L49)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_rewind](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49)
