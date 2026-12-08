# graphics:msf_gif — справка по методам

Закреплённая версия исходников: `v2.4`. Лицензия: MIT OR Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`msf_gif_begin`](../image.lm2#L73087):**

```lm2
image\msf_gif\msf_gif_begin(input_handle input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [msf_gif.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-560)

Источник: [msf_gif.h:114](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L114) · [msf_gif.h:119](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119) · [msf_gif.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L119)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_begin](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119)


<a id="method-capi_e2465970a924a42c"></a>
## `msf_gif_begin_to_file`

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

TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory. Если вы сомневаетесь в том, какой API использовать, сейчас вам следует использовать обычные (не файловые) function, описанные выше. Для удобства подпись MsfGifFileWriteFunc соответствует fwrite, поэтому вы можете использовать файл C API следующим образом: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&ручка); fзакрыть (фп); Если вы используете собственную function записи файла, вы должны позаботиться о том, чтобы возвращать те же значения, которые возвращает fwrite(). Обратите внимание, что все три function потенциально будут записывать данные в файл.

**Нативный результат:** `int`.

**Форма вызова [`msf_gif_begin_to_file`](../image.lm2#L73109):**

```lm2
image\msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [msf_gif.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-667)

Источник: [msf_gif.h:162](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L162) · [msf_gif.h:176](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176) · [msf_gif.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L176)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_begin_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176)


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

**Форма вызова [`msf_gif_end`](../image.lm2#L73158):**

```lm2
image\msf_gif\msf_gif_end(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [msf_gif.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-634)

Источник: [msf_gif.h:140](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L140) · [msf_gif.h:144](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144) · [msf_gif.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L144)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_end](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144)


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

**Форма вызова [`msf_gif_end_to_file`](../image.lm2#L73167):**

```lm2
image\msf_gif\msf_gif_end_to_file(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [msf_gif.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-684)

Источник: [msf_gif.h:178](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178) · [msf_gif.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L178)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_end_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178)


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

**Форма вызова [`msf_gif_frame`](../image.lm2#L73137):**

```lm2
image\msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [msf_gif.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-607)

Источник: [msf_gif.h:121](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L121) · [msf_gif.h:138](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138) · [msf_gif.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_frame](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138)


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

**Форма вызова [`msf_gif_frame_to_file`](../image.lm2#L73146):**

```lm2
image\msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [msf_gif.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-673)

Источник: [msf_gif.h:177](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177) · [msf_gif.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L177)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_frame_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177)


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

**Форма вызова [`msf_gif_free`](../image.lm2#L73062):**

```lm2
image\msf_gif\msf_gif_free(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [msf_gif.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-659)

Источник: [msf_gif.h:146](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L146) · [msf_gif.h:149](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_free](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)
