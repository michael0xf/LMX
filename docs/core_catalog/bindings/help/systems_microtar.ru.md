# systems:microtar — справка по методам

Закреплённая версия исходников: `v0.1.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `mtar_read_header`

Считаем очередной заголовок TAR из блока в 512 нулевых байтов. Для заголовка подготовим отдельное поле.

```lm2
EndOfArchive:
    archiveFile :@archive.microtar\mtar_t
    header :@archive.microtar\mtar_header_t
    return: int
    run:
        return: archive.microtar\mtar_read_header(archiveFile header)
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

**Форма вызова [`mtar_close`](../archive.lm2#L8195):**

```lm2
archive.microtar\mtar_close(input_tar)
```

**Реализация C:** [microtar.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-211)

Источник: [microtar.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-66) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_finalize`](../archive.lm2#L8200):**

```lm2
archive.microtar\mtar_finalize(input_tar)
```

**Реализация C:** [microtar.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-373)

Источник: [microtar.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-79) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_find`](../archive.lm2#L8107):**

```lm2
archive.microtar\mtar_find(input_tar input_name input_h)
```

**Реализация C:** [microtar.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-244)

Источник: [microtar.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-71) · [LMX adapter: archive.lm2:8098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8098)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_next`](../archive.lm2#L8205):**

```lm2
archive.microtar\mtar_next(input_tar)
```

**Реализация C:** [microtar.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-230)

Источник: [microtar.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-70) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_open`](../archive.lm2#L8093):**

```lm2
archive.microtar\mtar_open(input_tar input_filename input_mode)
```

**Реализация C:** [microtar.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-177)

Источник: [microtar.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-65) · [LMX adapter: archive.lm2:8085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8085)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)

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
        tar :archive.microtar\mtar_t
        header :archive.microtar\mtar_header_t
        text :[]char "milk, bread"
        restored :[12]char
        standard.memset(@restored[0] 0 12)
        standard.assert(archive.microtar\mtar_open(@tar "notes.tar" "w") = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_write_file_header(@tar "notes.txt" 11) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_write_data(@tar @text[0] 11) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_finalize(@tar) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_close(@tar) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_open(@tar "notes.tar" "r") = systems_microtar.MTAR_ESUCCESS())
        standard.assert(archive.microtar\mtar_find(@tar "notes.txt" @header) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(header\size = 11)
        standard.assert(archive.microtar\mtar_read_data(@tar @restored[0] 11) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(standard.strcmp(@restored[0] @text[0]) = 0)
        standard.assert(archive.microtar\mtar_close(@tar) = systems_microtar.MTAR_ESUCCESS())
        standard.assert(standard.remove("notes.tar") = 0)
        standard.puts("TAR: notes.txt contains 11 bytes")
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

**Форма вызова [`mtar_read_data`](../archive.lm2#L8149):**

```lm2
archive.microtar\mtar_read_data(input_tar input_ptr input_size)
```

**Реализация C:** [microtar.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-290)

Источник: [microtar.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-73) · [LMX adapter: archive.lm2:8140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8140)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_read_header`](../archive.lm2#L8173):**

```lm2
archive.microtar\mtar_read_header(input_tar input_h)
```

**Реализация C:** [microtar.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-270)

Источник: [microtar.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-72) · [LMX adapter: archive.lm2:8166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8166)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_rewind`](../archive.lm2#L8210):**

```lm2
archive.microtar\mtar_rewind(input_tar)
```

**Реализация C:** [microtar.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-223)

Источник: [microtar.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-69) · [LMX adapter: archive.lm2:8190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8190)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_seek`](../archive.lm2#L8185):**

```lm2
archive.microtar\mtar_seek(input_tar input_pos)
```

**Реализация C:** [microtar.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-216)

Источник: [microtar.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-68) · [LMX adapter: archive.lm2:8178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8178)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_strerror`](../archive.lm2#L8068):**

```lm2
archive.microtar\mtar_strerror(input_err)
```

**Реализация C:** [microtar.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-140)

Источник: [microtar.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-63) · [LMX adapter: archive.lm2:8063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8063)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_write_data`](../archive.lm2#L8135):**

```lm2
archive.microtar\mtar_write_data(input_tar input_data input_size)
```

**Реализация C:** [microtar.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-357)

Источник: [microtar.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-78) · [LMX adapter: archive.lm2:8126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8126)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_write_dir_header`](../archive.lm2#L8080):**

```lm2
archive.microtar\mtar_write_dir_header(input_tar input_name)
```

**Реализация C:** [microtar.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-345)

Источник: [microtar.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-77) · [LMX adapter: archive.lm2:8073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8073)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_write_file_header`](../archive.lm2#L8121):**

```lm2
archive.microtar\mtar_write_file_header(input_tar input_name input_size)
```

**Реализация C:** [microtar.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-332)

Источник: [microtar.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-76) · [LMX adapter: archive.lm2:8112](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8112)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)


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

**Форма вызова [`mtar_write_header`](../archive.lm2#L8161):**

```lm2
archive.microtar\mtar_write_header(input_tar input_h)
```

**Реализация C:** [microtar.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.c&lang=ru#line-323)

Источник: [microtar.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicrotar%2Fsrc%2Fmicrotar.h&lang=ru#line-75) · [LMX adapter: archive.lm2:8154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8154)

[По теме: Как archive объединяет файлы и возвращает их при extraction](../../../../html/read.html?doc=html/reading/archives.ru.md&lang=ru)
