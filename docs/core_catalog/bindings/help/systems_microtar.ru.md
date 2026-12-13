# systems:microtar — справка по методам

Закреплённая версия исходников: `v0.1.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `mtar_read_header`

Считаем очередной заголовок TAR из блока в 512 нулевых байтов. Для заголовка подготовим отдельное поле.

```lm2
EndOfArchive:
    @archive\microtar\mtar_t: archiveFile
    @archive\microtar\mtar_header_t: header
    return: int
    run:
        return: archive\microtar\mtar_read_header(archiveFile header)
```

Код −7 обозначает нормальный конец архива. Обрабатывать содержимое `header` как описание файла в этом случае не нужно.

[`mtar_read_header`](#method-capi_77ed8f2eca2347c3)

## Практические примеры

- [Записать именованный файл в TAR и найти его](#scenario-more_systems_tar_member)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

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

**Форма вызова [`mtar_close`](../archive.lm2#L8269):**

```lm2
archive\microtar\mtar_close(input_tar)
```

**Реализация C:** [microtar.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-211)

Источник: [microtar.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-66) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:66 (microtar: mtar_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-66) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)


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

**Форма вызова [`mtar_finalize`](../archive.lm2#L8274):**

```lm2
archive\microtar\mtar_finalize(input_tar)
```

**Реализация C:** [microtar.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-373)

Источник: [microtar.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:79 (microtar: mtar_finalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)


<a id="method-capi_11a12f4594220cea"></a>
## `mtar_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `name` | `const: @char` | Имя записи архива для поиска. † |
| `h` | `@mtar_header_t` | Принимает имя, тип, права доступа и размер данных найденной либо текущей записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_find ( mtar_t * tar , const char * name , mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_find`](../archive.lm2#L8161):**

```lm2
archive\microtar\mtar_find(input_tar input_name input_h)
```

**Реализация C:** [microtar.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-244)

Источник: [microtar.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8152)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:71 (microtar: mtar_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8152)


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

**Форма вызова [`mtar_next`](../archive.lm2#L8279):**

```lm2
archive\microtar\mtar_next(input_tar)
```

**Реализация C:** [microtar.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-230)

Источник: [microtar.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-70) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:70 (microtar: mtar_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-70) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)


<a id="method-capi_0ee291788cf66b28"></a>
## `mtar_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mode` | `const: @char` | Режим открытия файла, выбирающий чтение, запись либо дополнение архива. † |

**Тип результата LMX:** `int`.

```c
int mtar_open ( mtar_t * tar , const char * filename , const char * mode )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_open`](../archive.lm2#L8147):**

```lm2
archive\microtar\mtar_open(input_tar input_filename input_mode)
```

**Реализация C:** [microtar.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-177)

Источник: [microtar.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-65) · [Адаптер LMX: archive.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8138)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:65 (microtar: mtar_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-65) · [Адаптер LMX: archive.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8138)

<a id="scenario-more_systems_tar_member"></a>
**Записать именованный файл в TAR и найти его**

Создадим TAR с файлом notes.txt и строкой «milk, bread». Завершение архива записывает конечные пустые блоки формата.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_microtar.lm2"

MoreSystemsTarMember:
    return: int
    run:
        archive\microtar\mtar_t: tar
        archive\microtar\mtar_header_t: header
        []char: text := "milk, bread"
        [12]char: restored
        Standard\memset(@restored[0] 0 12)
        Standard\assert(archive\microtar\mtar_open(@tar "notes.tar" "w") = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(archive\microtar\mtar_write_file_header(@tar "notes.txt" 11) = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(archive\microtar\mtar_write_data(@tar @text[0] 11) = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(archive\microtar\mtar_finalize(@tar) = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(archive\microtar\mtar_close(@tar) = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(archive\microtar\mtar_open(@tar "notes.tar" "r") = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(archive\microtar\mtar_find(@tar "notes.txt" @header) = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(header\size = 11)
        Standard\assert(archive\microtar\mtar_read_data(@tar @restored[0] 11) = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(Standard\strcmp(@restored[0] @text[0]) = 0)
        Standard\assert(archive\microtar\mtar_close(@tar) = MicrotarNative\MTAR_ESUCCESS())
        Standard\assert(Standard\remove("notes.tar") = 0)
        Standard\puts("TAR: notes.txt contains 11 bytes")
        return: 0
```

Поиск по имени возвращает правильную длину; чтение восстанавливает все 11 байтов. Закроем архив и удалим временный файл.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tar_member.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`mtar_read_data`](../archive.lm2#L8203):**

```lm2
archive\microtar\mtar_read_data(input_tar input_ptr input_size)
```

**Реализация C:** [microtar.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-290)

Источник: [microtar.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8194)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:73 (microtar: mtar_read_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8194)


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

**Форма вызова [`mtar_read_header`](../archive.lm2#L8227):**

```lm2
archive\microtar\mtar_read_header(input_tar input_h)
```

**Реализация C:** [microtar.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-270)

Источник: [microtar.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:8220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8220)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:72 (microtar: mtar_read_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:8220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8220)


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

**Форма вызова [`mtar_rewind`](../archive.lm2#L8284):**

```lm2
archive\microtar\mtar_rewind(input_tar)
```

**Реализация C:** [microtar.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-223)

Источник: [microtar.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:69 (microtar: mtar_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:8264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8264)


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

**Форма вызова [`mtar_seek`](../archive.lm2#L8239):**

```lm2
archive\microtar\mtar_seek(input_tar input_pos)
```

**Реализация C:** [microtar.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-216)

Источник: [microtar.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-68) · [Адаптер LMX: archive.lm2:8232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8232)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:68 (microtar: mtar_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-68) · [Адаптер LMX: archive.lm2:8232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8232)


<a id="method-capi_e87b93434283606d"></a>
## `mtar_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код ошибки Microtar, для которого запрашивается читаемое сообщение. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mtar_strerror ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mtar_strerror`](../archive.lm2#L8121):**

```lm2
archive\microtar\mtar_strerror(input_err)
```

**Реализация C:** [microtar.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-140)

Источник: [microtar.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-63) · [Адаптер LMX: archive.lm2:8116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:63 (microtar: mtar_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-63) · [Адаптер LMX: archive.lm2:8116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8116)


<a id="method-capi_a77791e16179c5fb"></a>
## `mtar_write_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `data` | `const: @` | Байты содержимого записи для добавления в архив. † |
| `size` | `uint` | Число записываемых байтов содержимого записи. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_data ( mtar_t * tar , const void * data , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_data`](../archive.lm2#L8189):**

```lm2
archive\microtar\mtar_write_data(input_tar input_data input_size)
```

**Реализация C:** [microtar.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-357)

Источник: [microtar.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-78) · [Адаптер LMX: archive.lm2:8180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8180)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:78 (microtar: mtar_write_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-78) · [Адаптер LMX: archive.lm2:8180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8180)


<a id="method-capi_5d1c70396ff66794"></a>
## `mtar_write_dir_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `name` | `const: @char` | Имя пути, сохраняемое для новой записи каталога либо файла. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_dir_header ( mtar_t * tar , const char * name )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_dir_header`](../archive.lm2#L8133):**

```lm2
archive\microtar\mtar_write_dir_header(input_tar input_name)
```

**Реализация C:** [microtar.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-345)

Источник: [microtar.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-77) · [Адаптер LMX: archive.lm2:8126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8126)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:77 (microtar: mtar_write_dir_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-77) · [Адаптер LMX: archive.lm2:8126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8126)


<a id="method-capi_b20585f4eb9815a5"></a>
## `mtar_write_file_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `name` | `const: @char` | Имя пути, сохраняемое для новой записи каталога либо файла. † |
| `size` | `uint` | Размер содержимого файла в байтах, объявляемый заголовком записи архива. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_file_header ( mtar_t * tar , const char * name , unsigned size )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_file_header`](../archive.lm2#L8175):**

```lm2
archive\microtar\mtar_write_file_header(input_tar input_name input_size)
```

**Реализация C:** [microtar.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-332)

Источник: [microtar.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-76) · [Адаптер LMX: archive.lm2:8166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8166)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:76 (microtar: mtar_write_file_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-76) · [Адаптер LMX: archive.lm2:8166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8166)


<a id="method-capi_6d312216e6c118e2"></a>
## `mtar_write_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tar` | `@mtar_t` | Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи. † |
| `h` | `const: @mtar_header_t` | Метаданные записи для кодирования, включая имя, тип, права доступа и размер содержимого. † |

**Тип результата LMX:** `int`.

```c
int mtar_write_header ( mtar_t * tar , const mtar_header_t * h )
```

**Нативный результат:** `int`.

**Форма вызова [`mtar_write_header`](../archive.lm2#L8215):**

```lm2
archive\microtar\mtar_write_header(input_tar input_h)
```

**Реализация C:** [microtar.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-323)

Источник: [microtar.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-75) · [Адаптер LMX: archive.lm2:8208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8208)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Tar](https://ru.wikipedia.org/wiki/Tar) · [Исходник C: microtar.h:75 (microtar: mtar_write_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-75) · [Адаптер LMX: archive.lm2:8208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8208)
