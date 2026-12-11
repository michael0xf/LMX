# media:jo_gif — справка по методам

Закреплённая версия исходников: `1.00 (2015-11-03)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

<a id="example"></a>
## Пример на LMX · `jo_gif_start`

Передадим имя нового файла GIF строкой C. Создадим изображение 16 × 16 с палитрой из 32 цветов. Нуль в поле повторения задаёт бесконечный цикл.

```lm2
CreateSmallGif:
    const_char_ptr: filename
    return: image\jo_gif\jo_gif_t
    run:
        short: width 16
        short: height 16
        short: repeat 0
        int: colors 32
        return: image\jo_gif\jo_gif_start(filename width height repeat colors)
```

Результат хранит состояние записи. Проверьте поле `fp`, затем добавьте кадр через `jo_gif_frame` и завершите файл вызовом `jo_gif_end`.

[`jo_gif_start`](#method-capi_004a3b6330597532)

## Практические примеры

- [Записать кадр GIF с локальной палитрой](#scenario-more_systems_jo_gif_file)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_b51b879aeb0dccae"></a>
## `jo_gif_end`

гиф | состояние (возвращено из jo_gif_start)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@jo_gif_t` | Состояние вывода GIF с файлом, общей палитрой и размерами анимации. † |

```c
extern void jo_gif_end ( jo_gif_t * gif )
```

**Нативный результат:** `void`.

**Форма вызова [`jo_gif_end`](../image.lm2#L67072):**

```lm2
image\jo_gif\jo_gif_end(input_gif)
```

Источник: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_d0152a072505d0ae"></a>
## `jo_gif_frame`

гиф | состояние (возвращено из jo_gif_start) rgba | пиксели delayCsec | промежуток времени между frame (в сантисекундах) localPalette | true, если вы хотите, чтобы для этого frame была создана уникальная палитра (не влияет на будущие frame)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@jo_gif_t` | Состояние вывода GIF с файлом, общей палитрой и размерами анимации. † |
| `rgba` | `@uchar` | Массив пикселей кадра с чередующимися байтами красного, зелёного, синего и альфа-канала. † |
| `delayCsec` | `short` | Задержка показа этого кадра в сотых долях секунды. † |
| `localPalette` | `native_bool` | Истина создаёт палитру для данного кадра без замены палитр последующих кадров. † |

```c
extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )
```

**Нативный результат:** `void`.

**Форма вызова [`jo_gif_frame`](../image.lm2#L67062):**

```lm2
image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
```

Источник: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_004a3b6330597532"></a>
## `jo_gif_start`

ширина/высота | то же самое для каждого повтора frame | 0 = повторяться вечно, 1 = повторяться один раз и т. д. palSize | должна быть степенью 2 - 1. so, 255, а не 256.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `width` | `short` | Общая для всех кадров анимации ширина в пикселях. † |
| `height` | `short` | Общая для всех кадров анимации высота в пикселях. † |
| `repeat` | `short` | Число повторов анимации; ноль запрашивает бесконечное повторение. † |
| `palSize` | `int` | Параметр размера палитры в виде степени двойки минус один, например 255 для 256 цветов. † |

**Тип результата LMX:** `jo_gif_t`.

```c
extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )
```

**Нативный результат:** `jo_gif_t`.

**Форма вызова [`jo_gif_start`](../image.lm2#L67044):**

```lm2
image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
```

Источник: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)

<a id="scenario-more_systems_jo_gif_file"></a>
**Записать кадр GIF с локальной палитрой**

Создадим красный кадр 4 × 4 и передадим его jo_gif. Палитра — таблица цветов, к которой обращаются пиксели GIF.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"

MoreSystemsJoGifFile:
    return: int
    run:
        [64]uchar: pixels
        int: i 0
        while: i < 16
            pixels[4 * i] := 255
            pixels[4 * i + 1] := 0
            pixels[4 * i + 2] := 0
            pixels[4 * i + 3] := 255
            i += 1
        image\jo_gif\jo_gif_t: writer image\jo_gif\jo_gif_start("palette.gif" 4 4 0 255)
        Standard\assert(writer\fp != 0)
        image\jo_gif\jo_gif_frame(@writer @pixels[0] 5 0)
        image\jo_gif\jo_gif_end(@writer)
        @image\gifdec\gd_GIF: reader image\gifdec\gd_open_gif("palette.gif")
        Standard\assert(reader != 0 && reader\width = 4 && reader\height = 4)
        Standard\assert(image\gifdec\gd_get_frame(reader) = 1 && reader\gce\delay = 5)
        [48]uchar: rgb
        image\gifdec\gd_render_frame(reader @rgb[0])
        i := 0
        while: i < 16
            Standard\assert(rgb[3 * i] >= 240 && rgb[3 * i + 1] <= 16 && rgb[3 * i + 2] <= 16)
            i += 1
        Standard\assert(image\gifdec\gd_get_frame(reader) = 0)
        image\gifdec\gd_close_gif(reader)
        Standard\assert(Standard\remove("palette.gif") = 0)
        Standard\puts("jo_gif: red 4x4 frame, delay = 5 cs")
        return: 0
```

После закрытия файла gifdec читает красный кадр 4 × 4 с задержкой 5 сотых секунды. Цвет проверяется с учётом округления при подборе палитры.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.lm3&lang=ru&ref=main#line-1)
