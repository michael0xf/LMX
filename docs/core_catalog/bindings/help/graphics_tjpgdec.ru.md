# graphics:tjpgdec — справка по методам

Закреплённая версия исходников: `R0.03 + official patch1 (2023-05-17; build view)`. Лицензия: Разрешительное уведомление ChaN.

<a id="example"></a>
## Пример на LMX · `jd_prepare`

Источник содержит 16 нулевых байтов. Подготовим декодер, рабочую область на 4096 байтов и функцию `readBytes`, которая возвращает 0 на конце потока.

```lm2
ReadJpegHeader:
    decoder :@image.tjpgdec\JDEC
    readBytes :image.tjpgdec\jd_prepare_infunc_callback
    @: pool source
    return: image.tjpgdec\JRESULT
    run:
        capacity :size_t 4096
        return: image.tjpgdec\jd_prepare(decoder readBytes pool capacity source)
```

До конца потока не найдено начало JPEG. Код `JDR_INP` (2) показывает, что продолжать декодирование нельзя.

[`jd_prepare`](#method-capi_2d369764c2d816c7)

## Практические примеры

- [Принять блоки декодированного JPEG](#scenario-more_systems_jpeg_blocks)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_ad25fd77f65640fe"></a>
## `jd_decomp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jd` | `@JDEC` | Инициализированный decompression object. |
| `outfunc` | `jd_decomp_outfunc_callback` | Функция вывода RGB. |
| `scale` | `uint8_t` | Output de-scaling factor от 0 до 3. |

**Тип результата LMX:** `JRESULT`.

```c
JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )
```

**Нативный результат:** `JRESULT`.

**Форма вызова [`jd_decomp`](../image.lm2#L79731):**

```lm2
image.tjpgdec\jd_decomp(input_jd input_outfunc input_scale)
```

**Реализация C:** [tjpgd.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-1118)

Источник: [tjpgd.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=ru#line-95) · [LMX adapter: image.lm2:79722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79722) · [tjpgd.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-1119) · [tjpgd.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-1120) · [tjpgd.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-1121)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)


<a id="method-capi_2d369764c2d816c7"></a>
## `jd_prepare`

function TJpgDec API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jd` | `@JDEC` | Пустой decompressor object. |
| `infunc` | `jd_prepare_infunc_callback` | Функция чтения JPEG stream. |
| `pool` | `@` | Working buffer сессии decompression. |
| `sz_pool` | `size_t` | Размер working buffer. |
| `dev` | `@` | I/O device identifier сессии. |

**Тип результата LMX:** `JRESULT`.

```c
JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )
```

**Нативный результат:** `JRESULT`.

**Форма вызова [`jd_prepare`](../image.lm2#L79750):**

```lm2
image.tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
```

**Реализация C:** [tjpgd.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-962)

Источник: [tjpgd.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=ru#line-93) · [LMX adapter: image.lm2:79736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79736) · [tjpgd.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=ru#line-94) · [LMX adapter: image.lm2:79736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79736) · [tjpgd.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-967) · [tjpgd.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-964) · [tjpgd.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-963) · [tjpgd.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-965) · [tjpgd.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-966)

[По теме: Как pixels, цвет и image formats образуют цифровое изображение](../../../../html/read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="scenario-more_systems_jpeg_blocks"></a>
**Принять блоки декодированного JPEG**

Дадим TJpgDec рабочую память и два обратных вызова: первый читает исходные байты, второй принимает прямоугольники RGB-пикселей.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_tjpgdec.lm2"

MoreSystemsJpegBlocks:
    return: int
    run:
        decoder :image.tjpgdec\JDEC
        workspace :[4096]uchar
        graphics_tjpgdec.Transfer: io
        io\offset := 0
        io\pixels := 0
        standard.assert(image.tjpgdec\jd_prepare(@decoder graphics_tjpgdec.inputCallback() @workspace[0] 4096 @io) = graphics_tjpgdec.JDR_OK())
        standard.assert(decoder\width = 8 && decoder\height = 8)
        standard.assert(image.tjpgdec\jd_decomp(@decoder graphics_tjpgdec.outputCallback() 0) = graphics_tjpgdec.JDR_OK())
        standard.assert(io\pixels = 64)
        standard.puts("TJpgDec: 64 RGB pixels received")
        return: 0
```

Декодирование изображения 8 × 8 передаёт 64 пикселя. Обратный вызов проверяет, что все три канала каждого пикселя равны 128.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.lm3&lang=ru&ref=main#line-1)
