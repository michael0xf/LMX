# xlsxio:minizip — справка по методам

Закреплённая версия исходников: `classic MiniZip 1.1 Zip64 as shipped in zlib 1.4`. Лицензия: Zlib AND Info-ZIP.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_543c76eec78cad8d"></a>
## `call_zopen64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pfilefunc` | `const zlib_filefunc64_32_def *` | Параметр исходного C-объявления. |
| `filename` | `const void *` | Параметр исходного C-объявления. |
| `mode` | `int` | Параметр исходного C-объявления. |

```c
voidpf call_zopen64 ( const zlib_filefunc64_32_def * pfilefunc , const void * filename , int mode )
```

#define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

В Дарвине и, возможно, в других вариантах BSD off_t представляет собой битовое значение 64, поэтому нет необходимости в специальных битовых function 64.

**Native result:** `voidpf`.

**Форма вызова:**

```lm2
archive\minizip\call_zopen64(pfilefunc := input_pfilefunc; filename := input_filename; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ioapi.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.c#L18) · [ioapi.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L165) · [ioapi.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L169)


<a id="method-capi_ec8ac7575e83e714"></a>
## `call_zseek64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pfilefunc` | `const zlib_filefunc64_32_def *` | Параметр исходного C-объявления. |
| `filestream` | `voidpf` | Параметр исходного C-объявления. |
| `offset` | `ZPOS64_T` | Параметр исходного C-объявления. |
| `origin` | `int` | Параметр исходного C-объявления. |

```c
long call_zseek64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream , ZPOS64_T offset , int origin )
```

**Native result:** `long`.

**Форма вызова:**

```lm2
archive\minizip\call_zseek64(pfilefunc := input_pfilefunc; filestream := input_filestream; offset := input_offset; origin := input_origin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ioapi.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b1f2f90001348d1"></a>
## `call_ztell64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pfilefunc` | `const zlib_filefunc64_32_def *` | Параметр исходного C-объявления. |
| `filestream` | `voidpf` | Параметр исходного C-объявления. |

```c
ZPOS64_T call_ztell64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream )
```

**Native result:** `ZPOS64_T`.

**Форма вызова:**

```lm2
archive\minizip\call_ztell64(pfilefunc := input_pfilefunc; filestream := input_filestream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ioapi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f85d4a1843b7361c"></a>
## `fill_fopen64_filefunc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pzlib_filefunc_def` | `zlib_filefunc64_def *` | Параметр исходного C-объявления. |

```c
void fill_fopen64_filefunc ( zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\minizip\fill_fopen64_filefunc(pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ioapi.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36a8aa57a3417ebf"></a>
## `fill_fopen_filefunc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pzlib_filefunc_def` | `zlib_filefunc_def *` | Параметр исходного C-объявления. |

```c
void fill_fopen_filefunc ( zlib_filefunc_def * pzlib_filefunc_def )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\minizip\fill_fopen_filefunc(pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ioapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bd14a0bfea4b759"></a>
## `fill_zlib_filefunc64_32_def_from_filefunc32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_filefunc64_32` | `zlib_filefunc64_32_def *` | Параметр исходного C-объявления. |
| `p_filefunc32` | `const zlib_filefunc_def *` | Параметр исходного C-объявления. |

```c
void fill_zlib_filefunc64_32_def_from_filefunc32 ( zlib_filefunc64_32_def * p_filefunc64_32 , const zlib_filefunc_def * p_filefunc32 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(p_filefunc64_32 := input_p_filefunc64_32; p_filefunc32 := input_p_filefunc32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ioapi.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L173)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e62997b436c6391e"></a>
## `unzClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzClose ( unzFile file )
```

Откройте Zip-файл, например unz64Open, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

Закройте ZipFile, открытый с помощью unzOpen.
Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose.
верните UNZ_OK, если проблем нет.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzClose(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L663) · [unzip.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L194) · [unzip.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L199)


<a id="method-capi_060bf366faa7d41b"></a>
## `unzCloseCurrentFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzCloseCurrentFile ( unzFile file )
```

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия. Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzCloseCurrentFile(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1863) · [unzip.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L369) · [unzip.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L379)


<a id="method-capi_658d1495b170d3e4"></a>
## `unzGetCurrentFileInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `pfile_info` | `unz_file_info *` | Параметр исходного C-объявления. |
| `szFileName` | `char *` | Параметр исходного C-объявления. |
| `fileNameBufferSize` | `uLong` | Параметр исходного C-объявления. |
| `extraField` | `void *` | Параметр исходного C-объявления. |
| `extraFieldBufferSize` | `uLong` | Параметр исходного C-объявления. |
| `szComment` | `char *` | Параметр исходного C-объявления. |
| `commentBufferSize` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetCurrentFileInfo ( unzFile file , unz_file_info * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetCurrentFileInfo(file := input_file; pfile_info := input_pfile_info; szFileName := input_szFileName; fileNameBufferSize := input_fileNameBufferSize; extraField := input_extraField; extraFieldBufferSize := input_extraFieldBufferSize; szComment := input_szComment; commentBufferSize := input_commentBufferSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L298)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4570cbb5862b97d"></a>
## `unzGetCurrentFileInfo64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `pfile_info` | `unz_file_info64 *` | Параметр исходного C-объявления. |
| `szFileName` | `char *` | Параметр исходного C-объявления. |
| `fileNameBufferSize` | `uLong` | Параметр исходного C-объявления. |
| `extraField` | `void *` | Параметр исходного C-объявления. |
| `extraFieldBufferSize` | `uLong` | Параметр исходного C-объявления. |
| `szComment` | `char *` | Параметр исходного C-объявления. |
| `commentBufferSize` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetCurrentFileInfo64 ( unzFile file , unz_file_info64 * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetCurrentFileInfo64(file := input_file; pfile_info := input_pfile_info; szFileName := input_szFileName; fileNameBufferSize := input_fileNameBufferSize; extraField := input_extraField; extraFieldBufferSize := input_extraFieldBufferSize; szComment := input_szComment; commentBufferSize := input_commentBufferSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1003) · [unzip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L289)


<a id="method-capi_fa8be89d24bf47e5"></a>
## `unzGetCurrentFileZStreamPos64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern ZPOS64_T ZEXPORT unzGetCurrentFileZStreamPos64 ( unzFile file )
```

Дополнение для GDAL : START

**Native result:** `ZPOS64_T`.

**Форма вызова:**

```lm2
archive\minizip\unzGetCurrentFileZStreamPos64(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1522) · [unzip.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L325) · [unzip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L327)


<a id="method-capi_33db17ed768f4f15"></a>
## `unzGetFilePos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `file_pos` | `unz_file_pos *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetFilePos(file := input_file; file_pos := input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96ab2e37489b222f"></a>
## `unzGetFilePos64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `file_pos` | `unz64_file_pos *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetFilePos64 ( unzFile file , unz64_file_pos * file_pos )
```

typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset в файле ZPOS64_T num_of_file; // # файла } unz_file_pos;

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetFilePos64(file := input_file; file_pos := input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1178) · [unzip.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L279)


<a id="method-capi_e1c12f37dd13b9a3"></a>
## `unzGetGlobalComment`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `szComment` | `char *` | Параметр исходного C-объявления. |
| `uSizeBuf` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetGlobalComment ( unzFile file , char * szComment , uLong uSizeBuf )
```

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

Получите глобальную string комментария ZipFile в buffer szComment.
uSizeBuf — размер buffer szComment.
вернуть количество скопированных byte или error code <0

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetGlobalComment(file := input_file; szComment := input_szComment; uSizeBuf := input_uSizeBuf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1908) · [unzip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L211) · [unzip.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L217)


<a id="method-capi_b6d41243e73d8c91"></a>
## `unzGetGlobalInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `pglobal_info` | `unz_global_info *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetGlobalInfo ( unzFile file , unz_global_info * pglobal_info )
```

Закройте ZipFile, открытый с помощью unzOpen. Если внутри .Zip есть файлы, открытые с помощью unzOpenCurrentFile (см. ниже), эти файлы необходимо закрыть с помощью unzCloseCurrentFile перед вызовом unzClose. верните UNZ_OK, если проблем нет.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetGlobalInfo(file := input_file; pglobal_info := input_pglobal_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L200) · [unzip.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L206)


<a id="method-capi_466001e5c810b993"></a>
## `unzGetGlobalInfo64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `pglobal_info` | `unz_global_info64 *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetGlobalInfo64 ( unzFile file , unz_global_info64 * pglobal_info )
```

Запишите информацию о ZipFile в structure *pglobal_info. Никакой подготовки конструкции не требуется, верните UNZ_OK, если проблем нет.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetGlobalInfo64(file := input_file; pglobal_info := input_pglobal_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L683) · [unzip.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L209)


<a id="method-capi_0b2b96eeee1a3952"></a>
## `unzGetLocalExtrafield`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `buf` | `voidp` | Параметр исходного C-объявления. |
| `len` | `unsigned` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGetLocalExtrafield ( unzFile file , voidp buf , unsigned len )
```

вернуть 1, если был достигнут конец файла, 0 в другом месте

Прочитать дополнительное field из текущего файла (открытого unzOpenCurrentFile). Это версия дополнительного field с локальным заголовком (иногда в версии с локальным заголовком содержится больше информации, чем в центральном заголовке).

если buf==NULL, он возвращает размер локального дополнительного field, которое можно прочитать

если buf!=NULL, len — размер buffer, дополнительный заголовок копируется в buf.
return value — это количество byte, скопированных в buf, или (если <0) error code.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGetLocalExtrafield(file := input_file; buf := input_buf; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1808) · [unzip.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L407) · [unzip.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L411)


<a id="method-capi_f620c092b8f55548"></a>
## `unzGetOffset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern uLong ZEXPORT unzGetOffset ( unzFile file )
```

**Native result:** `uLong`.

**Форма вызова:**

```lm2
archive\minizip\unzGetOffset(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L431)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_696813c9ed34092e"></a>
## `unzGetOffset64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern ZPOS64_T ZEXPORT unzGetOffset64 ( unzFile file )
```

Получить текущее offset файла

Дополнения RX '2004

**Native result:** `ZPOS64_T`.

**Форма вызова:**

```lm2
archive\minizip\unzGetOffset64(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1939) · [unzip.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L429) · [unzip.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L430)


<a id="method-capi_0032e1989976e501"></a>
## `unzGoToFilePos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `file_pos` | `unz_file_pos *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGoToFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGoToFilePos(file := input_file; file_pos := input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L269)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84bd2d59413cb3ba"></a>
## `unzGoToFilePos64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `file_pos` | `const unz64_file_pos *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGoToFilePos64 ( unzFile file , const unz64_file_pos * file_pos )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGoToFilePos64(file := input_file; file_pos := input_file_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0f4c7de13fd12e0"></a>
## `unzGoToFirstFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGoToFirstFile ( unzFile file )
```

Пакет распаковки позволяет просматривать каталог zip-файла.

Установите текущий файл zip-файла в качестве первого файла.
верните UNZ_OK, если проблем нет.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGoToFirstFile(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1056) · [unzip.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L228) · [unzip.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L230)


<a id="method-capi_a7d25b7166257f0e"></a>
## `unzGoToNextFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzGoToNextFile ( unzFile file )
```

Установите текущий файл zip-файла в качестве первого файла. верните UNZ_OK, если проблем нет.

Установите текущий файл zip-файла на следующий файл.
верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzGoToNextFile(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1075) · [unzip.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L231) · [unzip.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L236)


<a id="method-capi_66e0e9bcdded63f0"></a>
## `unzLocateFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `szFileName` | `const char *` | Параметр исходного C-объявления. |
| `iCaseSensitivity` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzLocateFile ( unzFile file , const char * szFileName , int iCaseSensitivity )
```

Установите текущий файл zip-файла на следующий файл. верните UNZ_OK, если проблем нет, верните UNZ_END_OF_LIST_OF_FILE, если фактический файл был самым последним.

Попробуйте найти файл szFileName в zip-файле.
Значение iCaseSensitivity см. в unzStringFileNameCompare.

**Результат:** UNZ_OK, если файл найден. Он становится текущим файлом.
UNZ_END_OF_LIST_OF_FILE, если файл не найден

**Форма вызова:**

```lm2
archive\minizip\unzLocateFile(file := input_file; szFileName := input_szFileName; iCaseSensitivity := input_iCaseSensitivity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1104) · [unzip.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L237) · [unzip.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L243)


<a id="method-capi_7ffb05db4a74ddd6"></a>
## `unzOpen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
extern unzFile ZEXPORT unzOpen ( const char * path )
```

Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

**Native result:** `unzFile`.

**Форма вызова:**

```lm2
archive\minizip\unzOpen(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L157) · [unzip.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L167)


<a id="method-capi_26f05af6945b412b"></a>
## `unzOpen2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const char *` | Параметр исходного C-объявления. |
| `pzlib_filefunc_def` | `zlib_filefunc_def *` | Параметр исходного C-объявления. |

```c
extern unzFile ZEXPORT unzOpen2 ( const char * path , zlib_filefunc_def * pzlib_filefunc_def )
```

Откройте ZIP-файл. путь содержит полное имя пути (например, на компьютере Windows XP "c:\\zlib\\zlib113.zip" или на компьютере Unix "zlib/zlib113.zip". Если zip-файл не может быть открыт (файл не существует или недействителен), return value является NULL. В противном случае return value является handle unzFile, который можно использовать с другой function этот пакет распаковки "64" принимает константный pointer void*, поскольку путь — это просто значение, передаваемое callback open64_file_func. В Windows, если UNICODE определен с использованием fill_fopen64_filefunc, путь представляет собой pointer на широкую string в Юникоде (LPCTSTR). LPCWSTR), поэтому const char* не описывает реальность

**Native result:** `unzFile`.

**Форма вызова:**

```lm2
archive\minizip\unzOpen2(path := input_path; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L169) · [unzip.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L185)


<a id="method-capi_0cef6383b6d85974"></a>
## `unzOpen2_64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const void *` | Параметр исходного C-объявления. |
| `pzlib_filefunc_def` | `zlib_filefunc64_def *` | Параметр исходного C-объявления. |

```c
extern unzFile ZEXPORT unzOpen2_64 ( const void * path , zlib_filefunc64_def * pzlib_filefunc_def )
```

Откройте zip-файл, например unzOpen, но предоставьте набор файлов низкого уровня API для чтения/записи zip-файла (см. ioapi.h).

**Native result:** `unzFile`.

**Форма вызова:**

```lm2
archive\minizip\unzOpen2_64(path := input_path; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L187) · [unzip.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L192)


<a id="method-capi_df6cfdd7f86c6f30"></a>
## `unzOpen64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const void *` | Параметр исходного C-объявления. |

```c
extern unzFile ZEXPORT unzOpen64 ( const void * path )
```

**Native result:** `unzFile`.

**Форма вызова:**

```lm2
archive\minizip\unzOpen64(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92019bb2d44087d9"></a>
## `unzOpenCurrentFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzOpenCurrentFile ( unzFile file )
```

для чтения содержимого текущего zip-файла вы можете открыть его, прочитать из него данные и закрыть (вы можете закрыть его перед чтением всего файла)

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzOpenCurrentFile(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L333) · [unzip.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L337)


<a id="method-capi_4bb39c54ace803a6"></a>
## `unzOpenCurrentFile2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `method` | `int *` | Параметр исходного C-объявления. |
| `level` | `int *` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzOpenCurrentFile2 ( unzFile file , int * method , int * level , int raw )
```

Открыть для чтения данных текущий файл в zip-архиве. пароль — это зашифрованный пароль. Если ошибок нет, return value — UNZ_OK.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzOpenCurrentFile2(file := input_file; method := input_method; level := input_level; raw := input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L345) · [unzip.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L351)


<a id="method-capi_783ed20d27140428"></a>
## `unzOpenCurrentFile3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `method` | `int *` | Параметр исходного C-объявления. |
| `level` | `int *` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |
| `password` | `const char *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzOpenCurrentFile3 ( unzFile file , int * method , int * level , int raw , const char * password )
```

То же, что и unzOpenCurrentFile, но открыть файл для чтения в необработанном виде (не распаковать). Если method raw==1 получит method сжатия, *level получит уровень сжатия. Примечание: вы можете установить parameter уровня как NULL (если вам не нужен известный уровень, но вы CANNOT установите parameter method как NULL

Открыть для чтения данных текущий файл в zip-архиве.
Если ошибок нет и файл открыт, return value — UNZ_OK.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzOpenCurrentFile3(file := input_file; method := input_method; level := input_level; raw := input_raw; password := input_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1336) · [unzip.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L355) · [unzip.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L364)


<a id="method-capi_ef97593434351b20"></a>
## `unzOpenCurrentFilePassword`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `password` | `const char *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzOpenCurrentFilePassword ( unzFile file , const char * password )
```

Открыть для чтения данных текущий файл в zip-архиве. Если ошибок нет, return value — UNZ_OK.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzOpenCurrentFilePassword(file := input_file; password := input_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L338) · [unzip.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L343)


<a id="method-capi_09af489c1808d665"></a>
## `unzReadCurrentFile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `buf` | `voidp` | Параметр исходного C-объявления. |
| `len` | `unsigned` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzReadCurrentFile ( unzFile file , voidp buf , unsigned len )
```

Закройте файл в zip-архиве, открытый с помощью unzOpenCurrentFile. Верните UNZ_CRCERROR, если весь файл был прочитан, но CRC не подходит.

Чтение byte из текущего файла.
buf содержит buffer, в который должны быть скопированы данные, размером с buf.

вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzReadCurrentFile(file := input_file; buf := input_buf; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1539) · [unzip.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L380) · [unzip.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L385)


<a id="method-capi_8eee807b56a7a573"></a>
## `unzRepair`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `const char *` | файл для восстановления |
| `fileOut` | `const char *` | выходной файл после восстановления |
| `fileOutTmp` | `const char *` | имя временного файла, используемое для восстановления |
| `nRecovered` | `uLong *` | Параметр исходного C-объявления. |
| `bytesRecovered` | `uLong *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzRepair ( const char * file , const char * fileOut , const char * fileOutTmp , uLong * nRecovered , uLong * bytesRecovered )
```

Восстановить файл ZIP (отсутствует центральный каталог)

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzRepair(file := input_file; fileOut := input_fileOut; fileOutTmp := input_fileOutTmp; nRecovered := input_nRecovered; bytesRecovered := input_bytesRecovered)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mztools.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L20) · [mztools.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L25)


<a id="method-capi_7168f26e441cb5a5"></a>
## `unzSetOffset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `pos` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzSetOffset ( unzFile file , uLong pos )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzSetOffset(file := input_file; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L435)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97d995308904cca8"></a>
## `unzSetOffset64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |
| `pos` | `ZPOS64_T` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzSetOffset64 ( unzFile file , ZPOS64_T pos )
```

Установить текущее offset файла

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzSetOffset64(file := input_file; pos := input_pos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L433) · [unzip.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L434)


<a id="method-capi_7663e78276659375"></a>
## `unzStringFileNameCompare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fileName1` | `const char *` | Параметр исходного C-объявления. |
| `fileName2` | `const char *` | Параметр исходного C-объявления. |
| `iCaseSensitivity` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzStringFileNameCompare ( const char * fileName1 , const char * fileName2 , int iCaseSensitivity )
```

Сравните два имени файла (fileName1,fileName2). Если iCaseSensitivity = 1, comparison чувствителен к регистру (например, strcmp) Если iCaseSensitivity = 2, comparison не чувствителен к регистру (например, strcmpi или strcasecmp) Если iCaseSensitivity = 0, чувствительность к регистру используется по умолчанию в вашей операционной системе (например, 1 в Unix, 2 в Windows)

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzStringFileNameCompare(fileName1 := input_fileName1; fileName2 := input_fileName2; iCaseSensitivity := input_iCaseSensitivity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L292) · [unzip.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L154)


<a id="method-capi_1ee9a514ffe55428"></a>
## `unzeof`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT unzeof ( unzFile file )
```

Укажите текущую позицию в несжатых данных

вернуть 1, если был достигнут конец файла, 0 в другом месте

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\unzeof(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1786) · [unzip.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L402) · [unzip.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L406)


<a id="method-capi_77e0ca4e49272a13"></a>
## `unztell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern z_off_t ZEXPORT unztell ( unzFile file )
```

Чтение byte из текущего файла (открытого unzOpenCurrentFile), buf содержит buffer, куда необходимо скопировать данные, размером len.

вернуть количество скопированных byte, если скопированы некоторые byte, вернуть 0, если был достигнут конец файла, вернуть <0 с error code, если есть ошибка (UNZ_ERRNO для ошибки IO или ошибка zLib для ошибки распаковки)

Укажите текущую позицию в несжатых данных

**Native result:** `z_off_t`.

**Форма вызова:**

```lm2
archive\minizip\unztell(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1753) · [unzip.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L388) · [unzip.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L399)


<a id="method-capi_3cab8238d2b9846a"></a>
## `unztell64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `unzFile` | Параметр исходного C-объявления. |

```c
extern ZPOS64_T ZEXPORT unztell64 ( unzFile file )
```

**Native result:** `ZPOS64_T`.

**Форма вызова:**

```lm2
archive\minizip\unztell64(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [unzip.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L401)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_117b749d313fa3eb"></a>
## `zipAlreadyThere`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `name` | `char const *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipAlreadyThere ( zipFile file , char const * name )
```

Верните 0, если имя еще не находится в центральном каталоге, 1, если оно есть, -1, если центральный каталог недействителен, -2, если недостаточно memory, или ZIP_PARAMERROR, если файл NULL.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipAlreadyThere(file := input_file; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L467) · [zip.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L335)


<a id="method-capi_b6ce2a1878178583"></a>
## `zipClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `global_comment` | `const char *` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipClose ( zipFile file , const char * global_comment )
```

Закройте текущий файл в zip-файле, для файла, открытого с parameter raw=1 в zipOpenNewFileInZip2 uncompressed_size  и crc32 являются значениями для несжатого размера.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipClose(file := input_file; global_comment := input_global_comment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L341) · [zip.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L347)


<a id="method-capi_ba5531c475088d1b"></a>
## `zipCloseFileInZip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipCloseFileInZip ( zipFile file )
```

Записать данные в zip-файл

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipCloseFileInZip(file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L318) · [zip.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L322)


<a id="method-capi_33523d0cb3332d3e"></a>
## `zipCloseFileInZipRaw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `uncompressed_size` | `uLong` | Параметр исходного C-объявления. |
| `crc32` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipCloseFileInZipRaw ( zipFile file , uLong uncompressed_size , uLong crc32 )
```

Закройте текущий файл в zip-файле

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipCloseFileInZipRaw(file := input_file; uncompressed_size := input_uncompressed_size; crc32 := input_crc32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L323) · [zip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L327)


<a id="method-capi_cbfb00ff16015f23"></a>
## `zipCloseFileInZipRaw64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `uncompressed_size` | `ZPOS64_T` | Параметр исходного C-объявления. |
| `crc32` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipCloseFileInZipRaw64 ( zipFile file , ZPOS64_T uncompressed_size , uLong crc32 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipCloseFileInZipRaw64(file := input_file; uncompressed_size := input_uncompressed_size; crc32 := input_crc32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L331)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1cd9d54730ac100a"></a>
## `zipOpen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pathname` | `const char *` | Параметр исходного C-объявления. |
| `append` | `int` | Параметр исходного C-объявления. |

```c
extern zipFile ZEXPORT zipOpen ( const char * pathname , int append )
```

**Native result:** `zipFile`.

**Форма вызова:**

```lm2
archive\minizip\zipOpen(pathname := input_pathname; append := input_append)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6d33797337cf63e"></a>
## `zipOpen2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pathname` | `const char *` | Параметр исходного C-объявления. |
| `append` | `int` | Параметр исходного C-объявления. |
| `globalcomment` | `zipcharpc *` | Параметр исходного C-объявления. |
| `pzlib_filefunc_def` | `zlib_filefunc_def *` | Параметр исходного C-объявления. |

```c
extern zipFile ZEXPORT zipOpen2 ( const char * pathname , int append , zipcharpc * globalcomment , zlib_filefunc_def * pzlib_filefunc_def )
```

Примечание. В zip-файле нет function удаления. Если вы хотите удалить файл в zip-файл, вы должны открыть zip-файл и создать другой. Конечно, вы можете использовать чтение и запись RAW, чтобы скопировать файл, который вы не хотели удалять.

**Native result:** `zipFile`.

**Форма вызова:**

```lm2
archive\minizip\zipOpen2(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L133) · [zip.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L138)


<a id="method-capi_178e1f0e96ece663"></a>
## `zipOpen2_64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pathname` | `const void *` | Параметр исходного C-объявления. |
| `append` | `int` | Параметр исходного C-объявления. |
| `globalcomment` | `zipcharpc *` | Параметр исходного C-объявления. |
| `pzlib_filefunc_def` | `zlib_filefunc64_def *` | Параметр исходного C-объявления. |

```c
extern zipFile ZEXPORT zipOpen2_64 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `zipFile`.

**Форма вызова:**

```lm2
archive\minizip\zipOpen2_64(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f83ead02103c95db"></a>
## `zipOpen3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pathname` | `const void *` | Параметр исходного C-объявления. |
| `append` | `int` | Параметр исходного C-объявления. |
| `globalcomment` | `zipcharpc *` | Параметр исходного C-объявления. |
| `pzlib_filefunc64_32_def` | `zlib_filefunc64_32_def *` | Параметр исходного C-объявления. |

```c
extern zipFile ZEXPORT zipOpen3 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_32_def * pzlib_filefunc64_32_def )
```

**Native result:** `zipFile`.

**Форма вызова:**

```lm2
archive\minizip\zipOpen3(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc64_32_def := input_pzlib_filefunc64_32_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88278fe620d004fc"></a>
## `zipOpen64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pathname` | `const void *` | Параметр исходного C-объявления. |
| `append` | `int` | Параметр исходного C-объявления. |

```c
extern zipFile ZEXPORT zipOpen64 ( const void * pathname , int append )
```

**Native result:** `zipFile`.

**Форма вызова:**

```lm2
archive\minizip\zipOpen64(pathname := input_pathname; append := input_append)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a03b01b20c55bee"></a>
## `zipOpenNewFileInZip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84de1cc0699c54b6"></a>
## `zipOpenNewFileInZip2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | имя файла в zip (если будет использоваться NULL, '-'  без кавычек) |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip2 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw )
```

Откройте файл в ZIP для записи. zipfi содержат дополнительную информацию, если extrafield_local!=NULL и size_extrafield_local>0, extrafield_local содержит данные дополнительных полей для локального заголовка, если extrafield_global!=NULL и size_extrafield_global>0, extrafield_global содержит данные дополнительных полей для глобального заголовка size_extrafield_local и size_extrafield_global ограничены 65535 по format или меньше, в зависимости от наличия подполей Zip64 - size_extrafield_local необходимо оставить место для 20-байтового подполя Zip64, если zip64 истинно, и size_extrafield_global необходимо оставить место для байтового подполя 12 - 28 Zip64 на случай, если offset или длина превышает 2^32-1 if comment != NULL, комментарий содержит method string комментария, содержащий method сжатия (0 для хранилища, Уровень Z_DEFLATED для дефляции) содержит уровень сжатия (может быть Z_DEFAULT_COMPRESSION). Для zip64 устанавливается значение 1, если в заголовок локального файла необходимо добавить блок расширенной информации zip64. это должен быть '1', если несжатый размер >= 0xffffffff.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip2(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L176) · [zip.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L198)


<a id="method-capi_5075e2554c4099b3"></a>
## `zipOpenNewFileInZip2_64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |
| `zip64` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip2_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int zip64 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip2_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; zip64 := input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a60ca66d565f827"></a>
## `zipOpenNewFileInZip3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |
| `windowBits` | `int` | Параметр исходного C-объявления. |
| `memLevel` | `int` | Параметр исходного C-объявления. |
| `strategy` | `int` | Параметр исходного C-объявления. |
| `password` | `const char *` | Параметр исходного C-объявления. |
| `crcForCrypting` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip3 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting )
```

То же, что и zipOpenNewFileInZip, за исключением того, что если raw=1, мы записываем необработанный файл.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip3(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L223) · [zip.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L227)


<a id="method-capi_7534e31f1393b419"></a>
## `zipOpenNewFileInZip3_64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |
| `windowBits` | `int` | Параметр исходного C-объявления. |
| `memLevel` | `int` | Параметр исходного C-объявления. |
| `strategy` | `int` | Параметр исходного C-объявления. |
| `password` | `const char *` | Параметр исходного C-объявления. |
| `crcForCrypting` | `uLong` | Параметр исходного C-объявления. |
| `zip64` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip3_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , int zip64 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip3_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; zip64 := input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a19b90f198dc304"></a>
## `zipOpenNewFileInZip4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |
| `windowBits` | `int` | Параметр исходного C-объявления. |
| `memLevel` | `int` | Параметр исходного C-объявления. |
| `strategy` | `int` | Параметр исходного C-объявления. |
| `password` | `const char *` | пароль шифрования (NULL для отсутствия шифрования) |
| `crcForCrypting` | `uLong` | crc файла для сжатия (необходим для шифрования) |
| `versionMadeBy` | `uLong` | Параметр исходного C-объявления. |
| `flagBase` | `uLong` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip4 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase )
```

То же, что zipOpenNewFileInZip2, за исключением windowBits,memLevel,,strategy: см. стратегию parameter в deflateInit2.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip4(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; versionMadeBy := input_versionMadeBy; flagBase := input_flagBase)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L262) · [zip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L269)


<a id="method-capi_3ef6beb11dd92c2a"></a>
## `zipOpenNewFileInZip4_64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `raw` | `int` | Параметр исходного C-объявления. |
| `windowBits` | `int` | Параметр исходного C-объявления. |
| `memLevel` | `int` | Параметр исходного C-объявления. |
| `strategy` | `int` | Параметр исходного C-объявления. |
| `password` | `const char *` | Параметр исходного C-объявления. |
| `crcForCrypting` | `uLong` | Параметр исходного C-объявления. |
| `versionMadeBy` | `uLong` | Параметр исходного C-объявления. |
| `flagBase` | `uLong` | Параметр исходного C-объявления. |
| `zip64` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip4_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase , int zip64 )
```

Примечание. При записи RAW расширенную информацию ZIP64 в extrafield_local и extrafield_global необходимо удалить перед вызовом этой function, это можно сделать с помощью zipRemoveExtraInfoBlock.

Здесь это не делается, потому что тогда нам нужно перераспределить новый buffer, поскольку parameter являются 'const', и я хочу свести к минимуму ненужные выделения.

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip4_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; versionMadeBy := input_versionMadeBy; flagBase := input_flagBase; zip64 := input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L1267) · [zip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L289)


<a id="method-capi_780c5fa16b887faa"></a>
## `zipOpenNewFileInZip64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `zipfi` | `const zip_fileinfo *` | Параметр исходного C-объявления. |
| `extrafield_local` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_local` | `uInt` | Параметр исходного C-объявления. |
| `extrafield_global` | `const void *` | Параметр исходного C-объявления. |
| `size_extrafield_global` | `uInt` | Параметр исходного C-объявления. |
| `comment` | `const char *` | Параметр исходного C-объявления. |
| `method` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `zip64` | `int` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipOpenNewFileInZip64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int zip64 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipOpenNewFileInZip64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; zip64 := input_zip64)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23b4d34b529f338e"></a>
## `zipRemoveExtraInfoBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pData` | `char *` | Параметр исходного C-объявления. |
| `dataLen` | `int *` | Параметр исходного C-объявления. |
| `sHeader` | `short` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipRemoveExtraInfoBlock ( char * pData , int * dataLen , short sHeader )
```

Закройте zip-файл

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipRemoveExtraInfoBlock(pData := input_pData; dataLen := input_dataLen; sHeader := input_sHeader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L349) · [zip.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L354)


<a id="method-capi_47af86519d9a5e47"></a>
## `zipWriteInFileInZip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `zipFile` | Параметр исходного C-объявления. |
| `buf` | `const void *` | Параметр исходного C-объявления. |
| `len` | `unsigned` | Параметр исходного C-объявления. |

```c
extern int ZEXPORT zipWriteInFileInZip ( zipFile file , const void * buf , unsigned len )
```

То же, что zipOpenNewFileInZip4, за исключением versionMadeBy: значение для версии, созданной по field flag: значение для field flag (будет добавлена информация об уровне сжатия)

**Native result:** `int`.

**Форма вызова:**

```lm2
archive\minizip\zipWriteInFileInZip(file := input_file; buf := input_buf; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [zip.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L308) · [zip.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L315)
