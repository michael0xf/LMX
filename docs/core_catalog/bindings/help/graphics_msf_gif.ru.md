# graphics:msf_gif — справка по методам

Закреплённая версия исходников: `v2.4`. Лицензия: MIT OR Unlicense.

<a id="example"></a>
## Пример на LMX · `msf_gif_begin`

Начнём запись анимации GIF размером 16 × 16. Подготовим новую структуру кодировщика, заполнив её нулями.

```lm2
StartAnimation:
    @image\msf_gif\MsfGifState: encoder
    return: int
    run:
        int: width := 16
        int: height := 16
        return: image\msf_gif\msf_gif_begin(encoder width height)
```

Результат 1 разрешает добавлять кадры. Завершите запись через `msf_gif_end`, а после использования освободите полученный буфер через `msf_gif_free`.

[`msf_gif_begin`](#method-capi_a98b7ab22c3a203c)

## Практические примеры

- [Собрать GIF в памяти и прочитать его кадр](#scenario-more_systems_msf_gif_memory)

## Примеры вызовов

[`msf_gif_end`](#worked-capi_e362bf5394bf3291)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a98b7ab22c3a203c"></a>
## `msf_gif_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@MsfGifState` | Состояние кодировщика GIF для создаваемой анимации. † |
| `width` | `int` | Ширина изображения в пикселях. |
| `height` | `int` | Высота изображения в пикселях. |

**Тип результата LMX:** `int`.

```c
int msf_gif_begin ( MsfGifState * handle , int width , int height )
```

**Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

**Форма вызова [`msf_gif_begin`](../image.lm2#L72407):**

```lm2
image\msf_gif\msf_gif_begin(input_handle input_width input_height)
```

**Реализация в заголовке:** [msf_gif.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72397)

Источник: [msf_gif.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72397) · [msf_gif.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-119) · [Адаптер LMX: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72397) · [msf_gif.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-119) · [Адаптер LMX: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72397)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:119 (msf_gif: msf_gif_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-119) · [Адаптер LMX: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72397)

<a id="scenario-more_systems_msf_gif_memory"></a>
**Собрать GIF в памяти и прочитать его кадр**

Закодируем красное изображение 2 × 2 в GIF с задержкой 10 сотых секунды. Готовый буфер прочитаем через stb_image, который поддерживает локальную палитру GIF.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMsfGifMemory:
    return: int
    run:
        []uchar: pixels := [255 0 0 255 255 0 0 255 255 0 0 255 255 0 0 255]
        image\msf_gif\MsfGifState: state
        Standard\memset(@state 0 sizeof(state))
        Standard\assert(image\msf_gif\msf_gif_begin(@state 2 2))
        Standard\assert(image\msf_gif\msf_gif_frame(@state @pixels[0] 10 16 8))
        image\msf_gif\MsfGifResult: result := image\msf_gif\msf_gif_end(@state)
        Standard\assert(result\data != 0 && result\dataSize > 0)
        int: width := 0
        int: height := 0
        int: channels := 0
        @uchar: rgb := image\stb\stbi_load_from_memory(result\data result\dataSize @width @height @channels 3)
        Standard\assert(rgb != 0 && width = 2 && height = 2)
        int: i := 0
        while: i < 4
            Standard\assert(rgb[3 * i] >= 248 && rgb[3 * i + 1] <= 7 && rgb[3 * i + 2] <= 7)
            i += 1
        image\stb\stbi_image_free(rgb)
        image\msf_gif\msf_gif_free(result)
        Standard\puts("GIF memory encode: 2x2 red, delay = 10 cs")
        return: 0
```

Читатель восстанавливает красный кадр нужного размера. Освободим GIF-буфер специальной функцией msf_gif_free.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_e2465970a924a42c"></a>
## `msf_gif_begin_to_file`

TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@MsfGifState` | Состояние кодировщика GIF для создаваемой анимации. † |
| `width` | `int` | Ширина изображения анимации в пикселях. † |
| `height` | `int` | Высота изображения анимации в пикселях. † |
| `func` | `MsfGifFileWriteFunc` | Функция обратного вызова, записывающая закодированные байты GIF в выходной поток. † |
| `filePointer` | `@` | Контекст выходного потока, передаваемый функции записи. † |

**Тип результата LMX:** `int`.

```c
int msf_gif_begin_to_file ( MsfGifState * handle , int width , int height , MsfGifFileWriteFunc func , void * filePointer )
```

**Нативный результат:** `int`.

**Форма вызова [`msf_gif_begin_to_file`](../image.lm2#L72429):**

```lm2
image\msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory.

Если вы сомневаетесь в том, какой API использовать, сейчас вам следует использовать обычные (не файловые) function, описанные выше.

Для удобства подпись MsfGifFileWriteFunc соответствует fwrite, поэтому вы можете использовать файл C API следующим образом: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&ручка); fзакрыть (фп); Если вы используете собственную function записи файла, вы должны позаботиться о том, чтобы возвращать те же значения, которые возвращает fwrite(). Обратите внимание, что все три function потенциально будут записывать данные в файл.

</details>

**Реализация в заголовке:** [msf_gif.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-667) · [Адаптер LMX: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72412)

Источник: [msf_gif.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-162) · [Адаптер LMX: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72412) · [msf_gif.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72412) · [msf_gif.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72412)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:176 (msf_gif: msf_gif_begin_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72412)


<a id="method-capi_e362bf5394bf3291"></a>
## `msf_gif_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@MsfGifState` | Состояние кодировщика GIF для создаваемой анимации. † |

**Тип результата LMX:** `MsfGifResult`.

```c
MsfGifResult msf_gif_end ( MsfGifState * handle )
```

**Результат:** Блок memory, содержащий данные файла gif или NULL в случае ошибки.
Вы несете ответственность за его освобождение через `msf_gif_free()`.

**Форма вызова [`msf_gif_end`](../image.lm2#L72478):**

```lm2
image\msf_gif\msf_gif_end(input_handle)
```

<a id="worked-capi_e362bf5394bf3291"></a>
**Пример на LMX · `msf_gif_end`**

Соберём входные данные для `msf_gif_end` в одном описании метода.

```lm2
ReadMsfGifEnd:
    @image\msf_gif\MsfGifState: handle
    return: image\msf_gif\MsfGifResult
    run:
        return: image\msf_gif\msf_gif_end(handle)
```

При вызове `run` получим значение типа `MsfGifResult`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [msf_gif.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-634) · [Адаптер LMX: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72471)

Источник: [msf_gif.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72471) · [msf_gif.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-144) · [Адаптер LMX: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72471) · [msf_gif.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-144) · [Адаптер LMX: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72471)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:144 (msf_gif: msf_gif_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-144) · [Адаптер LMX: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72471)


<a id="method-capi_bfd93ef75c1c7915"></a>
## `msf_gif_end_to_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@MsfGifState` | Состояние кодировщика GIF для создаваемой анимации. † |

**Тип результата LMX:** `int`.

```c
int msf_gif_end_to_file ( MsfGifState * handle )
```

**Нативный результат:** `int`.

**Форма вызова [`msf_gif_end_to_file`](../image.lm2#L72487):**

```lm2
image\msf_gif\msf_gif_end_to_file(input_handle)
```

**Реализация в заголовке:** [msf_gif.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-684) · [Адаптер LMX: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72482)

Источник: [msf_gif.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72482) · [msf_gif.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72482)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:178 (msf_gif: msf_gif_end_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72482)


<a id="method-capi_3ceab790ef2a7849"></a>
## `msf_gif_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@MsfGifState` | Состояние кодировщика GIF для создаваемой анимации. † |
| `pixelData` | `@uint8_t` | pointer на необработанные данные framebuffer. Строки должны быть смежными в memory в format RGBA8 (или BGRA8, если вы установили `msf_gif_bgra_flag = true`). Примечание. Эта function не освобождает `pixelData`. После этого вы должны освободить его самостоятельно. |
| `centiSecondsPerFrame` | `int` | Сколько сотых секунды должен отображаться этот frame. Примечание. Указание в сантисекундах является ограничением format GIF. |
| `quality` | `int` | Этот parameter ограничивает максимальную точность цвета при квантовании. Фактическая точность цветопередачи динамически меняется в зависимости от количества цветов, используемых в frame. `quality` зажимается между 1 и 16. Рекомендуемое значение по умолчанию — 16. Уменьшение этого значения может привести к уменьшению размера GIF-файлов и немного более быстрому экспорту, но полученные GIF-файлы могут выглядеть заметно хуже при более сильном шаблоне сглаживания. |
| `pitchInBytes` | `int` | Число byte от начала одной строки пикселей до начала следующей. Если ноль, строки будут считаться смежными (что эквивалентно `width * 4`). Если отрицательно, строки будут перевернуты, таким образом перевернув изображение по вертикали. В любом случае, `pixelData` всегда должен указывать на *первую* строку в memory, а не на последнюю. |

**Тип результата LMX:** `int`.

```c
int msf_gif_frame ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )
```

**Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

**Форма вызова [`msf_gif_frame`](../image.lm2#L72457):**

```lm2
image\msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

**Реализация в заголовке:** [msf_gif.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-607) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434)

Источник: [msf_gif.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-121) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434) · [msf_gif.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-138) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434) · [msf_gif.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-138) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:138 (msf_gif: msf_gif_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-138) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434)


<a id="method-capi_9736a133ad7c4c13"></a>
## `msf_gif_frame_to_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@MsfGifState` | Состояние кодировщика GIF для создаваемой анимации. † |
| `pixelData` | `@uint8_t` | Пиксели кадра в RGBA8 либо BGRA8 при включённом флаге BGRA библиотеки. † |
| `centiSecondsPerFrame` | `int` | Время показа этого кадра в сотых долях секунды. † |
| `quality` | `int` | Запрошенное качество квантования цветов GIF. † |
| `pitchInBytes` | `int` | Расстояние в байтах между последовательными строками пикселей кадра. † |

**Тип результата LMX:** `int`.

```c
int msf_gif_frame_to_file ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )
```

**Нативный результат:** `int`.

**Форма вызова [`msf_gif_frame_to_file`](../image.lm2#L72466):**

```lm2
image\msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

**Реализация в заголовке:** [msf_gif.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-673) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434)

Источник: [msf_gif.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434) · [msf_gif.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:177 (msf_gif: msf_gif_frame_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72434)


<a id="method-capi_5cc2ad6823eafb44"></a>
## `msf_gif_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `MsfGifResult` | Структура MsfGifResult в том виде, в котором она была возвращена из `msf_gif_end()`. |

```c
void msf_gif_free ( MsfGifResult result )
```

**Нативный результат:** `void`.

**Форма вызова [`msf_gif_free`](../image.lm2#L72382):**

```lm2
image\msf_gif\msf_gif_free(input_result)
```

**Реализация в заголовке:** [msf_gif.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-659) · [Адаптер LMX: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72378)

Источник: [msf_gif.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-146) · [Адаптер LMX: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72378) · [msf_gif.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-149) · [Адаптер LMX: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72378)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:149 (msf_gif: msf_gif_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-149) · [Адаптер LMX: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72378)
