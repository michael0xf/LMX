# xlsxio:minizip — справка по методам

Закреплённая версия исходников: `classic MiniZip 1.1 Zip64 as shipped in zlib 1.4`. Лицензия: Zlib AND Info-ZIP.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_543c76eec78cad8d"></a>
## `call_zopen64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pfilefunc` | `@const_zlib_filefunc64_32_def` | Таблица файловых функций ввода-вывода, объединяющая 32- и 64-битные open, seek, tell и их непрозрачный контекст. † |
| `filename` | `const_void_ptr` | Имя файла, передаваемое выбранной функции открытия без изменений; представление определяется реализацией ввода-вывода. † |
| `mode` | `int` | Маска ZLIB_FILEFUNC_MODE, выбирающая чтение или запись и открытие существующего либо создание файла. † |

**Тип результата LMX:** `voidpf`.

```c
voidpf call_zopen64 ( const zlib_filefunc64_32_def * pfilefunc , const void * filename , int mode )
```

#define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

В Дарвине и, возможно, в других вариантах BSD off_t представляет собой битовое значение 64, поэтому нет необходимости в специальных битовых function 64.

**Нативный результат:** `voidpf`.

**Форма вызова [`call_zopen64`](../archive.lm2#L10940):**

```lm2
archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ioapi.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-31)

Источник: [ioapi.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.c#L18) · [ioapi.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L165) · [ioapi.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_ec8ac7575e83e714"></a>
## `call_zseek64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pfilefunc` | `@const_zlib_filefunc64_32_def` | Таблица файловых функций ввода-вывода, объединяющая 32- и 64-битные open, seek, tell и их непрозрачный контекст. † |
| `filestream` | `voidpf` | Дескриптор потока, возвращённый настроенной функцией открытия. † |
| `offset` | `ZPOS64_T` | Смещение в байтах, передаваемое функции позиционирования относительно origin. † |
| `origin` | `int` | Начало отсчёта позиции: начало, текущая позиция или конец согласно константам ZLIB_FILEFUNC_SEEK. † |

**Тип результата LMX:** `long`.

```c
long call_zseek64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream , ZPOS64_T offset , int origin )
```

**Нативный результат:** `long`.

**Форма вызова [`call_zseek64`](../archive.lm2#L10968):**

```lm2
archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ioapi.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-40)

Источник: [ioapi.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1b1f2f90001348d1"></a>
## `call_ztell64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pfilefunc` | `@const_zlib_filefunc64_32_def` | Таблица файловых функций ввода-вывода, объединяющая 32- и 64-битные open, seek, tell и их непрозрачный контекст. † |
| `filestream` | `voidpf` | Дескриптор потока, возвращённый настроенной функцией открытия. † |

**Тип результата LMX:** `ZPOS64_T`.

```c
ZPOS64_T call_ztell64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream )
```

**Нативный результат:** `ZPOS64_T`.

**Форма вызова [`call_ztell64`](../archive.lm2#L10952):**

```lm2
archive\minizip\call_ztell64(input_pfilefunc input_filestream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ioapi.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-53)

Источник: [ioapi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171)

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

**Форма вызова [`fill_fopen64_filefunc`](../archive.lm2#L11617):**

```lm2
archive\minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ioapi.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-222)

Источник: [ioapi.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L149)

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

**Форма вызова [`fill_fopen_filefunc`](../archive.lm2#L11626):**

```lm2
archive\minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ioapi.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-211)

Источник: [ioapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L150)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_9bd14a0bfea4b759"></a>
## `fill_zlib_filefunc64_32_def_from_filefunc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_filefunc64_32` | `@zlib_filefunc64_32_def` | Выходная таблица функций смешанной разрядности, инициализируемая 32-битным интерфейсом. † |
| `p_filefunc32` | `@const_zlib_filefunc_def` | Входные 32-битные функции файлового ввода-вывода для адаптации. † |

```c
void fill_zlib_filefunc64_32_def_from_filefunc32 ( zlib_filefunc64_32_def * p_filefunc64_32 , const zlib_filefunc_def * p_filefunc32 )
```

**Нативный результат:** `void`.

**Форма вызова [`fill_zlib_filefunc64_32_def_from_filefunc32`](../archive.lm2#L10979):**

```lm2
archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ioapi.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-66)

Источник: [ioapi.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L173)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e62997b436c6391e"></a>
## `unzClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzClose ( unzFile file )
```

Откройте Zip-файл, например unz64Open, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

Закройте ZipFile, открытый с помощью unzOpen.
Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose.
верните UNZ_OK, если проблем нет.

**Нативный результат:** `int`.

**Форма вызова [`unzClose`](../archive.lm2#L11699):**

```lm2
archive\minizip\unzClose(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-668)

Источник: [unzip.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L663) · [unzip.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L194) · [unzip.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L199)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_060bf366faa7d41b"></a>
## `unzCloseCurrentFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzCloseCurrentFile ( unzFile file )
```

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия. Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

**Нативный результат:** `int`.

**Форма вызова [`unzCloseCurrentFile`](../archive.lm2#L11707):**

```lm2
archive\minizip\unzCloseCurrentFile(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1867)

Источник: [unzip.c:1863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1863) · [unzip.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L369) · [unzip.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L379)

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

**Форма вызова [`unzGetCurrentFileInfo`](../archive.lm2#L11154):**

```lm2
archive\minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1019)

Источник: [unzip.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L298)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e4570cbb5862b97d"></a>
## `unzGetCurrentFileInfo64`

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

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

**Нативный результат:** `int`.

**Форма вызова [`unzGetCurrentFileInfo64`](../archive.lm2#L11130):**

```lm2
archive\minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1008)

Источник: [unzip.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1003) · [unzip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L289)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_fa8be89d24bf47e5"></a>
## `unzGetCurrentFileZStreamPos64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetCurrentFileZStreamPos64 ( unzFile file )
```

Дополнение для GDAL : START

**Нативный результат:** `ZPOS64_T`.

**Форма вызова [`unzGetCurrentFileZStreamPos64`](../archive.lm2#L11677):**

```lm2
archive\minizip\unzGetCurrentFileZStreamPos64(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1524)

Источник: [unzip.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1522) · [unzip.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L325) · [unzip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L327)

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

**Форма вызова [`unzGetFilePos`](../archive.lm2#L11166):**

```lm2
archive\minizip\unzGetFilePos(input_file input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1201)

Источник: [unzip.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L265)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_96ab2e37489b222f"></a>
## `unzGetFilePos64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `file_pos` | `@unz64_file_pos` | Получает текущую позицию центрального каталога и номер члена архива для последующего восстановления. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetFilePos64 ( unzFile file , unz64_file_pos * file_pos )
```

typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset в файле ZPOS64_T num_of_file; // # файла } unz_file_pos;

**Нативный результат:** `int`.

**Форма вызова [`unzGetFilePos64`](../archive.lm2#L11104):**

```lm2
archive\minizip\unzGetFilePos64(input_file input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1186)

Источник: [unzip.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1178) · [unzip.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L279)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e1c12f37dd13b9a3"></a>
## `unzGetGlobalComment`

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

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

Получите глобальную string комментария ZipFile в buffer szComment.
uSizeBuf — размер buffer szComment.
вернуть количество скопированных byte или error code <0

**Нативный результат:** `int`.

**Форма вызова [`unzGetGlobalComment`](../archive.lm2#L11039):**

```lm2
archive\minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1913)

Источник: [unzip.c:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1908) · [unzip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L211) · [unzip.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6d41243e73d8c91"></a>
## `unzGetGlobalInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pglobal_info` | `@unz_global_info` | Получает число членов архива и длину общего комментария. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo ( unzFile file , unz_global_info * pglobal_info )
```

Закройте ZipFile, открытый с помощью unzOpen. Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose. верните UNZ_OK, если проблем нет.

**Нативный результат:** `int`.

**Форма вызова [`unzGetGlobalInfo`](../archive.lm2#L11187):**

```lm2
archive\minizip\unzGetGlobalInfo(input_file input_pglobal_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-696)

Источник: [unzip.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L200) · [unzip.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L206)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_466001e5c810b993"></a>
## `unzGetGlobalInfo64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pglobal_info` | `@unz_global_info64` | Получает число членов архива и длину общего комментария. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo64 ( unzFile file , unz_global_info64 * pglobal_info )
```

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

**Нативный результат:** `int`.

**Форма вызова [`unzGetGlobalInfo64`](../archive.lm2#L11201):**

```lm2
archive\minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-687)

Источник: [unzip.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L683) · [unzip.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_0b2b96eeee1a3952"></a>
## `unzGetLocalExtrafield`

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

вернуть 1, если был достигнут конец файла, 0 в другом месте

Прочитать дополнительное field из текущего файла (открытого unzOpenCurrentFile). Это версия дополнительного field с локальным заголовком (иногда в версии с локальным заголовком содержится больше информации, чем в центральном заголовке).

если buf==NULL, он возвращает размер локального дополнительного field, которое можно прочитать

если buf!=NULL, len — размер buffer, дополнительный заголовок копируется в buf.
return value — это количество byte, скопированных в buf, или (если <0) error code.

**Нативный результат:** `int`.

**Форма вызова [`unzGetLocalExtrafield`](../archive.lm2#L11228):**

```lm2
archive\minizip\unzGetLocalExtrafield(input_file input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1820)

Источник: [unzip.c:1808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1808) · [unzip.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L407) · [unzip.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L411)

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

**Форма вызова [`unzGetOffset`](../archive.lm2#L11741):**

```lm2
archive\minizip\unzGetOffset(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1954)

Источник: [unzip.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L431)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_696813c9ed34092e"></a>
## `unzGetOffset64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetOffset64 ( unzFile file )
```

Получить текущее offset файла

Дополнения RX '2004

**Нативный результат:** `ZPOS64_T`.

**Форма вызова [`unzGetOffset64`](../archive.lm2#L11683):**

```lm2
archive\minizip\unzGetOffset64(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1940)

Источник: [unzip.c:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1939) · [unzip.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L429) · [unzip.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L430)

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

**Форма вызова [`unzGoToFilePos`](../archive.lm2#L11172):**

```lm2
archive\minizip\unzGoToFilePos(input_file input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1233)

Источник: [unzip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L269)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_84bd2d59413cb3ba"></a>
## `unzGoToFilePos64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `file_pos` | `@const_unz64_file_pos` | Ранее сохранённые позиция центрального каталога и номер члена архива для восстановления. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGoToFilePos64 ( unzFile file , const unz64_file_pos * file_pos )
```

**Нативный результат:** `int`.

**Форма вызова [`unzGoToFilePos64`](../archive.lm2#L11051):**

```lm2
archive\minizip\unzGoToFilePos64(input_file input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1212)

Источник: [unzip.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L283)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_d0f4c7de13fd12e0"></a>
## `unzGoToFirstFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGoToFirstFile ( unzFile file )
```

Пакет распаковки позволяет просматривать каталог zip-файла.

Установите текущий файл zip-файла в качестве первого файла.
верните UNZ_OK, если проблем нет.

**Нативный результат:** `int`.

**Форма вызова [`unzGoToFirstFile`](../archive.lm2#L11713):**

```lm2
archive\minizip\unzGoToFirstFile(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1060)

Источник: [unzip.c:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1056) · [unzip.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L228) · [unzip.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L230)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_a7d25b7166257f0e"></a>
## `unzGoToNextFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzGoToNextFile ( unzFile file )
```

Установите текущий файл zip-файла в качестве первого файла. верните UNZ_OK, если проблем нет.

Установите текущий файл zip-файла на следующий файл.
верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

**Нативный результат:** `int`.

**Форма вызова [`unzGoToNextFile`](../archive.lm2#L11719):**

```lm2
archive\minizip\unzGoToNextFile(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1080)

Источник: [unzip.c:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1075) · [unzip.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L231) · [unzip.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L236)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_66e0e9bcdded63f0"></a>
## `unzLocateFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `szFileName` | `const_char_ptr` | Имя члена архива для поиска в центральном каталоге, а не путь файловой системы. † |
| `iCaseSensitivity` | `int` | Режим сравнения имён: 1 учитывает регистр, 2 игнорирует, 0 использует правило платформы. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzLocateFile ( unzFile file , const char * szFileName , int iCaseSensitivity )
```

Установите текущий файл zip-файла на следующий файл. верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

Попробуйте найти файл szFileName в zip-файле.
Значение iCaseSensitivity см. в unzStringFileNameCompare.

**Результат:** UNZ_OK, если файл найден. Он становится текущим файлом.
UNZ_END_OF_LIST_OF_FILE, если файл не найден

**Форма вызова [`unzLocateFile`](../archive.lm2#L11023):**

```lm2
archive\minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1112)

Источник: [unzip.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1104) · [unzip.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L237) · [unzip.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L243)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7ffb05db4a74ddd6"></a>
## `unzOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen ( const char * path )
```

Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen`](../archive.lm2#L10720):**

```lm2
archive\minizip\unzOpen(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-655)

Источник: [unzip.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L157) · [unzip.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L167)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_26f05af6945b412b"></a>
## `unzOpen2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2 ( const char * path , zlib_filefunc_def * pzlib_filefunc_def )
```

Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip". Если zip-файл не может быть открыт (файл не существует или недействителен), return value является NULL. В противном случае return value является handle unzFile, который можно использовать с другой function этот пакет распаковки "64" принимает константный pointer void*, поскольку путь — это просто значение, передаваемое callback open64_file_func. В Windows, если UNICODE определен с использованием fill_fopen64_filefunc, путь представляет собой pointer на широкую string в Юникоде (LPCTSTR). LPCWSTR), поэтому const char* не описывает реальность

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen2`](../archive.lm2#L10852):**

```lm2
archive\minizip\unzOpen2(input_path input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-628)

Источник: [unzip.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L169) · [unzip.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L185)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_0cef6383b6d85974"></a>
## `unzOpen2_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_void_ptr` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2_64 ( const void * path , zlib_filefunc64_def * pzlib_filefunc_def )
```

Откройте zip-файл, например unzOpen, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen2_64`](../archive.lm2#L10909):**

```lm2
archive\minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-640)

Источник: [unzip.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L187) · [unzip.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L192)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_df6cfdd7f86c6f30"></a>
## `unzOpen64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_void_ptr` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |

**Тип результата LMX:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen64 ( const void * path )
```

**Нативный результат:** `unzFile`.

**Форма вызова [`unzOpen64`](../archive.lm2#L10740):**

```lm2
archive\minizip\unzOpen64(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-659)

Источник: [unzip.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L168)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_92019bb2d44087d9"></a>
## `unzOpenCurrentFile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile ( unzFile file )
```

для чтения содержимого текущего zip-файла вы можете открыть его, прочитать из него данные и закрыть (вы можете закрыть его перед чтением всего файла)

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFile`](../archive.lm2#L11726):**

```lm2
archive\minizip\unzOpenCurrentFile(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1510)

Источник: [unzip.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L333) · [unzip.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L337)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_4bb39c54ace803a6"></a>
## `unzOpenCurrentFile2`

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

Открыть для чтения данных текущий файл в zip-архиве. пароль — это зашифрованный пароль. Если ошибок нет, return value — UNZ_OK.

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFile2`](../archive.lm2#L11069):**

```lm2
archive\minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1518)

Источник: [unzip.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L345) · [unzip.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L351)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_783ed20d27140428"></a>
## `unzOpenCurrentFile3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `method` | `@int` | Получает записанный метод сжатия текущего члена архива. † |
| `level` | `@int` | Необязательный результат уровня сжатия, определяемого по флагам члена архива. † |
| `raw` | `int` | Ненулевое значение включает чтение сжатых байтов члена архива без распаковки. † |
| `password` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile3 ( unzFile file , int * method , int * level , int raw , const char * password )
```

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия. Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

Открыть для чтения данных текущий файл в zip-архиве.
Если ошибок нет и файл открыт, return value — UNZ_OK.

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFile3`](../archive.lm2#L11090):**

```lm2
archive\minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1340)

Источник: [unzip.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1336) · [unzip.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L355) · [unzip.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L364)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_ef97593434351b20"></a>
## `unzOpenCurrentFilePassword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `password` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFilePassword ( unzFile file , const char * password )
```

Открыть для чтения данных текущий файл в zip-архиве. Если ошибок нет, return value — UNZ_OK.

**Нативный результат:** `int`.

**Форма вызова [`unzOpenCurrentFilePassword`](../archive.lm2#L11005):**

```lm2
archive\minizip\unzOpenCurrentFilePassword(input_file input_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1514)

Источник: [unzip.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L338) · [unzip.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L343)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_09af489c1808d665"></a>
## `unzReadCurrentFile`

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

Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

Чтение byte из текущего файла.
buf содержит buffer, в который должны быть скопированы данные, размером с buf.

вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

**Нативный результат:** `int`.

**Форма вызова [`unzReadCurrentFile`](../archive.lm2#L11237):**

```lm2
archive\minizip\unzReadCurrentFile(input_file input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1549)

Источник: [unzip.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1539) · [unzip.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L380) · [unzip.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L385)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_8eee807b56a7a573"></a>
## `unzRepair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const_char_ptr` | файл для восстановления |
| `fileOut` | `const_char_ptr` | выходной файл после восстановления |
| `fileOutTmp` | `const_char_ptr` | имя временного файла, используемое для восстановления |
| `nRecovered` | `@uLong` | Получает число восстановленных записей архива. † |
| `bytesRecovered` | `@uLong` | Получает число восстановленных байтов сжатых данных членов архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzRepair ( const char * file , const char * fileOut , const char * fileOutTmp , uLong * nRecovered , uLong * bytesRecovered )
```

Восстановить файл ZIP (отсутствует центральный каталог)

**Нативный результат:** `int`.

**Форма вызова [`unzRepair`](../archive.lm2#L10789):**

```lm2
archive\minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mztools.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=ru#line-33)

Источник: [mztools.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L20) · [mztools.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L25)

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

**Форма вызова [`unzSetOffset`](../archive.lm2#L11213):**

```lm2
archive\minizip\unzSetOffset(input_file input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1980)

Источник: [unzip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L435)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_97d995308904cca8"></a>
## `unzSetOffset64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `pos` | `ZPOS64_T` | Смещение в байтах в центральном каталоге, определяющее текущий член архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzSetOffset64 ( unzFile file , ZPOS64_T pos )
```

Установить текущее offset файла

**Нативный результат:** `int`.

**Форма вызова [`unzSetOffset64`](../archive.lm2#L10992):**

```lm2
archive\minizip\unzSetOffset64(input_file input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1963)

Источник: [unzip.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L433) · [unzip.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L434)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7663e78276659375"></a>
## `unzStringFileNameCompare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fileName1` | `const_char_ptr` | Одно из двух сравниваемых имён членов архива. † |
| `fileName2` | `const_char_ptr` | Одно из двух сравниваемых имён членов архива. † |
| `iCaseSensitivity` | `int` | Режим сравнения имён: 1 учитывает регистр, 2 игнорирует, 0 использует правило платформы. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzStringFileNameCompare ( const char * fileName1 , const char * fileName2 , int iCaseSensitivity )
```

Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

**Нативный результат:** `int`.

**Форма вызова [`unzStringFileNameCompare`](../archive.lm2#L10806):**

```lm2
archive\minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-301)

Источник: [unzip.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L292) · [unzip.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L154)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1ee9a514ffe55428"></a>
## `unzeof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT unzeof ( unzFile file )
```

Укажите текущую позицию в несжатых данных

вернуть 1, если был достигнут конец файла, 0 в другом месте

**Нативный результат:** `int`.

**Форма вызова [`unzeof`](../archive.lm2#L11732):**

```lm2
archive\minizip\unzeof(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1789)

Источник: [unzip.c:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1786) · [unzip.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L402) · [unzip.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L406)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_77e0ca4e49272a13"></a>
## `unztell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `unzFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `z_off_t`.

```c
extern z_off_t ZEXPORT unztell ( unzFile file )
```

Чтение byte из текущего файла (открытого unzOpenCurrentFile), buf содержит buffer, куда необходимо скопировать данные, размером len.

вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

Укажите текущую позицию в несжатых данных

**Нативный результат:** `z_off_t`.

**Форма вызова [`unztell`](../archive.lm2#L11752):**

```lm2
archive\minizip\unztell(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1756)

Источник: [unzip.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1753) · [unzip.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L388) · [unzip.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L399)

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

**Форма вызова [`unztell64`](../archive.lm2#L11688):**

```lm2
archive\minizip\unztell64(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [unzip.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=ru#line-1770)

Источник: [unzip.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L401)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_117b749d313fa3eb"></a>
## `zipAlreadyThere`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `name` | `const_char_ptr` | Имя члена архива для поиска в центральном каталоге, а не путь файловой системы. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipAlreadyThere ( zipFile file , char const * name )
```

Верните 0, если имя еще не находится в центральном каталоге, 1, если оно есть, -1, если центральный каталог недействителен, -2, если недостаточно memory, или ZIP_PARAMERROR, если файл NULL.

**Нативный результат:** `int`.

**Форма вызова [`zipAlreadyThere`](../archive.lm2#L11278):**

```lm2
archive\minizip\zipAlreadyThere(input_file input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-470)

Источник: [zip.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L467) · [zip.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6ce2a1878178583"></a>
## `zipClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `global_comment` | `const_char_ptr` | Общий комментарий архива, записываемый при завершении ZIP. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipClose ( zipFile file , const char * global_comment )
```

Закройте текущий файл в zip-файле, для файла, открытого с parameter raw=1 в zipOpenNewFileInZip2 uncompressed_size  и crc32 являются значениями для несжатого размера.

**Нативный результат:** `int`.

**Форма вызова [`zipClose`](../archive.lm2#L11265):**

```lm2
archive\minizip\zipClose(input_file input_global_comment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2107)

Источник: [zip.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L341) · [zip.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L347)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_ba5531c475088d1b"></a>
## `zipCloseFileInZip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipCloseFileInZip ( zipFile file )
```

Записать данные в zip-файл

**Нативный результат:** `int`.

**Форма вызова [`zipCloseFileInZip`](../archive.lm2#L11853):**

```lm2
archive\minizip\zipCloseFileInZip(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1979)

Источник: [zip.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L318) · [zip.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L322)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_33523d0cb3332d3e"></a>
## `zipCloseFileInZipRaw`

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

Закройте текущий файл в zip-файле

**Нативный результат:** `int`.

**Форма вызова [`zipCloseFileInZipRaw`](../archive.lm2#L11608):**

```lm2
archive\minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1729)

Источник: [zip.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L323) · [zip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L327)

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

**Форма вызова [`zipCloseFileInZipRaw64`](../archive.lm2#L11251):**

```lm2
archive\minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1733)

Источник: [zip.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L331)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1cd9d54730ac100a"></a>
## `zipOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen ( const char * pathname , int append )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen`](../archive.lm2#L10818):**

```lm2
archive\minizip\zipOpen(input_pathname input_append)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1131)

Источник: [zip.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L117)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_e6d33797337cf63e"></a>
## `zipOpen2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |
| `globalcomment` | `@zipcharpc` | Необязательный выходной указатель на имеющийся комментарий архива при открытии для добавления. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2 ( const char * pathname , int append , zipcharpc * globalcomment , zlib_filefunc_def * pzlib_filefunc_def )
```

Примечание. В zip-файле нет function удаления. Если вы хотите удалить файл в zip-файл, вы должны открыть zip-файл и создать другой. Конечно, вы можете использовать чтение и запись RAW, чтобы скопировать файл, который вы не хотели удалять.

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen2`](../archive.lm2#L10837):**

```lm2
archive\minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1104)

Источник: [zip.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L133) · [zip.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_178e1f0e96ece663"></a>
## `zipOpen2_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const_void_ptr` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |
| `globalcomment` | `@zipcharpc` | Необязательный выходной указатель на имеющийся комментарий архива при открытии для добавления. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2_64 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen2_64`](../archive.lm2#L10896):**

```lm2
archive\minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1115)

Источник: [zip.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L143)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_f83ead02103c95db"></a>
## `zipOpen3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const_void_ptr` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |
| `globalcomment` | `@zipcharpc` | Необязательный выходной указатель на имеющийся комментарий архива при открытии для добавления. † |
| `pzlib_filefunc64_32_def` | `@zlib_filefunc64_32_def` | Необязательные функции файлового ввода-вывода и контекст для доступа к архиву. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen3 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_32_def * pzlib_filefunc64_32_def )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen3`](../archive.lm2#L10880):**

```lm2
archive\minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1030)

Источник: [zip.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_88278fe620d004fc"></a>
## `zipOpen64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const_void_ptr` | Имя архива для выбранной файловой реализации; форма void-указателя допускает специфическое представление пути. † |
| `append` | `int` | Режим открытия: 0 создаёт архив, 1 добавляет новый архив после существующих байтов, 2 добавляет членов в существующий ZIP. † |

**Тип результата LMX:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen64 ( const void * pathname , int append )
```

**Нативный результат:** `zipFile`.

**Форма вызова [`zipOpen64`](../archive.lm2#L10864):**

```lm2
archive\minizip\zipOpen64(input_pathname input_append)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1135)

Источник: [zip.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7a03b01b20c55bee"></a>
## `zipOpenNewFileInZip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip`](../archive.lm2#L11535):**

```lm2
archive\minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1578)

Источник: [zip.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L153)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_84de1cc0699c54b6"></a>
## `zipOpenNewFileInZip2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | имя файла в zip (если будет использоваться NULL, '-'  без кавычек) |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw )
```

Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION). Для zip64 устанавливается значение 1, если в заголовок локального файла необходимо добавить блок расширенной информации zip64. это должен быть '1', если несжатый размер >= 0xffffffff.

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip2`](../archive.lm2#L11430):**

```lm2
archive\minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1542)

Источник: [zip.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L176) · [zip.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L198)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_5075e2554c4099b3"></a>
## `zipOpenNewFileInZip2_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int zip64 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip2_64`](../archive.lm2#L11396):**

```lm2
archive\minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1554)

Источник: [zip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L211)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_0a60ca66d565f827"></a>
## `zipOpenNewFileInZip3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |
| `crcForCrypting` | `uLong` | CRC-32 несжатого члена архива для формирования заголовка традиционного шифрования ZIP. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting )
```

То же, что и zipOpenNewFileInZip, за исключением того, что если raw=1, мы записываем необработанный файл.

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip3`](../archive.lm2#L11319):**

```lm2
archive\minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1514)

Источник: [zip.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L223) · [zip.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L227)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_7534e31f1393b419"></a>
## `zipOpenNewFileInZip3_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |
| `crcForCrypting` | `uLong` | CRC-32 несжатого члена архива для формирования заголовка традиционного шифрования ZIP. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , int zip64 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip3_64`](../archive.lm2#L11577):**

```lm2
archive\minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1528)

Источник: [zip.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L244)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_1a19b90f198dc304"></a>
## `zipOpenNewFileInZip4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const_char_ptr` | пароль шифрования (NULL для отсутствия шифрования) |
| `crcForCrypting` | `uLong` | crc файла для сжатия (необходим для шифрования) |
| `versionMadeBy` | `uLong` | Значение поля Version made by в центральном каталоге ZIP. † |
| `flagBase` | `uLong` | Базовые флаги общего назначения ZIP, объединяемые с флагами сжатия и шифрования. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase )
```

То же, что zipOpenNewFileInZip2, за исключением windowBits,memLevel,,strategy: см. стратегию parameter в deflateInit2.

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip4`](../archive.lm2#L11364):**

```lm2
archive\minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1499)

Источник: [zip.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L262) · [zip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L269)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_3ef6beb11dd92c2a"></a>
## `zipOpenNewFileInZip4_64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | Ненулевое значение означает передачу уже сжатых байтов; исходный размер и CRC задаются при закрытии члена архива. † |
| `windowBits` | `int` | Настройка окна истории DEFLATE для deflateInit2; поток члена ZIP не содержит обрамления zlib. † |
| `memLevel` | `int` | Уровень памяти компрессора, передаваемый deflateInit2. † |
| `strategy` | `int` | Стратегия сжатия DEFLATE для deflateInit2. † |
| `password` | `const_char_ptr` | Пароль для аутентификации или выработки ключа. † |
| `crcForCrypting` | `uLong` | CRC-32 несжатого члена архива для формирования заголовка традиционного шифрования ZIP. † |
| `versionMadeBy` | `uLong` | Значение поля Version made by в центральном каталоге ZIP. † |
| `flagBase` | `uLong` | Базовые флаги общего назначения ZIP, объединяемые с флагами сжатия и шифрования. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase , int zip64 )
```

Примечание. При записи RAW расширенную информацию ZIP64 в extrafield_local и extrafield_global необходимо удалить перед вызовом этой function, это можно сделать с помощью zipRemoveExtraInfoBlock.

Здесь это не делается, потому что тогда нам нужно перераспределить новый buffer, поскольку parameter являются 'const', и я хочу свести к минимуму ненужные выделения.

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip4_64`](../archive.lm2#L11507):**

```lm2
archive\minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1275)

Источник: [zip.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L1267) · [zip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L289)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_780c5fa16b887faa"></a>
## `zipOpenNewFileInZip64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `filename` | `const_char_ptr` | Имя элемента внутри ZIP-архива. † |
| `zipfi` | `@const_zip_fileinfo` | Необязательные время изменения и внутренние/внешние атрибуты члена архива. † |
| `extrafield_local` | `const_void_ptr` | Байты дополнительного поля локального заголовка члена архива. † |
| `size_extrafield_local` | `uInt` | Длина дополнительного поля локального заголовка в байтах. † |
| `extrafield_global` | `const_void_ptr` | Байты дополнительного поля записи центрального каталога. † |
| `size_extrafield_global` | `uInt` | Длина дополнительного поля центрального каталога в байтах. † |
| `comment` | `const_char_ptr` | Необязательный комментарий, сохраняемый для этого члена архива. † |
| `method` | `int` | Метод сжатия: 0 сохраняет байты без изменения, Z_DEFLATED использует DEFLATE. † |
| `level` | `int` | Уровень сжатия, передаваемый компрессору члена архива, включая Z_DEFAULT_COMPRESSION. † |
| `zip64` | `int` | Запрашивает расширенное поле ZIP64 локального заголовка; обязательно при несжатом размере от 0xffffffff байтов. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int zip64 )
```

**Нативный результат:** `int`.

**Форма вызова [`zipOpenNewFileInZip64`](../archive.lm2#L11459):**

```lm2
archive\minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1566)

Источник: [zip.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L164)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_23b4d34b529f338e"></a>
## `zipRemoveExtraInfoBlock`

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

Закройте zip-файл

**Нативный результат:** `int`.

**Форма вызова [`zipRemoveExtraInfoBlock`](../archive.lm2#L10924):**

```lm2
archive\minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-2177)

Источник: [zip.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L349) · [zip.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L354)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)


<a id="method-capi_47af86519d9a5e47"></a>
## `zipWriteInFileInZip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `zipFile` | Дескриптор обрабатываемого ZIP-архива. † |
| `buf` | `const_void_ptr` | Входные данные члена архива для записи; в режиме raw они уже сжаты. † |
| `len` | `uint` | Число входных байтов для записи в текущий член архива. † |

**Тип результата LMX:** `int`.

```c
extern int ZEXPORT zipWriteInFileInZip ( zipFile file , const void * buf , unsigned len )
```

То же, что zipOpenNewFileInZip4, за исключением versionMadeBy: значение для версии, созданной по field flag: значение для field flag (будет добавлена информация об уровне сжатия)

**Нативный результат:** `int`.

**Форма вызова [`zipWriteInFileInZip`](../archive.lm2#L11593):**

```lm2
archive\minizip\zipWriteInFileInZip(input_file input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [zip.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=ru#line-1628)

Источник: [zip.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L308) · [zip.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L315)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)
