# storage_extra:fatfs — справка по методам

Закреплённая версия исходников: `R0.16 + official patch 1 + patch 2 (2026-07-10) + official compact Unicode source`. Лицензия: LicenseRef-FatFs-ChaN.

<a id="example"></a>
## Пример на LMX · `f_read`

Файл FatFs содержит три байта `LMX`. С начала файла запросим четыре байта, предоставив буфер этого размера и место для счётчика.

```lm2
ReadShortFile:
    @fs\fatfs\FIL: file
    @: buffer
    @fs\fatfs\UINT: bytesRead
    return: fs\fatfs\FRESULT
    run:
        fs\fatfs\UINT: capacity := 4
        return: fs\fatfs\f_read(file buffer capacity bytesRead)
```

Код `FR_OK` (0) подтверждает успех. В `bytesRead` записано 3, потому что достигнут конец файла. Обрабатывать следует только эти три байта.

[`f_read`](#method-capi_59fbb6e1ff4223b9)

## Практические примеры

- [Сохранить файл FAT на диске в памяти](#scenario-more_data_fatfs_memory_disk)

## Примеры вызовов

[`f_close`](#worked-capi_40d9de916f340e83)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_294fd1e9db8023cd"></a>
## `disk_initialize`

Прототипы function управления дисками

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive, определяющий drive. |

**Тип результата LMX:** `DSTATUS`.

```c
DSTATUS disk_initialize ( BYTE pdrv )
```

**Нативный результат:** `DSTATUS`.

**Форма вызова `disk_initialize`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C:** [diskio.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-65)

Источник: [diskio.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-26) · [Описание LMX: storage_extra_fatfs.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-46) · [diskio.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-29) · [Описание LMX: storage_extra_fatfs.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-46) · [diskio.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-66)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f3e0a702e5211500"></a>
## `disk_ioctl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive (от 0). |
| `cmd` | `BYTE` | Control code. |
| `buff` | `@` | Buffer для передачи/получения control data. |

**Тип результата LMX:** `DRESULT`.

```c
DRESULT disk_ioctl ( BYTE pdrv , BYTE cmd , void * buff )
```

**Нативный результат:** `DRESULT`.

**Форма вызова `disk_ioctl`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C:** [diskio.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-202)

Источник: [diskio.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-33) · [Описание LMX: storage_extra_fatfs.lmx:47](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-47) · [diskio.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-205) · [diskio.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-204) · [diskio.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-203)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_53c49a3680375bd3"></a>
## `disk_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive, определяющий drive. |
| `buff` | `@BYTE` | Data buffer для прочитанных данных. |
| `sector` | `LBA_t` | Начальный sector в LBA. |
| `count` | `UINT` | Число sectors для чтения. |

**Тип результата LMX:** `DRESULT`.

```c
DRESULT disk_read ( BYTE pdrv , BYTE * buff , LBA_t sector , UINT count )
```

**Нативный результат:** `DRESULT`.

**Форма вызова `disk_read`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C:** [diskio.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-103)

Источник: [diskio.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-31) · [Описание LMX: storage_extra_fatfs.lmx:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-48) · [diskio.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-105) · [diskio.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-107) · [diskio.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-104) · [diskio.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-106)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0445fa7edc9e5266"></a>
## `disk_status`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive, определяющий drive. |

**Тип результата LMX:** `DSTATUS`.

```c
DSTATUS disk_status ( BYTE pdrv )
```

**Нативный результат:** `DSTATUS`.

**Форма вызова `disk_status`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C:** [diskio.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-27)

Источник: [diskio.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-30) · [Описание LMX: storage_extra_fatfs.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-49) · [diskio.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-28)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_7de8397035465e24"></a>
## `disk_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive, определяющий drive. |
| `buff` | `const: @BYTE` | Записываемые данные. |
| `sector` | `LBA_t` | Начальный sector в LBA. |
| `count` | `UINT` | Число sectors для записи. |

**Тип результата LMX:** `DRESULT`.

```c
DRESULT disk_write ( BYTE pdrv , const BYTE * buff , LBA_t sector , UINT count )
```

**Нативный результат:** `DRESULT`.

**Форма вызова `disk_write`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C:** [diskio.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-153)

Источник: [diskio.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=ru#line-32) · [Описание LMX: storage_extra_fatfs.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-50) · [diskio.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-155) · [diskio.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-157) · [diskio.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-154) · [diskio.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-156)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f577d9c0633b09c8"></a>
## `f_chdir`

Изменить текущий каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer на directory path. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_chdir ( const TCHAR * path )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_chdir`](../fs.lm2#L1906):**

```lm2
fs\fatfs\f_chdir(input_path)
```

**Реализация C:** [ff.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4362)

Источник: [ff.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-341) · [Адаптер LMX: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1900) · [ff.c:4363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4363)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_bd2f150a1217df5d"></a>
## `f_chdrive`

Изменить текущий диск

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Устанавливаемый drive number. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_chdrive ( const TCHAR * path )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_chdrive`](../fs.lm2#L1912):**

```lm2
fs\fatfs\f_chdrive(input_path)
```

**Реализация C:** [ff.c:4340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4340)

Источник: [ff.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-342) · [Адаптер LMX: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1900) · [ff.c:4341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4341)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_cede3b1efc930057"></a>
## `f_chmod`

Изменить атрибут файла/каталога

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer на file path. |
| `attr` | `BYTE` | Attribute bits для установки/сброса. |
| `mask` | `BYTE` | Mask изменяемых attributes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_chmod ( const TCHAR * path , BYTE attr , BYTE mask )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_chmod`](../fs.lm2#L1733):**

```lm2
fs\fatfs\f_chmod(input_path input_attr input_mask)
```

**Реализация C:** [ff.c:5390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5390)

Источник: [ff.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-339) · [Адаптер LMX: fs.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1723) · [ff.c:5392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5392) · [ff.c:5393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5393) · [ff.c:5391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5391)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_40d9de916f340e83"></a>
## `f_close`

Закрыть открытый файловый object

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Открытый файл, который нужно закрыть. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_close ( FIL * fp )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_close`](../fs.lm2#L1861):**

```lm2
fs\fatfs\f_close(input_fp)
```

<a id="worked-capi_40d9de916f340e83"></a>
**Пример на LMX · `f_close`**

Соберём входные данные для `f_close` в одном описании метода.

```lm2
ReadFClose:
    @fs\fatfs\FIL: fp
    return: fs\fatfs\FRESULT
    run:
        return: fs\fatfs\f_close(fp)
```

При вызове `run` получим значение типа `FRESULT`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [ff.c:4304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4304)

Источник: [ff.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-324) · [Адаптер LMX: fs.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1855) · [ff.c:4305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4305)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_1ba4f53c16859693"></a>
## `f_closedir`

Закрыть открытый каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на directory object, который нужно закрыть. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_closedir ( DIR * dp )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_closedir`](../fs.lm2#L1850):**

```lm2
fs\fatfs\f_closedir(input_dp)
```

**Реализация C:** [ff.c:4786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4786)

Источник: [ff.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-331) · [Адаптер LMX: fs.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1844) · [ff.c:4787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4787)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_d54c3636327add94"></a>
## `f_expand`

Выделить файлу непрерывный блок

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |
| `fsz` | `FSIZE_t` | File size, до которого нужно расширить файл. |
| `opt` | `BYTE` | Operation mode: 0 — найти и подготовить, 1 — найти и выделить. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_expand ( FIL * fp , FSIZE_t fsz , BYTE opt )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_expand`](../fs.lm2#L1624):**

```lm2
fs\fatfs\f_expand(input_fp input_fsz input_opt)
```

**Реализация C:** [ff.c:5731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5731)

Источник: [ff.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-348) · [Адаптер LMX: fs.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1614) · [ff.c:5732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5732) · [ff.c:5733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5733) · [ff.c:5734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5734)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_ac57f737ccf36558"></a>
## `f_fdisk`

Разделите физический диск на несколько разделов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive. |
| `ptbl` | `const: @[]LBA_t` | Pointer на table размеров partitions. |
| `work` | `@` | Pointer на working buffer; при null используется heap memory. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_fdisk ( BYTE pdrv , const LBA_t ptbl [ ] , void * work )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_fdisk`](../fs.lm2#L1492):**

```lm2
fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
```

**Реализация C:** [ff.c:6554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6554)

Источник: [ff.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-351) · [Адаптер LMX: fs.lm2:1482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1482) · [ff.c:6555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6555) · [ff.c:6556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6556) · [ff.c:6557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6557)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_8ec1ca3dd8b399b6"></a>
## `f_findfirst`

Найти первый файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на пустой directory object. |
| `fno` | `@FILINFO` | Pointer на structure со сведениями о файле. |
| `path` | `const: @TCHAR` | Pointer на открываемую directory. |
| `pattern` | `const: @TCHAR` | Pointer на pattern для сопоставления. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_findfirst ( DIR * dp , FILINFO * fno , const TCHAR * path , const TCHAR * pattern )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_findfirst`](../fs.lm2#L1568):**

```lm2
fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
```

**Реализация C:** [ff.c:4880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4880)

Источник: [ff.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-333) · [Адаптер LMX: fs.lm2:1556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1556) · [ff.c:4881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4881) · [ff.c:4882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4882) · [ff.c:4883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4883) · [ff.c:4884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4884)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_b63876a51434d249"></a>
## `f_findnext`

Найти следующий файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на открытый directory object. |
| `fno` | `@FILINFO` | Pointer на structure со сведениями о файле. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_findnext ( DIR * dp , FILINFO * fno )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_findnext`](../fs.lm2#L1544):**

```lm2
fs\fatfs\f_findnext(input_dp input_fno)
```

**Реализация C:** [ff.c:4855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4855)

Источник: [ff.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-334) · [Адаптер LMX: fs.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1536) · [ff.c:4856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4856) · [ff.c:4857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4857)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_b164a46a855ab0ee"></a>
## `f_forward`

Пересылать данные в stream

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |
| `func` | `f_forward_func_callback` | Pointer на streaming function. |
| `btf` | `UINT` | Число пересылаемых bytes. |
| `bf` | `@UINT` | Pointer для числа пересланных bytes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_forward ( FIL * fp , UINT ( * func ) ( const BYTE * , UINT ) , UINT btf , UINT * bf )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_forward`](../fs.lm2#L1658):**

```lm2
fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
```

**Реализация C:** [ff.c:5827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5827)

Источник: [ff.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-347) · [Адаптер LMX: fs.lm2:1646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1646) · [ff.c:5831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5831) · [ff.c:5830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5830) · [ff.c:5828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5828) · [ff.c:5829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5829)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_7191cb83e00d0cab"></a>
## `f_getcwd`

Получить текущий каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buff` | `@TCHAR` | Pointer на buffer для path текущей directory. |
| `len` | `UINT` | Размер buff в единицах TCHAR. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_getcwd ( TCHAR * buff , UINT len )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_getcwd`](../fs.lm2#L1703):**

```lm2
fs\fatfs\f_getcwd(input_buff input_len)
```

**Реализация C:** [ff.c:4424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4424)

Источник: [ff.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-343) · [Адаптер LMX: fs.lm2:1695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1695) · [ff.c:4425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4425) · [ff.c:4426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4426)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_161f538904957afb"></a>
## `f_getfree`

Получить количество свободных кластеров на диске

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Номер logical drive. |
| `nclst` | `@DWORD` | Pointer на variable для возврата числа свободных clusters. |
| `fatfs` | `@@FATFS` | Pointer на pointer для возврата соответствующего filesystem object. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_getfree ( const TCHAR * path , DWORD * nclst , FATFS * * fatfs )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_getfree`](../fs.lm2#L1748):**

```lm2
fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
```

**Реализация C:** [ff.c:4944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4944)

Источник: [ff.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-344) · [Адаптер LMX: fs.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1738) · [ff.c:4947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4947) · [ff.c:4946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4946) · [ff.c:4945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4945)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_eeab82ac7969cd42"></a>
## `f_getlabel`

Получить метку тома

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Номер logical drive. |
| `label` | `@TCHAR` | Buffer для volume label. |
| `vsn` | `@DWORD` | Variable для volume serial number. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_getlabel ( const TCHAR * path , TCHAR * label , DWORD * vsn )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_getlabel`](../fs.lm2#L1789):**

```lm2
fs\fatfs\f_getlabel(input_path input_label input_vsn)
```

**Реализация C:** [ff.c:5507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5507)

Источник: [ff.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-345) · [Адаптер LMX: fs.lm2:1779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1779) · [ff.c:5509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5509) · [ff.c:5508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5508) · [ff.c:5510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5510)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0f9485a2f0b0de64"></a>
## `f_gets`

Получить string из файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buff` | `@TCHAR` | Pointer на buffer для прочитанной string. |
| `len` | `int` | Размер string buffer в элементах. |
| `fp` | `@FIL` | Pointer на file object. |

**Тип результата LMX:** `@TCHAR`.

```c
TCHAR * f_gets ( TCHAR * buff , int len , FIL * fp )
```

**Нативный результат:** `TCHAR *`.

**Форма вызова [`f_gets`](../fs.lm2#L1718):**

```lm2
fs\fatfs\f_gets(input_buff input_len input_fp)
```

**Реализация C:** [ff.c:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6594)

Источник: [ff.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-356) · [Адаптер LMX: fs.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1708) · [ff.c:6595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6595) · [ff.c:6597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6597) · [ff.c:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6596)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_52fdb19ad85e85a2"></a>
## `f_lseek`

Переместить pointer файла файлового object

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |
| `ofs` | `FSIZE_t` | Позиция file pointer от начала файла. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_lseek ( FIL * fp , FSIZE_t ofs )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_lseek`](../fs.lm2#L1609):**

```lm2
fs\fatfs\f_lseek(input_fp input_ofs)
```

**Реализация C:** [ff.c:4560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4560)

Источник: [ff.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-327) · [Адаптер LMX: fs.lm2:1601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1601) · [ff.c:4561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4561) · [ff.c:4562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4562)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_749028598b9b9a9c"></a>
## `f_mkdir`

Создать подкаталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer на directory path. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_mkdir ( const TCHAR * path )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_mkdir`](../fs.lm2#L1918):**

```lm2
fs\fatfs\f_mkdir(input_path)
```

**Реализация C:** [ff.c:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5181)

Источник: [ff.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-335) · [Адаптер LMX: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1900) · [ff.c:5182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5182)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_3ba4962843481532"></a>
## `f_mkfs`

Создайте том FAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Номер logical drive. |
| `opt` | `const: @MKFS_PARM` | Format options. |
| `work` | `@` | Pointer на working buffer; при null используются len bytes heap memory. |
| `len` | `UINT` | Размер working buffer в bytes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_mkfs ( const TCHAR * path , const MKFS_PARM * opt , void * work , UINT len )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_mkfs`](../fs.lm2#L1819):**

```lm2
fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
```

**Реализация C:** [ff.c:6048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6048)

Источник: [ff.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-350) · [Адаптер LMX: fs.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1807) · [ff.c:6052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6052) · [ff.c:6050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6050) · [ff.c:6049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6049) · [ff.c:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6051)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_3d0c9226b48a115f"></a>
## `f_mount`

Подключить/отключить логический диск

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@FATFS` | Pointer на регистрируемый filesystem object; NULL означает unmount. |
| `path` | `const: @TCHAR` | Номер logical drive для mount/unmount. |
| `opt` | `BYTE` | Mount option: 0 — отложенный mount; 1 — немедленный mount. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_mount ( FATFS * fs , const TCHAR * path , BYTE opt )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_mount`](../fs.lm2#L1596):**

```lm2
fs\fatfs\f_mount(input_fs input_path input_opt)
```

**Реализация C:** [ff.c:3744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3744)

Источник: [ff.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-349) · [Адаптер LMX: fs.lm2:1586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1586) · [ff.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3745) · [ff.c:3747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3747) · [ff.c:3746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3746)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_9e5d0e73fde725df"></a>
## `f_open`

Открыть или создать файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на пустой file object. |
| `path` | `const: @TCHAR` | Pointer на имя файла. |
| `mode` | `BYTE` | Access mode и flags режима открытия. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_open ( FIL * fp , const TCHAR * path , BYTE mode )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_open`](../fs.lm2#L1690):**

```lm2
fs\fatfs\f_open(input_fp input_path input_mode)
```

**Реализация C:** [ff.c:3804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3804)

Источник: [ff.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-323) · [Адаптер LMX: fs.lm2:1680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1680) · [ff.c:3805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3805) · [ff.c:3807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3807) · [ff.c:3806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3806)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_8f202c6ecdab47c7"></a>
## `f_opendir`

Открыть каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на создаваемый directory object. |
| `path` | `const: @TCHAR` | Pointer на directory path. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_opendir ( DIR * dp , const TCHAR * path )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_opendir`](../fs.lm2#L1581):**

```lm2
fs\fatfs\f_opendir(input_dp input_path)
```

**Реализация C:** [ff.c:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4724)

Источник: [ff.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-330) · [Адаптер LMX: fs.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1573) · [ff.c:4725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4725) · [ff.c:4726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4726)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_2dd15c3e258451ba"></a>
## `f_printf`

Поместите форматированную string в файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |
| `str` | `const: @TCHAR` | Pointer на format string. |
| `varargs` | `[]lmx` | Необязательные arguments... |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int f_printf ( FIL * fp , const TCHAR * str , ... )
```

**Нативный результат:** `int`.

**Форма вызова `f_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [ff.c:7063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7063)

Источник: [ff.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-355) · [Описание LMX: storage_extra_fatfs.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=ru#line-73) · [ff.c:7064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7064) · [ff.c:7065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7065) · [ff.c:7066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7066)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0a164f301bf89b8c"></a>
## `f_putc`

Поместить символ в файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `TCHAR` | Выводимый character. |
| `fp` | `@FIL` | Pointer на file object. |

**Тип результата LMX:** `int`.

```c
int f_putc ( TCHAR c , FIL * fp )
```

**Нативный результат:** `int`.

**Форма вызова [`f_putc`](../fs.lm2#L1518):**

```lm2
fs\fatfs\f_putc(input_c input_fp)
```

**Реализация C:** [ff.c:6900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6900)

Источник: [ff.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-353) · [Адаптер LMX: fs.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1510) · [ff.c:6901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6901) · [ff.c:6902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6902)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_d1566d0689001688"></a>
## `f_puts`

Поместите string в файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @TCHAR` | Pointer на выводимую string. |
| `cp` | `@FIL` | Pointer на file object. |

**Тип результата LMX:** `int`.

```c
int f_puts ( const TCHAR * str , FIL * cp )
```

**Нативный результат:** `int`.

**Форма вызова [`f_puts`](../fs.lm2#L1761):**

```lm2
fs\fatfs\f_puts(input_str input_cp)
```

**Реализация C:** [ff.c:6920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6920)

Источник: [ff.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-354) · [Адаптер LMX: fs.lm2:1753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1753) · [ff.c:6922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6922) · [ff.c:6921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6921)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_59fbb6e1ff4223b9"></a>
## `f_read`

Чтение данных из файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Открытый файл для чтения. |
| `buff` | `@` | Data buffer для прочитанных данных. |
| `btr` | `UINT` | Число bytes для чтения. |
| `br` | `@UINT` | Число прочитанных bytes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_read ( FIL * fp , void * buff , UINT btr , UINT * br )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_read`](../fs.lm2#L1675):**

```lm2
fs\fatfs\f_read(input_fp input_buff input_btr input_br)
```

**Реализация C:** [ff.c:4001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4001)

Источник: [ff.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-325) · [Адаптер LMX: fs.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1663) · [ff.c:4005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4005) · [ff.c:4004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4004) · [ff.c:4003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4003) · [ff.c:4002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4002)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_4d5f0efef7654c48"></a>
## `f_readdir`

Чтение элемента каталога

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на открытый directory object. |
| `fno` | `@FILINFO` | Pointer для возврата сведений о файле. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_readdir ( DIR * dp , FILINFO * fno )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_readdir`](../fs.lm2#L1551):**

```lm2
fs\fatfs\f_readdir(input_dp input_fno)
```

**Реализация C:** [ff.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4816)

Источник: [ff.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-332) · [Адаптер LMX: fs.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1536) · [ff.c:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4817) · [ff.c:4818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4818)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_88250c5e2d917287"></a>
## `f_rename`

Переименовать/переместить файл или каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path_old` | `const: @TCHAR` | Pointer на имя переименовываемого object. |
| `path_new` | `const: @TCHAR` | Pointer на новое имя. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_rename ( const TCHAR * path_old , const TCHAR * path_new )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_rename`](../fs.lm2#L1896):**

```lm2
fs\fatfs\f_rename(input_path_old input_path_new)
```

**Реализация C:** [ff.c:5266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5266)

Источник: [ff.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-337) · [Адаптер LMX: fs.lm2:1888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1888) · [ff.c:5268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5268) · [ff.c:5267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5267)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_162b2d1a5b8bec64"></a>
## `f_setcp`

Установить текущую кодовую страницу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `WORD` | Значение, устанавливаемое как active code page. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_setcp ( WORD cp )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_setcp`](../fs.lm2#L1435):**

```lm2
fs\fatfs\f_setcp(input_cp)
```

**Реализация C:** [ff.c:7232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7232)

Источник: [ff.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-352) · [Адаптер LMX: fs.lm2:1429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1429) · [ff.c:7233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7233)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f44ffb14ab3399f1"></a>
## `f_setlabel`

Установить метку тома

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `const: @TCHAR` | Устанавливаемый volume label с номером logical drive в начале. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_setlabel ( const TCHAR * label )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_setlabel`](../fs.lm2#L1884):**

```lm2
fs\fatfs\f_setlabel(input_label)
```

**Реализация C:** [ff.c:5608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5608)

Источник: [ff.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-346) · [Адаптер LMX: fs.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1878) · [ff.c:5609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5609)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_04909a77c6946780"></a>
## `f_stat`

Получить статус файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer на file path. |
| `fno` | `@FILINFO` | Pointer для возврата сведений о файле. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_stat ( const TCHAR * path , FILINFO * fno )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_stat`](../fs.lm2#L1774):**

```lm2
fs\fatfs\f_stat(input_path input_fno)
```

**Реализация C:** [ff.c:4907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4907)

Источник: [ff.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-338) · [Адаптер LMX: fs.lm2:1766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1766) · [ff.c:4909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4909) · [ff.c:4908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4908)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_70c715ab40f8b4d8"></a>
## `f_sync`

Очистить кэшированные данные записывающего файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Открытый файл для sync. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_sync ( FIL * fp )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_sync`](../fs.lm2#L1867):**

```lm2
fs\fatfs\f_sync(input_fp)
```

**Реализация C:** [ff.c:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4223)

Источник: [ff.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-329) · [Адаптер LMX: fs.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1855) · [ff.c:4224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4224)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_414c58f1bb7b512d"></a>
## `f_truncate`

Обрезать файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_truncate ( FIL * fp )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_truncate`](../fs.lm2#L1873):**

```lm2
fs\fatfs\f_truncate(input_fp)
```

**Реализация C:** [ff.c:5041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5041)

Источник: [ff.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-328) · [Адаптер LMX: fs.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1855) · [ff.c:5042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5042)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_cb32b6184aa1540f"></a>
## `f_unlink`

Удалить существующий файл или каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer на path файла или directory. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_unlink ( const TCHAR * path )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_unlink`](../fs.lm2#L1924):**

```lm2
fs\fatfs\f_unlink(input_path)
```

**Реализация C:** [ff.c:5092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5092)

Источник: [ff.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-336) · [Адаптер LMX: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1900) · [ff.c:5093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5093)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_423a51211db1ed86"></a>
## `f_utime`

Изменить timestamp файла/каталога

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer на имя файла/directory. |
| `fno` | `const: @FILINFO` | Устанавливаемый timestamp. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_utime ( const TCHAR * path , const FILINFO * fno )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_utime`](../fs.lm2#L1802):**

```lm2
fs\fatfs\f_utime(input_path input_fno)
```

**Реализация C:** [ff.c:5439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5439)

Источник: [ff.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-340) · [Адаптер LMX: fs.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1794) · [ff.c:5441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5441) · [ff.c:5440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5440)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_39ebf2fc77beda30"></a>
## `f_write`

Записать данные в файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Открытый файл для записи. |
| `buff` | `const: @` | Записываемые данные. |
| `btw` | `UINT` | Число bytes для записи. |
| `bw` | `@UINT` | Число записанных bytes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_write ( FIL * fp , const void * buff , UINT btw , UINT * bw )
```

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_write`](../fs.lm2#L1641):**

```lm2
fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
```

**Реализация C:** [ff.c:4102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4102)

Источник: [ff.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-326) · [Адаптер LMX: fs.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1629) · [ff.c:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4105) · [ff.c:4104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4104) · [ff.c:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4106) · [ff.c:4103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4103)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)

<a id="scenario-more_data_fatfs_memory_disk"></a>
**Сохранить файл FAT на диске в памяти**

Отформатируем массив как FAT-том и подключим его через обработчики секторов. Каждый сектор занимает 512 байтов; проверки границ ограничивают доступ выделенным диском.

```lm3
include: "../bindings/fs.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_fatfs.lm2"

FatfsMemoryDisk:
    return: int
    run:
        fs\fatfs\FATFS: filesystem
        fs\fatfs\FIL: file
        FatfsNative\FormatOptions: options
        Standard\memset(@options, 0, sizeof(options))
        [4096]uint8_t: work
        [6]char: output
        Standard\memset(@output[0], 0, 6)
        uint: transferred := 0
        options\fmt := FatfsNative\FM_FAT() | FatfsNative\FM_SFD()
        FatfsNative\resetMemoryDisk()
        Standard\assert(fs\f_mkfs("0:", @options, @work[0], 4096) = FatfsNative\FR_OK())
        Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
        Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_CREATE_ALWAYS() | FatfsNative\FA_WRITE()) = FatfsNative\FR_OK())
        Standard\assert(fs\f_write(@file, "hello", 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
        Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
        Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
        Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_READ()) = FatfsNative\FR_OK())
        Standard\assert(fs\f_read(@file, @output[0], 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
        Standard\assert(Standard\strcmp(@output[0], "hello") = 0)
        Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
        Standard\puts("FAT memory disk VALUE.TXT: hello")
        return: 0
```

Запишем hello в VALUE.TXT, повторно смонтируем том и прочитаем пять байтов. Число переданных байтов проверяется отдельно от кода успешной операции.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_16f5f86e9828ccbc"></a>
## `ff_memalloc`

Выделить блок memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msize` | `UINT` | Число выделяемых bytes. |

**Тип результата LMX:** `@`.

```c
void * ff_memalloc ( UINT msize )
```

**Нативный результат:** `void *`.

**Форма вызова [`ff_memalloc`](../fs.lm2#L1404):**

```lm2
fs\fatfs\ff_memalloc(input_msize)
```

**Реализация C:** [ffsystem.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-17)

Источник: [ff.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-394) · [Адаптер LMX: fs.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1398) · [ffsystem.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-18)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_db041e9eb754e70b"></a>
## `ff_memfree`

Свободный блок memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mblock` | `@` | Pointer на освобождаемый memory block; null не имеет эффекта. |

```c
void ff_memfree ( void * mblock )
```

**Нативный результат:** `void`.

**Форма вызова [`ff_memfree`](../fs.lm2#L1839):**

```lm2
fs\fatfs\ff_memfree(input_mblock)
```

**Реализация C:** [ffsystem.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-25)

Источник: [ff.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-395) · [Адаптер LMX: fs.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1834) · [ffsystem.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-26)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_70763e2c8a569165"></a>
## `ff_mutex_create`

Создать object синхронизации

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

**Тип результата LMX:** `int`.

```c
int ff_mutex_create ( int vol )
```

**Нативный результат:** `int`.

**Форма вызова [`ff_mutex_create`](../fs.lm2#L1456):**

```lm2
fs\fatfs\ff_mutex_create(input_vol)
```

**Реализация C:** [ffsystem.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-79)

Источник: [ff.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-398) · [Адаптер LMX: fs.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1450) · [ffsystem.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-80)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_20112cada1e07768"></a>
## `ff_mutex_delete`

Удаление object синхронизации

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

```c
void ff_mutex_delete ( int vol )
```

**Нативный результат:** `void`.

**Форма вызова [`ff_mutex_delete`](../fs.lm2#L1471):**

```lm2
fs\fatfs\ff_mutex_delete(input_vol)
```

**Реализация C:** [ffsystem.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-120)

Источник: [ff.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-399) · [Адаптер LMX: fs.lm2:1466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1466) · [ffsystem.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-121)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_c9bc79d5ae9498a9"></a>
## `ff_mutex_give`

Разблокировать object синхронизации

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

```c
void ff_mutex_give ( int vol )
```

**Нативный результат:** `void`.

**Форма вызова [`ff_mutex_give`](../fs.lm2#L1477):**

```lm2
fs\fatfs\ff_mutex_give(input_vol)
```

**Реализация C:** [ffsystem.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-185)

Источник: [ff.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-401) · [Адаптер LMX: fs.lm2:1466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1466) · [ffsystem.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-186)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_399423854342c596"></a>
## `ff_mutex_take`

Заблокировать object синхронизации

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

**Тип результата LMX:** `int`.

```c
int ff_mutex_take ( int vol )
```

**Нативный результат:** `int`.

**Форма вызова [`ff_mutex_take`](../fs.lm2#L1462):**

```lm2
fs\fatfs\ff_mutex_take(input_vol)
```

**Реализация C:** [ffsystem.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-152)

Источник: [ff.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-400) · [Адаптер LMX: fs.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1450) · [ffsystem.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-153)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_a0eb8380a2094c06"></a>
## `ff_oem2uni`

function поддержки LFN (определены в ffunicode.c)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oem` | `WCHAR` | OEM code для преобразования; DBC, если >=0x100. |
| `cp` | `WORD` | Code page для преобразования. |

**Тип результата LMX:** `WCHAR`.

```c
WCHAR ff_oem2uni ( WCHAR oem , WORD cp )
```

**Нативный результат:** `WCHAR`.

**Форма вызова [`ff_oem2uni`](../fs.lm2#L1531):**

```lm2
fs\fatfs\ff_oem2uni(input_oem input_cp)
```

**Реализация C:** [ffunicode.c:10758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10758)

Источник: [ff.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-382) · [Адаптер LMX: fs.lm2:1523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1523) · [ff.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-385) · [Адаптер LMX: fs.lm2:1523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1523) · [ffunicode.c:10760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10760) · [ffunicode.c:10759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10759)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_97db878b74e3c424"></a>
## `ff_uni2oem`

Преобразование кода Unicode в OEM

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uni` | `DWORD` | Character в UTF-16 для преобразования. |
| `cp` | `WORD` | Code page для преобразования. |

**Тип результата LMX:** `WCHAR`.

```c
WCHAR ff_uni2oem ( DWORD uni , WORD cp )
```

**Нативный результат:** `WCHAR`.

**Форма вызова [`ff_uni2oem`](../fs.lm2#L1505):**

```lm2
fs\fatfs\ff_uni2oem(input_uni input_cp)
```

**Реализация C:** [ffunicode.c:10735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10735)

Источник: [ff.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-386) · [Адаптер LMX: fs.lm2:1497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1497) · [ffunicode.c:10737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10737) · [ffunicode.c:10736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10736)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_234f37c346faef77"></a>
## `ff_wtoupper`

Преобразование верхнего регистра Юникода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uni` | `DWORD` | Unicode code point для преобразования в верхний регистр. |

**Тип результата LMX:** `DWORD`.

```c
DWORD ff_wtoupper ( DWORD uni )
```

**Нативный результат:** `DWORD`.

**Форма вызова [`ff_wtoupper`](../fs.lm2#L1303):**

```lm2
fs\fatfs\ff_wtoupper(input_uni)
```

**Реализация C:** [ffunicode.c:10780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10780)

Источник: [ff.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-387) · [Адаптер LMX: fs.lm2:1297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1297) · [ffunicode.c:10781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10781)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_6ece739b2b358b5c"></a>
## `get_fattime`

function RTC (предоставляется пользователем)

### Аргументы

Без аргументов.

**Тип результата LMX:** `DWORD`.

```c
DWORD get_fattime ( void )
```

**Нативный результат:** `DWORD`.

**Форма вызова [`get_fattime`](../fs.lm2#L1829):**

```lm2
fs\fatfs\get_fattime()
```

Источник: [ff.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-376) · [Адаптер LMX: fs.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1823) · [ff.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=ru#line-378) · [Адаптер LMX: fs.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-1823)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)
