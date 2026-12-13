# xlsxio:minizip — справка по методам

Закреплённая версия исходников: `classic MiniZip 1.1 Zip64 as shipped in zlib 1.4`. Лицензия: Zlib AND Info-ZIP.

<a id="example"></a>
## Пример на LMX · `unzStringFileNameCompare`

Передадим две строки C с именами `Report.xml` и `report.XML`. Выберем режим 2, чтобы не учитывать регистр букв.

```lm2
SameEntryName:
    const: @char: first
    const: @char: second
    return: int
    run:
        int:
            mode := 2
            order := archive\minizip\unzStringFileNameCompare(first second mode)
        return: order = 0
```

Функция сравнения вернёт 0. Метод распознаёт имена как совпадающие независимо от настроек платформы.

[`unzStringFileNameCompare`](#method-capi_7663e78276659375)

## Практические примеры

- [Записать ZIP через классический MiniZip](#scenario-more_data_minizip_entry)

## Примеры вызовов

[`unzClose`](#worked-capi_e62997b436c6391e)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_543c76eec78cad8d"></a>
## `call_zopen64`

#define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pfilefunc` | `const: @zlib_filefunc64_32_def` | Таблица файловых функций ввода-вывода, объединяющая 32- и 64-битные open, seek, tell и их непрозрачный контекст. † |
| `filename` | `const: @` | Имя файла, передаваемое выбранной функции открытия без изменений; представление определяется реализацией ввода-вывода. † |
| `mode` | `int` | Маска ZLIB_FILEFUNC_MODE, выбирающая чтение или запись и открытие существующего либо создание файла. † |

**Тип результата LMX:** `voidpf`.

```c
voidpf call_zopen64 ( const zlib_filefunc64_32_def * pfilefunc , const void * filename , int mode )
```

**Нативный результат:** `voidpf`.

**Форма вызова [`call_zopen64`](../archive.lm2#L11189):**

```lm2
archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В Дарвине и, возможно, в других вариантах BSD off_t представляет собой битовое значение 64, поэтому нет необходимости в специальных битовых function 64.

</details>

**Реализация C:** [ioapi.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-31)

Источник: [ioapi.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-18) · [ioapi.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-165) · [Адаптер LMX: archive.lm2:11176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11176) · [ioapi.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:11176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_ec8ac7575e83e714"></a>
## `call_zseek64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pfilefunc` | `const: @zlib_filefunc64_32_def` | Таблица файловых функций ввода-вывода, объединяющая 32- и 64-битные open, seek, tell и их непрозрачный контекст. † |
| `filestream` | `voidpf` | Дескриптор потока, возвращённый настроенной функцией открытия. † |
| `offset` | `ZPOS64_T` | Смещение в байтах, передаваемое функции позиционирования относительно origin. † |
| `origin` | `int` | Начало отсчёта позиции: начало, текущая позиция или конец согласно константам ZLIB_FILEFUNC_SEEK. † |

**Тип результата LMX:** `long`.

```c
long call_zseek64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream , ZPOS64_T offset , int origin )
```

**Нативный результат:** `long`.

**Форма вызова [`call_zseek64`](../archive.lm2#L11219):**

```lm2
archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
```

**Реализация C:** [ioapi.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-40)

Источник: [ioapi.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-170) · [Адаптер LMX: archive.lm2:11207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1b1f2f90001348d1"></a>
## `call_ztell64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pfilefunc` | `const: @zlib_filefunc64_32_def` | Таблица файловых функций ввода-вывода, объединяющая 32- и 64-битные open, seek, tell и их непрозрачный контекст. † |
| `filestream` | `voidpf` | Дескриптор потока, возвращённый настроенной функцией открытия. † |

**Тип результата LMX:** `ZPOS64_T`.

```c
ZPOS64_T call_ztell64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream )
```

**Нативный результат:** `ZPOS64_T`.

**Форма вызова [`call_ztell64`](../archive.lm2#L11202):**

```lm2
archive\minizip\call_ztell64(input_pfilefunc input_filestream)
```

**Реализация C:** [ioapi.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-53)

Источник: [ioapi.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-171) · [Адаптер LMX: archive.lm2:11194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11194)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_f85d4a1843b7361c"></a>
## `fill_fopen64_filefunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Выходная таблица функций, заполняемая стандартными операциями над C FILE. † |

```c
void fill_fopen64_filefunc ( zlib_filefunc64_def * pzlib_filefunc_def )
```

**Нативный результат:** `void`.

**Форма вызова [`fill_fopen64_filefunc`](../archive.lm2#L11852):**

```lm2
archive\minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
```

**Реализация C:** [ioapi.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-222)

Источник: [ioapi.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-149) · [Адаптер LMX: archive.lm2:11847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11847)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_36a8aa57a3417ebf"></a>
## `fill_fopen_filefunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Выходная таблица функций, заполняемая стандартными операциями над C FILE. † |

```c
void fill_fopen_filefunc ( zlib_filefunc_def * pzlib_filefunc_def )
```

**Нативный результат:** `void`.

**Форма вызова [`fill_fopen_filefunc`](../archive.lm2#L11862):**

```lm2
archive\minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
```

**Реализация C:** [ioapi.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-211)

Источник: [ioapi.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-150) · [Адаптер LMX: archive.lm2:11857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11857)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_9bd14a0bfea4b759"></a>
## `fill_zlib_filefunc64_32_def_from_filefunc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_filefunc64_32` | `@zlib_filefunc64_32_def` | Выходная таблица функций смешанной разрядности, инициализируемая 32-битным интерфейсом. † |
| `p_filefunc32` | `const: @zlib_filefunc_def` | Входные 32-битные функции файлового ввода-вывода для адаптации. † |

```c
void fill_zlib_filefunc64_32_def_from_filefunc32 ( zlib_filefunc64_32_def * p_filefunc64_32 , const zlib_filefunc_def * p_filefunc32 )
```

**Нативный результат:** `void`.

**Форма вызова [`fill_zlib_filefunc64_32_def_from_filefunc32`](../archive.lm2#L11231):**

```lm2
archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
```

**Реализация C:** [ioapi.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-66)

Источник: [ioapi.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-173) · [Адаптер LMX: archive.lm2:11224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11224)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e62997b436c6391e"></a>
## `unzClose`

Откройте Zip-файл, например unz64Open, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzClose ( unzFile file )
```

**Нативный результат:** `int`.

**Форма вызова [`unzClose`](../archive.lm2#L11943):**

```lm2
archive\minizip\unzClose(input_file)
```

<a id="worked-capi_e62997b436c6391e"></a>
**Пример на LMX · `unzClose`**

Сверим ответ `unzClose` с контрольным значением `expected` того же типа.

```lm2
int: observed := archive\minizip\unzClose(file), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

Закройте ZipFile, открытый с помощью unzOpen.
Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose.
верните UNZ_OK, если проблем нет.

</details>

**Реализация C:** [unzip.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-668)

Источник: [unzip.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-663) · [unzip.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-194) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936) · [unzip.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-199) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_060bf366faa7d41b"></a>
## `unzCloseCurrentFile`

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzCloseCurrentFile ( unzFile file )
```

**Нативный результат:** `int`.

**Форма вызова [`unzCloseCurrentFile`](../archive.lm2#L11951):**

```lm2
archive\minizip\unzCloseCurrentFile(input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

</details>

**Реализация C:** [unzip.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1867)

Источник: [unzip.c:1863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1863) · [unzip.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936) · [unzip.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_658d1495b170d3e4"></a>
## `unzGetCurrentFileInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pfile_info` | `@unz_file_info` | Необязательные выходные сведения о текущем члене архива: метод, размеры, CRC, время и атрибуты. † |
| `szFileName` | `@char` | Выходной буфер имени текущего члена архива. † |
| `fileNameBufferSize` | `uLong` | Вместимость выходного буфера имени члена архива в байтах. † |
| `extraField` | `@` | Выходной буфер дополнительного поля члена архива из центрального каталога. † |
| `extraFieldBufferSize` | `uLong` | Вместимость выходного буфера дополнительного поля центрального каталога в байтах. † |
| `szComment` | `@char` | Выходной буфер комментария текущего члена архива. † |
| `commentBufferSize` | `uLong` | Вместимость выходного буфера комментария члена архива в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetCurrentFileInfo ( unzFile file , unz_file_info * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetCurrentFileInfo`](../archive.lm2#L11408):**

```lm2
archive\minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

**Реализация C:** [unzip.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1019)

Источник: [unzip.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-298) · [Адаптер LMX: archive.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11388)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e4570cbb5862b97d"></a>
## `unzGetCurrentFileInfo64`

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pfile_info` | `@unz_file_info64` | Необязательные выходные сведения о текущем члене архива: метод, размеры, CRC, время и атрибуты. † |
| `szFileName` | `@char` | Выходной буфер имени текущего члена архива. † |
| `fileNameBufferSize` | `uLong` | Вместимость выходного буфера имени члена архива в байтах. † |
| `extraField` | `@` | Выходной буфер дополнительного поля члена архива из центрального каталога. † |
| `extraFieldBufferSize` | `uLong` | Вместимость выходного буфера дополнительного поля центрального каталога в байтах. † |
| `szComment` | `@char` | Выходной буфер комментария текущего члена архива. † |
| `commentBufferSize` | `uLong` | Вместимость выходного буфера комментария члена архива в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetCurrentFileInfo64 ( unzFile file , unz_file_info64 * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetCurrentFileInfo64`](../archive.lm2#L11383):**

```lm2
archive\minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

**Реализация C:** [unzip.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1008)

Источник: [unzip.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1003) · [unzip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:11361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11361)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_fa8be89d24bf47e5"></a>
## `unzGetCurrentFileZStreamPos64`

Дополнение для GDAL : START

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetCurrentFileZStreamPos64 ( unzFile file )
```

**Нативный результат:** `ZPOS64_T`.

**Форма вызова [`unzGetCurrentFileZStreamPos64`](../archive.lm2#L11921):**

```lm2
archive\minizip\unzGetCurrentFileZStreamPos64(input_file)
```

**Реализация C:** [unzip.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1524)

Источник: [unzip.c:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1522) · [unzip.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-325) · [Адаптер LMX: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11915) · [unzip.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-327) · [Адаптер LMX: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11915)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_33db17ed768f4f15"></a>
## `unzGetFilePos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `file_pos` | `@unz_file_pos` | Получает текущую позицию центрального каталога и номер члена архива для последующего восстановления. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetFilePos`](../archive.lm2#L11421):**

```lm2
archive\minizip\unzGetFilePos(input_file input_file_pos)
```

**Реализация C:** [unzip.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1201)

Источник: [unzip.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-265) · [Адаптер LMX: archive.lm2:11413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11413)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_96ab2e37489b222f"></a>
## `unzGetFilePos64`

typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset в файле ZPOS64_T num_of_file; // # файла } unz_file_pos;

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `file_pos` | `@unz64_file_pos` | Получает текущую позицию центрального каталога и номер члена архива для последующего восстановления. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetFilePos64 ( unzFile file , unz64_file_pos * file_pos )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetFilePos64`](../archive.lm2#L11356):**

```lm2
archive\minizip\unzGetFilePos64(input_file input_file_pos)
```

**Реализация C:** [unzip.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1186)

Источник: [unzip.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1178) · [unzip.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-279) · [Адаптер LMX: archive.lm2:11346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11346)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e1c12f37dd13b9a3"></a>
## `unzGetGlobalComment`

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `szComment` | `@char` | Выходной буфер общего комментария архива. † |
| `uSizeBuf` | `uLong` | Вместимость выходного буфера комментария архива в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetGlobalComment ( unzFile file , char * szComment , uLong uSizeBuf )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetGlobalComment`](../archive.lm2#L11292):**

```lm2
archive\minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите глобальную string комментария ZipFile в buffer szComment.
uSizeBuf — размер buffer szComment.
вернуть количество скопированных byte или error code <0

</details>

**Реализация C:** [unzip.c:1913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1913)

Источник: [unzip.c:1908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1908) · [unzip.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-211) · [Адаптер LMX: archive.lm2:11281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11281) · [unzip.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-217) · [Адаптер LMX: archive.lm2:11281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11281)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6d41243e73d8c91"></a>
## `unzGetGlobalInfo`

Закройте ZipFile, открытый с помощью unzOpen. Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose. верните UNZ_OK, если проблем нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pglobal_info` | `@unz_global_info` | Получает число членов архива и длину общего комментария. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo ( unzFile file , unz_global_info * pglobal_info )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetGlobalInfo`](../archive.lm2#L11442):**

```lm2
archive\minizip\unzGetGlobalInfo(input_file input_pglobal_info)
```

**Реализация C:** [unzip.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-696)

Источник: [unzip.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-200) · [Адаптер LMX: archive.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11432) · [unzip.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-206) · [Адаптер LMX: archive.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11432)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_466001e5c810b993"></a>
## `unzGetGlobalInfo64`

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pglobal_info` | `@unz_global_info64` | Получает число членов архива и длину общего комментария. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo64 ( unzFile file , unz_global_info64 * pglobal_info )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetGlobalInfo64`](../archive.lm2#L11456):**

```lm2
archive\minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
```

**Реализация C:** [unzip.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-687)

Источник: [unzip.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-683) · [unzip.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-209) · [Адаптер LMX: archive.lm2:11447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11447)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_0b2b96eeee1a3952"></a>
## `unzGetLocalExtrafield`

вернуть 1, если был достигнут конец файла, 0 в другом месте

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `buf` | `voidp` | Выходной буфер дополнительного поля локального заголовка; NULL запрашивает размер без копирования. † |
| `len` | `uint` | Вместимость выходного буфера локального дополнительного поля в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetLocalExtrafield ( unzFile file , voidp buf , unsigned len )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGetLocalExtrafield`](../archive.lm2#L11483):**

```lm2
archive\minizip\unzGetLocalExtrafield(input_file input_buf input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Прочитать дополнительное field из текущего файла (открытого unzOpenCurrentFile). Это версия дополнительного field с локальным заголовком (иногда в версии с локальным заголовком содержится больше информации, чем в центральном заголовке).

если buf==NULL, он возвращает размер локального дополнительного field, которое можно прочитать

если buf!=NULL, len — размер buffer, дополнительный заголовок копируется в buf.
return value — это количество byte, скопированных в buf, или (если <0) error code.

</details>

**Реализация C:** [unzip.c:1820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1820)

Источник: [unzip.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1808) · [unzip.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-407) · [Адаптер LMX: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11473) · [unzip.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-411) · [Адаптер LMX: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11473)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_f620c092b8f55548"></a>
## `unzGetOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `uLong`.

```c
extern uLong ZEXPORT unzGetOffset ( unzFile file )
```

**Нативный результат:** `uLong`.

**Форма вызова [`unzGetOffset`](../archive.lm2#L11985):**

```lm2
archive\minizip\unzGetOffset(input_file)
```

**Реализация C:** [unzip.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1954)

Источник: [unzip.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-431) · [Адаптер LMX: archive.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11980)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_696813c9ed34092e"></a>
## `unzGetOffset64`

Получить текущее offset файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetOffset64 ( unzFile file )
```

**Нативный результат:** `ZPOS64_T`.

**Форма вызова [`unzGetOffset64`](../archive.lm2#L11927):**

```lm2
archive\minizip\unzGetOffset64(input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Дополнения RX '2004

</details>

**Реализация C:** [unzip.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1940)

Источник: [unzip.c:1939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1939) · [unzip.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-429) · [Адаптер LMX: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11915) · [unzip.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-430) · [Адаптер LMX: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11915)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_0032e1989976e501"></a>
## `unzGoToFilePos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `file_pos` | `@unz_file_pos` | Ранее сохранённые позиция центрального каталога и номер члена архива для восстановления. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGoToFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGoToFilePos`](../archive.lm2#L11427):**

```lm2
archive\minizip\unzGoToFilePos(input_file input_file_pos)
```

**Реализация C:** [unzip.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1233)

Источник: [unzip.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:11413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11413)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_84bd2d59413cb3ba"></a>
## `unzGoToFilePos64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `file_pos` | `const: @unz64_file_pos` | Ранее сохранённые позиция центрального каталога и номер члена архива для восстановления. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGoToFilePos64 ( unzFile file , const unz64_file_pos * file_pos )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGoToFilePos64`](../archive.lm2#L11304):**

```lm2
archive\minizip\unzGoToFilePos64(input_file input_file_pos)
```

**Реализация C:** [unzip.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1212)

Источник: [unzip.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-283) · [Адаптер LMX: archive.lm2:11297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11297)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_d0f4c7de13fd12e0"></a>
## `unzGoToFirstFile`

Пакет распаковки позволяет просматривать каталог zip-файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGoToFirstFile ( unzFile file )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGoToFirstFile`](../archive.lm2#L11957):**

```lm2
archive\minizip\unzGoToFirstFile(input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите текущий файл zip-файла в качестве первого файла.
верните UNZ_OK, если проблем нет.

</details>

**Реализация C:** [unzip.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1060)

Источник: [unzip.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1056) · [unzip.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-228) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936) · [unzip.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-230) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_a7d25b7166257f0e"></a>
## `unzGoToNextFile`

Установите текущий файл zip-файла в качестве первого файла. верните UNZ_OK, если проблем нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGoToNextFile ( unzFile file )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGoToNextFile`](../archive.lm2#L11963):**

```lm2
archive\minizip\unzGoToNextFile(input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите текущий файл zip-файла на следующий файл.
верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

</details>

**Реализация C:** [unzip.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1080)

Источник: [unzip.c:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1075) · [unzip.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-231) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936) · [unzip.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-236) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_66e0e9bcdded63f0"></a>
## `unzLocateFile`

Установите текущий файл zip-файла на следующий файл. верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `szFileName` | `const: @char` | Имя члена архива для поиска в центральном каталоге, а не путь файловой системы. † |
| `iCaseSensitivity` | `int` | Режим сравнения имён: 1 учитывает регистр, 2 игнорирует, 0 использует правило платформы. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzLocateFile ( unzFile file , const char * szFileName , int iCaseSensitivity )
```

**Результат:** UNZ_OK, если файл найден. Он становится текущим файлом.
UNZ_END_OF_LIST_OF_FILE, если файл не найден

**Форма вызова [`unzLocateFile`](../archive.lm2#L11276):**

```lm2
archive\minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Попробуйте найти файл szFileName в zip-файле.
Значение iCaseSensitivity см. в unzStringFileNameCompare.

</details>

**Реализация C:** [unzip.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1112)

Источник: [unzip.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1104) · [unzip.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-237) · [Адаптер LMX: archive.lm2:11262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11262) · [unzip.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-243) · [Адаптер LMX: archive.lm2:11262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11262)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7ffb05db4a74ddd6"></a>
## `unzOpen`

Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen ( const char * path )
```

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen`](../archive.lm2#L10994):**

```lm2
archive\minizip\unzOpen(input_path)
```

**Реализация C:** [unzip.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-655)

Источник: [unzip.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-157) · [Адаптер LMX: archive.lm2:10986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10986) · [unzip.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-167) · [Адаптер LMX: archive.lm2:10986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10986)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_26f05af6945b412b"></a>
## `unzOpen2`

Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2 ( const char * path , zlib_filefunc_def * pzlib_filefunc_def )
```

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen2`](../archive.lm2#L11087):**

```lm2
archive\minizip\unzOpen2(input_path input_pzlib_filefunc_def)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip". Если zip-файл не может быть открыт (файл не существует или недействителен), return value является NULL. В противном случае return value является handle unzFile, который можно использовать с другой function этот пакет распаковки "64" принимает константный pointer void*, поскольку путь — это просто значение, передаваемое callback open64_file_func. В Windows, если UNICODE определен с использованием fill_fopen64_filefunc, путь представляет собой pointer на широкую string в Юникоде (LPCTSTR). LPCWSTR), поэтому const char* не описывает реальность

</details>

**Реализация C:** [unzip.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-628)

Источник: [unzip.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:11077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11077) · [unzip.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-185) · [Адаптер LMX: archive.lm2:11077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11077)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_0cef6383b6d85974"></a>
## `unzOpen2_64`

Откройте zip-файл, например unzOpen, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2_64 ( const void * path , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen2_64`](../archive.lm2#L11156):**

```lm2
archive\minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
```

**Реализация C:** [unzip.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-640)

Источник: [unzip.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-187) · [Адаптер LMX: archive.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11146) · [unzip.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-192) · [Адаптер LMX: archive.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_df6cfdd7f86c6f30"></a>
## `unzOpen64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen64 ( const void * path )
```

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen64`](../archive.lm2#L11005):**

```lm2
archive\minizip\unzOpen64(input_path)
```

**Реализация C:** [unzip.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-659)

Источник: [unzip.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-168) · [Адаптер LMX: archive.lm2:10999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10999)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_92019bb2d44087d9"></a>
## `unzOpenCurrentFile`

для чтения содержимого текущего zip-файла вы можете открыть его, прочитать из него данные и закрыть (вы можете закрыть его перед чтением всего файла)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile ( unzFile file )
```

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFile`](../archive.lm2#L11970):**

```lm2
archive\minizip\unzOpenCurrentFile(input_file)
```

**Реализация C:** [unzip.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1510)

Источник: [unzip.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-333) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936) · [unzip.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-337) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_4bb39c54ace803a6"></a>
## `unzOpenCurrentFile2`

Открыть для чтения данных текущий файл в zip-архиве. пароль — это зашифрованный пароль. Если ошибок нет, return value — UNZ_OK.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `method` | `@int` | Получает записанный метод сжатия текущего члена архива. † |
| `level` | `@int` | Необязательный результат уровня сжатия, определяемого по флагам члена архива. † |
| `raw` | `int` | Ненулевое значение включает чтение сжатых байтов члена архива без распаковки. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile2 ( unzFile file , int * method , int * level , int raw )
```

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFile2`](../archive.lm2#L11321):**

```lm2
archive\minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
```

**Реализация C:** [unzip.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1518)

Источник: [unzip.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-345) · [Адаптер LMX: archive.lm2:11309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11309) · [unzip.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:11309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11309)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_783ed20d27140428"></a>
## `unzOpenCurrentFile3`

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `method` | `@int` | Получает записанный метод сжатия текущего члена архива. † |
| `level` | `@int` | Необязательный результат уровня сжатия, определяемого по флагам члена архива. † |
| `raw` | `int` | Ненулевое значение включает чтение сжатых байтов члена архива без распаковки. † |
| `password` | `const: @char` | Пароль для аутентификации или выработки ключа. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile3 ( unzFile file , int * method , int * level , int raw , const char * password )
```

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFile3`](../archive.lm2#L11341):**

```lm2
archive\minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
```

<details>
<summary>Подробности из документации библиотеки</summary>

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия.

Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

Открыть для чтения данных текущий файл в zip-архиве.
Если ошибок нет и файл открыт, return value — UNZ_OK.

</details>

**Реализация C:** [unzip.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1340)

Источник: [unzip.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1336) · [unzip.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-355) · [Адаптер LMX: archive.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11326) · [unzip.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-364) · [Адаптер LMX: archive.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11326)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_ef97593434351b20"></a>
## `unzOpenCurrentFilePassword`

Открыть для чтения данных текущий файл в zip-архиве. Если ошибок нет, return value — UNZ_OK.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `password` | `const: @char` | Пароль для аутентификации или выработки ключа. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFilePassword ( unzFile file , const char * password )
```

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFilePassword`](../archive.lm2#L11257):**

```lm2
archive\minizip\unzOpenCurrentFilePassword(input_file input_password)
```

**Реализация C:** [unzip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1514)

Источник: [unzip.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-338) · [Адаптер LMX: archive.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11249) · [unzip.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-343) · [Адаптер LMX: archive.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11249)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_09af489c1808d665"></a>
## `unzReadCurrentFile`

Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `buf` | `voidp` | Буфер назначения для байтов, читаемых из открытого члена архива. † |
| `len` | `uint` | Максимальное число байтов члена архива для копирования в выходной буфер. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzReadCurrentFile ( unzFile file , voidp buf , unsigned len )
```

**Нативный результат:** `int`.

**Форма вызова [`unzReadCurrentFile`](../archive.lm2#L11492):**

```lm2
archive\minizip\unzReadCurrentFile(input_file input_buf input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Чтение byte из текущего файла.
buf содержит buffer, в который должны быть скопированы данные, размером с buf.

вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

</details>

**Реализация C:** [unzip.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1549)

Источник: [unzip.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1539) · [unzip.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11473) · [unzip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-385) · [Адаптер LMX: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11473)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_8eee807b56a7a573"></a>
## `unzRepair`

Восстановить файл ZIP (отсутствует центральный каталог)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const: @char` | файл для восстановления |
| `fileOut` | `const: @char` | выходной файл после восстановления |
| `fileOutTmp` | `const: @char` | имя временного файла, используемое для восстановления |
| `nRecovered` | `@uLong` | Получает число восстановленных записей архива. † |
| `bytesRecovered` | `@uLong` | Получает число восстановленных байтов сжатых данных членов архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzRepair ( const char * file , const char * fileOut , const char * fileOutTmp , uLong * nRecovered , uLong * bytesRecovered )
```

**Нативный результат:** `int`.

**Форма вызова [`unzRepair`](../archive.lm2#L11021):**

```lm2
archive\minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
```

**Реализация C:** [mztools.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=ru#line-33)

Источник: [mztools.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=ru#line-20) · [Адаптер LMX: archive.lm2:11010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11010) · [mztools.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=ru#line-25) · [Адаптер LMX: archive.lm2:11010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11010)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7168f26e441cb5a5"></a>
## `unzSetOffset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pos` | `uLong` | Смещение в байтах в центральном каталоге, определяющее текущий член архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzSetOffset ( unzFile file , uLong pos )
```

**Нативный результат:** `int`.

**Форма вызова [`unzSetOffset`](../archive.lm2#L11468):**

```lm2
archive\minizip\unzSetOffset(input_file input_pos)
```

**Реализация C:** [unzip.c:1980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1980)

Источник: [unzip.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-435) · [Адаптер LMX: archive.lm2:11461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11461)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_97d995308904cca8"></a>
## `unzSetOffset64`

Установить текущее offset файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pos` | `ZPOS64_T` | Смещение в байтах в центральном каталоге, определяющее текущий член архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzSetOffset64 ( unzFile file , ZPOS64_T pos )
```

**Нативный результат:** `int`.

**Форма вызова [`unzSetOffset64`](../archive.lm2#L11244):**

```lm2
archive\minizip\unzSetOffset64(input_file input_pos)
```

**Реализация C:** [unzip.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1963)

Источник: [unzip.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-433) · [Адаптер LMX: archive.lm2:11236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11236) · [unzip.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-434) · [Адаптер LMX: archive.lm2:11236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7663e78276659375"></a>
## `unzStringFileNameCompare`

Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fileName1` | `const: @char` | Одно из двух сравниваемых имён членов архива. † |
| `fileName2` | `const: @char` | Одно из двух сравниваемых имён членов архива. † |
| `iCaseSensitivity` | `int` | Режим сравнения имён: 1 учитывает регистр, 2 игнорирует, 0 использует правило платформы. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzStringFileNameCompare ( const char * fileName1 , const char * fileName2 , int iCaseSensitivity )
```

**Нативный результат:** `int`.

**Форма вызова [`unzStringFileNameCompare`](../archive.lm2#L11038):**

```lm2
archive\minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
```

**Реализация C:** [unzip.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-301)

Источник: [unzip.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-292) · [unzip.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-154) · [Адаптер LMX: archive.lm2:11026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11026)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1ee9a514ffe55428"></a>
## `unzeof`

Укажите текущую позицию в несжатых данных

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzeof ( unzFile file )
```

**Нативный результат:** `int`.

**Форма вызова [`unzeof`](../archive.lm2#L11976):**

```lm2
archive\minizip\unzeof(input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вернуть 1, если был достигнут конец файла, 0 в другом месте

</details>

**Реализация C:** [unzip.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1789)

Источник: [unzip.c:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1786) · [unzip.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-402) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936) · [unzip.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11936)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_77e0ca4e49272a13"></a>
## `unztell`

Чтение byte из текущего файла (открытого unzOpenCurrentFile), buf содержит buffer, куда необходимо скопировать данные, размером len.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `z_off_t`.

```c
extern z_off_t ZEXPORT unztell ( unzFile file )
```

**Нативный результат:** `z_off_t`.

**Форма вызова [`unztell`](../archive.lm2#L11996):**

```lm2
archive\minizip\unztell(input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

Укажите текущую позицию в несжатых данных

</details>

**Реализация C:** [unzip.c:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1756)

Источник: [unzip.c:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1753) · [unzip.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:11989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11989) · [unzip.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-399) · [Адаптер LMX: archive.lm2:11989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11989)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_3cab8238d2b9846a"></a>
## `unztell64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unztell64 ( unzFile file )
```

**Нативный результат:** `ZPOS64_T`.

**Форма вызова [`unztell64`](../archive.lm2#L11932):**

```lm2
archive\minizip\unztell64(input_file)
```

**Реализация C:** [unzip.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1770)

Источник: [unzip.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11915)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_117b749d313fa3eb"></a>
## `zipAlreadyThere`

Верните 0, если имя еще не находится в центральном каталоге, 1, если оно есть, -1, если центральный каталог недействителен, -2, если недостаточно memory, или ZIP_PARAMERROR, если файл NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `name` | `const: @char` | Имя члена архива для поиска в центральном каталоге, а не путь файловой системы. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipAlreadyThere ( zipFile file , char const * name )
```

**Нативный результат:** `int`.

**Форма вызова [`zipAlreadyThere`](../archive.lm2#L11534):**

```lm2
archive\minizip\zipAlreadyThere(input_file input_name)
```

**Реализация C:** [zip.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-470)

Источник: [zip.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-467) · [zip.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-335) · [Адаптер LMX: archive.lm2:11525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6ce2a1878178583"></a>
## `zipClose`

Закройте текущий файл в zip-файле, для файла, открытого с parameter raw=1 в zipOpenNewFileInZip2 uncompressed_size  и crc32 являются значениями для несжатого размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `global_comment` | `const: @char` | Общий комментарий архива, записываемый при завершении ZIP. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipClose ( zipFile file , const char * global_comment )
```

**Нативный результат:** `int`.

**Форма вызова [`zipClose`](../archive.lm2#L11521):**

```lm2
archive\minizip\zipClose(input_file input_global_comment)
```

**Реализация C:** [zip.c:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2107)

Источник: [zip.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11512) · [zip.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-347) · [Адаптер LMX: archive.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11512)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_ba5531c475088d1b"></a>
## `zipCloseFileInZip`

Записать данные в zip-файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipCloseFileInZip ( zipFile file )
```

**Нативный результат:** `int`.

**Форма вызова [`zipCloseFileInZip`](../archive.lm2#L12115):**

```lm2
archive\minizip\zipCloseFileInZip(input_file)
```

**Реализация C:** [zip.c:1979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1979)

Источник: [zip.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-318) · [Адаптер LMX: archive.lm2:12109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12109) · [zip.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-322) · [Адаптер LMX: archive.lm2:12109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12109)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_33523d0cb3332d3e"></a>
## `zipCloseFileInZipRaw`

Закройте текущий файл в zip-файле

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `uncompressed_size` | `uLong` | Исходный размер в байтах несжатого члена архива, переданного в уже сжатом виде. † |
| `crc32` | `uLong` | CRC-32 исходных несжатых данных члена архива для итоговых метаданных ZIP. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipCloseFileInZipRaw ( zipFile file , uLong uncompressed_size , uLong crc32 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipCloseFileInZipRaw`](../archive.lm2#L11842):**

```lm2
archive\minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
```

**Реализация C:** [zip.c:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1729)

Источник: [zip.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-323) · [Адаптер LMX: archive.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11833) · [zip.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-327) · [Адаптер LMX: archive.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11833)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_cbfb00ff16015f23"></a>
## `zipCloseFileInZipRaw64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `uncompressed_size` | `ZPOS64_T` | Исходный размер в байтах несжатого члена архива, переданного в уже сжатом виде. † |
| `crc32` | `uLong` | CRC-32 исходных несжатых данных члена архива для итоговых метаданных ZIP. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipCloseFileInZipRaw64 ( zipFile file , ZPOS64_T uncompressed_size , uLong crc32 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipCloseFileInZipRaw64`](../archive.lm2#L11507):**

```lm2
archive\minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
```

**Реализация C:** [zip.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1733)

Источник: [zip.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-331) · [Адаптер LMX: archive.lm2:11497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11497)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1cd9d54730ac100a"></a>
## `zipOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen ( const char * pathname , int append )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen`](../archive.lm2#L11051):**

```lm2
archive\minizip\zipOpen(input_pathname input_append)
```

**Реализация C:** [zip.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1131)

Источник: [zip.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-117) · [Адаптер LMX: archive.lm2:11043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11043)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e6d33797337cf63e"></a>
## `zipOpen2`

Примечание. В zip-файле нет function удаления. Если вы хотите удалить файл в zip-файл, вы должны открыть zip-файл и создать другой. Конечно, вы можете использовать чтение и запись RAW, чтобы скопировать файл, который вы не хотели удалять.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |
| `globalcomment` | `@zipcharpc` | Необязательный выходной указатель на имеющийся комментарий архива при открытии для добавления. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2 ( const char * pathname , int append , zipcharpc * globalcomment , zlib_filefunc_def * pzlib_filefunc_def )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen2`](../archive.lm2#L11072):**

```lm2
archive\minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

**Реализация C:** [zip.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1104)

Источник: [zip.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-133) · [Адаптер LMX: archive.lm2:11056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11056) · [zip.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-138) · [Адаптер LMX: archive.lm2:11056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11056)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_178e1f0e96ece663"></a>
## `zipOpen2_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const: @` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |
| `globalcomment` | `@zipcharpc` | Необязательный выходной указатель на имеющийся комментарий архива при открытии для добавления. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2_64 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen2_64`](../archive.lm2#L11141):**

```lm2
archive\minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

**Реализация C:** [zip.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1115)

Источник: [zip.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-143) · [Адаптер LMX: archive.lm2:11126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11126)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_f83ead02103c95db"></a>
## `zipOpen3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const: @` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |
| `globalcomment` | `@zipcharpc` | Необязательный выходной указатель на имеющийся комментарий архива при открытии для добавления. † |
| `pzlib_filefunc64_32_def` | `@zlib_filefunc64_32_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen3 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_32_def * pzlib_filefunc64_32_def )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen3`](../archive.lm2#L11121):**

```lm2
archive\minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
```

**Реализация C:** [zip.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1030)

Источник: [zip.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-148) · [Адаптер LMX: archive.lm2:11106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_88278fe620d004fc"></a>
## `zipOpen64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const: @` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen64 ( const void * pathname , int append )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen64`](../archive.lm2#L11101):**

```lm2
archive\minizip\zipOpen64(input_pathname input_append)
```

**Реализация C:** [zip.c:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1135)

Источник: [zip.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-118) · [Адаптер LMX: archive.lm2:11092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11092)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7a03b01b20c55bee"></a>
## `zipOpenNewFileInZip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip`](../archive.lm2#L11772):**

```lm2
archive\minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
```

**Реализация C:** [zip.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1578)

Источник: [zip.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-153) · [Адаптер LMX: archive.lm2:11750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11750)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

<a id="scenario-more_data_minizip_entry"></a>
**Записать ZIP через классический MiniZip**

Создадим сжатую запись value.txt с числом 42 и прочитаем её через интерфейс unz. Запись архива и чтение текущей записи используют разные типы дескрипторов.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/xlsxio_minizip.lm2"

MinizipEntry:
    return: int
    run:
        archive\minizip\zipFile: writer := archive\zipOpen("value.zip", MinizipNative\APPEND_STATUS_CREATE())
        [3]char: text
        Standard\memset(@text[0], 0, 3)
        Standard\assert(writer != 0)
        Standard\assert(archive\zipOpenNewFileInZip(writer, "value.txt", 0, 0, 0, 0, 0, 0, MinizipNative\Z_DEFLATED(), 6) = MinizipNative\ZIP_OK())
        Standard\assert(archive\zipWriteInFileInZip(writer, "42", 2) = MinizipNative\ZIP_OK())
        Standard\assert(archive\zipCloseFileInZip(writer) = MinizipNative\ZIP_OK() && archive\zipClose(writer, 0) = MinizipNative\ZIP_OK())
        archive\minizip\unzFile: reader := archive\unzOpen("value.zip")
        Standard\assert(reader != 0)
        Standard\assert(archive\unzLocateFile(reader, "value.txt", 1) = MinizipNative\UNZ_OK() && archive\unzOpenCurrentFile(reader) = MinizipNative\UNZ_OK())
        Standard\assert(archive\unzReadCurrentFile(reader, @text[0], 2) = 2 && Standard\strcmp(@text[0], "42") = 0)
        Standard\assert(archive\unzReadCurrentFile(reader, @text[2], 1) = 0)
        Standard\assert(archive\unzCloseCurrentFile(reader) = MinizipNative\UNZ_OK() && archive\unzClose(reader) = MinizipNative\UNZ_OK())
        Standard\assert(Standard\remove("value.zip") = 0)
        Standard\puts("MiniZip value.txt: 42; checksum valid")
        return: 0
```

Проверим два байта 42 и конец данных записи. Закрытие текущей записи также проверяет её контрольную сумму; затем закроем архив и удалим файл.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_84de1cc0699c54b6"></a>
## `zipOpenNewFileInZip2`

Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | имя файла в zip (если будет использоваться NULL, '-'  без кавычек) |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip2`](../archive.lm2#L11673):**

```lm2
archive\minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION).

Для zip64 устанавливается значение 1, если в заголовок локального файла необходимо добавить блок расширенной информации zip64. это должен быть '1', если несжатый размер >= 0xffffffff.

</details>

**Реализация C:** [zip.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1542)

Источник: [zip.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-176) · [Адаптер LMX: archive.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11646) · [zip.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-198) · [Адаптер LMX: archive.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11646)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_5075e2554c4099b3"></a>
## `zipOpenNewFileInZip2_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int zip64 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip2_64`](../archive.lm2#L11641):**

```lm2
archive\minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
```

**Реализация C:** [zip.c:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1554)

Источник: [zip.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-211) · [Адаптер LMX: archive.lm2:11616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11616)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_0a60ca66d565f827"></a>
## `zipOpenNewFileInZip3`

То же, что и zipOpenNewFileInZip, за исключением того, что если raw=1, мы записываем необработанный файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const: @char` | Пароль для аутентификации или выработки ключа. † |
| `crcForCrypting` | `uLong` | CRC-32 несжатого члена архива для формирования заголовка традиционного шифрования ZIP. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip3`](../archive.lm2#L11572):**

```lm2
archive\minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
```

**Реализация C:** [zip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1514)

Источник: [zip.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-223) · [Адаптер LMX: archive.lm2:11539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11539) · [zip.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:11539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11539)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7534e31f1393b419"></a>
## `zipOpenNewFileInZip3_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const: @char` | Пароль для аутентификации или выработки ключа. † |
| `crcForCrypting` | `uLong` | CRC-32 несжатого члена архива для формирования заголовка традиционного шифрования ZIP. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , int zip64 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip3_64`](../archive.lm2#L11812):**

```lm2
archive\minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
```

**Реализация C:** [zip.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1528)

Источник: [zip.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-244) · [Адаптер LMX: archive.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11777)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1a19b90f198dc304"></a>
## `zipOpenNewFileInZip4`

То же, что zipOpenNewFileInZip2, за исключением windowBits,memLevel,,strategy: см. стратегию parameter в deflateInit2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const: @char` | пароль шифрования (NULL для отсутствия шифрования) |
| `crcForCrypting` | `uLong` | crc файла для сжатия (необходим для шифрования) |
| `versionMadeBy` | `uLong` | Значение поля Version made by в центральном каталоге ZIP. † |
| `flagBase` | `uLong` | Базовые флаги общего назначения ZIP, объединяемые с флагами сжатия и шифрования. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip4`](../archive.lm2#L11611):**

```lm2
archive\minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
```

**Реализация C:** [zip.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1499)

Источник: [zip.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:11577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11577) · [zip.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:11577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11577)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_3ef6beb11dd92c2a"></a>
## `zipOpenNewFileInZip4_64`

Примечание. При записи RAW расширенную информацию ZIP64 в extrafield_local и extrafield_global необходимо удалить перед вызовом этой function, это можно сделать с помощью zipRemoveExtraInfoBlock.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const: @char` | Пароль для аутентификации или выработки ключа. † |
| `crcForCrypting` | `uLong` | CRC-32 несжатого члена архива для формирования заголовка традиционного шифрования ZIP. † |
| `versionMadeBy` | `uLong` | Значение поля Version made by в центральном каталоге ZIP. † |
| `flagBase` | `uLong` | Базовые флаги общего назначения ZIP, объединяемые с флагами сжатия и шифрования. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase , int zip64 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip4_64`](../archive.lm2#L11745):**

```lm2
archive\minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Здесь это не делается, потому что тогда нам нужно перераспределить новый buffer, поскольку parameter являются 'const', и я хочу свести к минимуму ненужные выделения.

</details>

**Реализация C:** [zip.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1275)

Источник: [zip.c:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1267) · [zip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:11706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11706)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_780c5fa16b887faa"></a>
## `zipOpenNewFileInZip64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const: @char` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `const: @zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const: @` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const: @` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const: @char` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int zip64 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip64`](../archive.lm2#L11701):**

```lm2
archive\minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
```

**Реализация C:** [zip.c:1566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1566)

Источник: [zip.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-164) · [Адаптер LMX: archive.lm2:11677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11677)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_23b4d34b529f338e"></a>
## `zipRemoveExtraInfoBlock`

Закройте zip-файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pData` | `@char` | Буфер дополнительного поля, изменяемый на месте при удалении блоков с указанным идентификатором. † |
| `dataLen` | `@int` | Длина дополнительного поля в байтах на входе, обновляемая после удаления подходящих блоков. † |
| `sHeader` | `short` | Идентификатор удаляемого дополнительного поля, например 0x0001 для ZIP64. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipRemoveExtraInfoBlock ( char * pData , int * dataLen , short sHeader )
```

**Нативный результат:** `int`.

**Форма вызова [`zipRemoveExtraInfoBlock`](../archive.lm2#L11171):**

```lm2
archive\minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
```

**Реализация C:** [zip.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2177)

Источник: [zip.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-349) · [Адаптер LMX: archive.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11161) · [zip.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-354) · [Адаптер LMX: archive.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_47af86519d9a5e47"></a>
## `zipWriteInFileInZip`

То же, что zipOpenNewFileInZip4, за исключением versionMadeBy: значение для версии, созданной по field flag: значение для field flag (будет добавлена информация об уровне сжатия)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `buf` | `const: @` | Входные данные члена архива для записи; в режиме raw они уже сжаты. † |
| `len` | `uint` | Число входных байтов для записи в текущий член архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipWriteInFileInZip ( zipFile file , const void * buf , unsigned len )
```

**Нативный результат:** `int`.

**Форма вызова [`zipWriteInFileInZip`](../archive.lm2#L11828):**

```lm2
archive\minizip\zipWriteInFileInZip(input_file input_buf input_len)
```

**Реализация C:** [zip.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1628)

Источник: [zip.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-308) · [Адаптер LMX: archive.lm2:11817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11817) · [zip.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=ru#line-315) · [Адаптер LMX: archive.lm2:11817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11817)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)
