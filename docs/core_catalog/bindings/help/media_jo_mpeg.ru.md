# media:jo_mpeg — справка по методам

Закреплённая версия исходников: `1.03 (2024-08-15)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

<a id="example"></a>
## Пример на LMX · `jo_write_mpeg`

Откроем новый двоичный файл для записи. Для чёрного кадра 16 × 16 подготовим 1024 нулевых байта, по четыре байта на пиксель RGBX. Зададим 30 кадров в секунду.

```lm2
BlackVideoFrame:
    @FILE: file
    const_uchar_ptr: pixels
    run:
        int: width 16
        int: height 16
        int: fps 30
        video\jo_mpeg\jo_write_mpeg(file pixels width height fps)
```

В файл попадает кадр MPEG. У функции нет возвращаемого значения, поэтому ошибки записи нужно проверять у самого потока.

[`jo_write_mpeg`](#method-capi_4b1df25f0240a045)

## Практические примеры

- [Закодировать короткий серый ролик MPEG-1](#scenario-more_systems_mpeg_gray_clip)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_4b1df25f0240a045"></a>
## `jo_write_mpeg`

Чтобы получить для этого файл заголовка, либо вырежьте и вставьте заголовок, либо создайте jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, а затем включите в него jo_mpeg.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `rgbx` | `const_uchar_ptr` | Пиксели входного кадра по четыре байта на пиксель: красный, зелёный и синий, затем неиспользуемый байт. † |
| `width` | `int` | Ширина входного кадра в пикселях. † |
| `height` | `int` | Высота входного кадра в пикселях. † |
| `fps` | `int` | Запрошенная частота кадров видео MPEG в кадрах в секунду. † |

```c
extern void jo_write_mpeg ( FILE * fp , const unsigned char * rgbx , int width , int height , int fps )
```

**Нативный результат:** `void`.

**Форма вызова [`jo_write_mpeg`](../video.lm2#L2336):**

```lm2
video\jo_mpeg\jo_write_mpeg(input_fp input_rgbx input_width input_height input_fps)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает false в случае неудачи

</details>

Источник: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходники автора: jo_mpeg](https://www.jonolick.com/code.html)

<a id="scenario-more_systems_mpeg_gray_clip"></a>
**Закодировать короткий серый ролик MPEG-1**

Запишем четыре серых кадра RGBX размером 16 × 16 при 25 кадрах в секунду. Затем передадим временный файл низкоуровневому декодеру pl_mpeg.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMpegGrayClip:
    return: int
    run:
        [1024]uchar: pixels
        [768]uchar: rgb
        int: i 0
        while: i < 256
            pixels[4 * i] := 128
            pixels[4 * i + 1] := 128
            pixels[4 * i + 2] := 128
            pixels[4 * i + 3] := 255
            i += 1
        @Standard\File: file Standard\tmpfile()
        Standard\assert(file != 0)
        int: n 0
        while: n < 4
            video\jo_mpeg\jo_write_mpeg(file @pixels[0] 16 16 25)
            n += 1
        Standard\assert(Standard\fflush(file) = 0)
        Standard\rewind(file)
        @video\pl_mpeg\plm_buffer_t: buffer video\pl_mpeg\plm_buffer_create_with_file(file 0)
        Standard\assert(buffer != 0)
        @video\pl_mpeg\plm_video_t: decoder video\pl_mpeg\plm_video_create_with_buffer(buffer 1)
        Standard\assert(decoder != 0)
        video\pl_mpeg\plm_video_set_no_delay(decoder 1)
        n := 0
        while: n < 4
            @video\pl_mpeg\plm_frame_t: frame video\pl_mpeg\plm_video_decode(decoder)
            Standard\assert(frame != 0 && frame\width = 16 && frame\height = 16)
            Standard\assert(video\pl_mpeg\plm_video_get_framerate(decoder) = 25.0)
            video\pl_mpeg\plm_frame_to_rgb(frame @rgb[0] 48)
            i := 0
            while: i < 768
                Standard\assert(rgb[i] >= 126 && rgb[i] <= 130)
                i += 1
            n += 1
        Standard\assert(video\pl_mpeg\plm_video_decode(decoder) = 0)
        video\pl_mpeg\plm_video_destroy(decoder)
        Standard\assert(Standard\fclose(file) = 0)
        Standard\puts("MPEG-1: 4 grey 16x16 frames at 25 fps")
        return: 0
```

Декодер возвращает четыре кадра с теми же размерами и частотой. Все каналы восстановленных пикселей близки к 128; небольшой допуск учитывает потери сжатия.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.lm3&lang=ru&ref=main#line-1)
