# graphics:msf_gif — справка по методам

Закреплённая версия исходников: `v2.4`. Лицензия: MIT OR Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_a98b7ab22c3a203c"></a>
## `msf_gif_begin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `MsfGifState *` | Параметр исходного C-объявления. |
| `width` | `int` | Ширина изображения в пикселях. |
| `height` | `int` | Высота изображения в пикселях. |

```c
int msf_gif_begin ( MsfGifState * handle , int width , int height )
```

**Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

**Форма вызова:**

```lm2
image\msf_gif\msf_gif_begin(handle := input_handle; width := input_width; height := input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [msf_gif.h:114](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L114) · [msf_gif.h:119](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119)


<a id="method-capi_e2465970a924a42c"></a>
## `msf_gif_begin_to_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `MsfGifState *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `func` | `MsfGifFileWriteFunc` | Параметр исходного C-объявления. |
| `filePointer` | `void *` | Параметр исходного C-объявления. |

```c
int msf_gif_begin_to_file ( MsfGifState * handle , int width , int height , MsfGifFileWriteFunc func , void * filePointer )
```

TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory. Если вы сомневаетесь в том, какой API использовать, сейчас вам следует использовать обычные (не файловые) function, описанные выше. Для удобства подпись MsfGifFileWriteFunc соответствует fwrite, поэтому вы можете использовать файл C API следующим образом: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&ручка); fзакрыть (фп); Если вы используете собственную function записи файла, вы должны позаботиться о том, чтобы возвращать те же значения, которые возвращает fwrite(). Обратите внимание, что все три function потенциально будут записывать данные в файл.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\msf_gif\msf_gif_begin_to_file(handle := input_handle; width := input_width; height := input_height; func := input_func; filePointer := input_filePointer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [msf_gif.h:162](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L162) · [msf_gif.h:176](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176)


<a id="method-capi_e362bf5394bf3291"></a>
## `msf_gif_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `MsfGifState *` | Параметр исходного C-объявления. |

```c
MsfGifResult msf_gif_end ( MsfGifState * handle )
```

**Результат:** Блок memory, содержащий данные файла gif или NULL в случае ошибки.
Вы несете ответственность за его освобождение через `msf_gif_free()`.

**Форма вызова:**

```lm2
image\msf_gif\msf_gif_end(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [msf_gif.h:140](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L140) · [msf_gif.h:144](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144)


<a id="method-capi_bfd93ef75c1c7915"></a>
## `msf_gif_end_to_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `MsfGifState *` | Параметр исходного C-объявления. |

```c
int msf_gif_end_to_file ( MsfGifState * handle )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\msf_gif\msf_gif_end_to_file(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [msf_gif.h:178](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ceab790ef2a7849"></a>
## `msf_gif_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `MsfGifState *` | Параметр исходного C-объявления. |
| `pixelData` | `uint8_t *` | pointer на необработанные данные framebuffer. Строки должны быть смежными в memory в format RGBA8 (или BGRA8, если вы установили `msf_gif_bgra_flag = true`). Примечание. Эта function не освобождает `pixelData`. После этого вы должны освободить его самостоятельно. |
| `centiSecondsPerFrame` | `int` | Сколько сотых секунды должен отображаться этот frame. Примечание. Указание в сантисекундах является ограничением format GIF. |
| `quality` | `int` | Этот parameter ограничивает максимальную точность цвета при квантовании. Фактическая точность цветопередачи динамически меняется в зависимости от количества цветов, используемых в frame. `quality` зажимается между 1 и 16. Рекомендуемое значение по умолчанию — 16. Уменьшение этого значения может привести к уменьшению размера GIF-файлов и немного более быстрому экспорту, но полученные GIF-файлы могут выглядеть заметно хуже при более сильном шаблоне сглаживания. |
| `pitchInBytes` | `int` | Число byte от начала одной строки пикселей до начала следующей. Если ноль, строки будут считаться смежными (что эквивалентно `width * 4`). Если отрицательно, строки будут перевернуты, таким образом перевернув изображение по вертикали. В любом случае, `pixelData` всегда должен указывать на *первую* строку в memory, а не на последнюю. |

```c
int msf_gif_frame ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )
```

**Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

**Форма вызова:**

```lm2
image\msf_gif\msf_gif_frame(handle := input_handle; pixelData := input_pixelData; centiSecondsPerFrame := input_centiSecondsPerFrame; quality := input_quality; pitchInBytes := input_pitchInBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [msf_gif.h:121](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L121) · [msf_gif.h:138](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138)


<a id="method-capi_9736a133ad7c4c13"></a>
## `msf_gif_frame_to_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `MsfGifState *` | Параметр исходного C-объявления. |
| `pixelData` | `uint8_t *` | Параметр исходного C-объявления. |
| `centiSecondsPerFrame` | `int` | Параметр исходного C-объявления. |
| `quality` | `int` | Параметр исходного C-объявления. |
| `pitchInBytes` | `int` | Параметр исходного C-объявления. |

```c
int msf_gif_frame_to_file ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
image\msf_gif\msf_gif_frame_to_file(handle := input_handle; pixelData := input_pixelData; centiSecondsPerFrame := input_centiSecondsPerFrame; quality := input_quality; pitchInBytes := input_pitchInBytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [msf_gif.h:177](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cc2ad6823eafb44"></a>
## `msf_gif_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `MsfGifResult` | Структура MsfGifResult в том виде, в котором она была возвращена из `msf_gif_end()`. |

```c
void msf_gif_free ( MsfGifResult result )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\msf_gif\msf_gif_free(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [msf_gif.h:146](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L146) · [msf_gif.h:149](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)
