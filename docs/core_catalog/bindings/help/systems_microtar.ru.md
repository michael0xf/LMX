# systems:microtar — справка по методам

Закреплённая версия исходников: `v0.1.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_cca171f37c2023c0"></a>
## `mtar_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_close ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_close`](../archive.lm2#L8329):**

```lm2
archive\microtar\mtar_close(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-211)

Источник: [microtar.h:66](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_close](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L66)


<a id="method-capi_111876a16fbcacac"></a>
## `mtar_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_finalize ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_finalize`](../archive.lm2#L8334):**

```lm2
archive\microtar\mtar_finalize(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-373)

Источник: [microtar.h:79](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_finalize](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L79)


<a id="method-capi_11a12f4594220cea"></a>
## `mtar_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `name` | `const_char_ptr` | Имя записи архива для поиска. † |
| `h` | `@mtar_header_t` | Принимает имя, тип, права доступа и размер данных найденной либо текущей записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_find`](../archive.lm2#L8221):**

```lm2
archive\microtar\mtar_find(input_tar input_name input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-244)

Источник: [microtar.h:71](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_find](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L71)


<a id="method-capi_d1ae9b003cb45e02"></a>
## `mtar_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_next ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_next`](../archive.lm2#L8339):**

```lm2
archive\microtar\mtar_next(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-230)

Источник: [microtar.h:70](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_next](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L70)


<a id="method-capi_0ee291788cf66b28"></a>
## `mtar_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mode` | `const_char_ptr` | Режим открытия файла, выбирающий чтение, запись либо дополнение архива. † |

**Тип результата LMX:** `int`.

```c
int mtar_open ( mtar_t * tar , const char * filename , const char * mode )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_open`](../archive.lm2#L8207):**

```lm2
archive\microtar\mtar_open(input_tar input_filename input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-177)

Источник: [microtar.h:65](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_open](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L65)


<a id="method-capi_423c7d59fa1ed388"></a>
## `mtar_read_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `ptr` | `@` | Целевой буфер для байтов текущей записи архива. † |
| `size` | `uint` | Число байтов данных текущей записи, запрашиваемых для чтения. † |

**Тип результата LMX:** `int`.

```c
int mtar_read_data ( mtar_t * tar , void * ptr , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_read_data`](../archive.lm2#L8263):**

```lm2
archive\microtar\mtar_read_data(input_tar input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-290)

Источник: [microtar.h:73](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_read_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L73)


<a id="method-capi_77ed8f2eca2347c3"></a>
## `mtar_read_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `h` | `@mtar_header_t` | Принимает имя, тип, права доступа и размер данных найденной либо текущей записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_read_header ( mtar_t * tar , mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_read_header`](../archive.lm2#L8287):**

```lm2
archive\microtar\mtar_read_header(input_tar input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-270)

Источник: [microtar.h:72](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_read_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L72)


<a id="method-capi_06b4c6c00e0ad7a1"></a>
## `mtar_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_rewind ( mtar_t * tar )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_rewind`](../archive.lm2#L8344):**

```lm2
archive\microtar\mtar_rewind(input_tar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-223)

Источник: [microtar.h:69](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_rewind](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L69)


<a id="method-capi_a978d58cd6b21922"></a>
## `mtar_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `pos` | `uint` | Абсолютное байтовое смещение в исходном потоке архива. † |

**Тип результата LMX:** `int`.

```c
int mtar_seek ( mtar_t * tar , unsigned pos )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_seek`](../archive.lm2#L8299):**

```lm2
archive\microtar\mtar_seek(input_tar input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-216)

Источник: [microtar.h:68](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_seek](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L68)


<a id="method-capi_e87b93434283606d"></a>
## `mtar_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код ошибки Microtar, для которого запрашивается читаемое сообщение. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mtar_strerror ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mtar_strerror`](../archive.lm2#L8181):**

```lm2
archive\microtar\mtar_strerror(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-140)

Источник: [microtar.h:63](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_strerror](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L63)


<a id="method-capi_a77791e16179c5fb"></a>
## `mtar_write_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `data` | `const_void_ptr` | Байты содержимого записи для добавления в архив. † |
| `size` | `uint` | Число записываемых байтов содержимого записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_data`](../archive.lm2#L8249):**

```lm2
archive\microtar\mtar_write_data(input_tar input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-357)

Источник: [microtar.h:78](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_data](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L78)


<a id="method-capi_5d1c70396ff66794"></a>
## `mtar_write_dir_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `name` | `const_char_ptr` | Имя пути, сохраняемое для новой записи каталога либо файла. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_dir_header ( mtar_t * tar , const char * name )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_dir_header`](../archive.lm2#L8193):**

```lm2
archive\microtar\mtar_write_dir_header(input_tar input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-345)

Источник: [microtar.h:77](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_dir_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L77)


<a id="method-capi_b20585f4eb9815a5"></a>
## `mtar_write_file_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `name` | `const_char_ptr` | Имя пути, сохраняемое для новой записи каталога либо файла. † |
| `size` | `uint` | Размер содержимого файла в байтах, объявляемый заголовком записи архива. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_file_header`](../archive.lm2#L8235):**

```lm2
archive\microtar\mtar_write_file_header(input_tar input_name input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-332)

Источник: [microtar.h:76](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_file_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L76)


<a id="method-capi_6d312216e6c118e2"></a>
## `mtar_write_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `h` | `@const_mtar_header_t` | Метаданные записи для кодирования, включая имя, тип, права доступа и размер содержимого. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_header`](../archive.lm2#L8275):**

```lm2
archive\microtar\mtar_write_header(input_tar input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [microtar.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-323)

Источник: [microtar.h:75](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Репозиторий: microtar: mtar_write_header](https://github.com/rxi/microtar/blob/956791770defa4d06696b30db276e88a09ad3538/src/microtar.h#L75)
