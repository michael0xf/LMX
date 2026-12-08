# storage_extra:fatfs — справка по методам

Закреплённая версия исходников: `R0.16 + official patch 1 + patch 2 (2026-07-10) + official compact Unicode source`. Лицензия: LicenseRef-FatFs-ChaN.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_294fd1e9db8023cd"></a>
## `disk_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive, определяющий drive. |

**Тип результата LMX:** `DSTATUS`.

```c
DSTATUS disk_initialize ( BYTE pdrv )
```

Прототипы function управления дисками

**Нативный результат:** `DSTATUS`.

**Форма вызова `disk_initialize`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C:** [diskio.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-65)

Источник: [diskio.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L26) · [diskio.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L29) · [diskio.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L66)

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

Источник: [diskio.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L33) · [diskio.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L205) · [diskio.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L204) · [diskio.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L203)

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

Источник: [diskio.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L31) · [diskio.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L105) · [diskio.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L107) · [diskio.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L104) · [diskio.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L106)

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

Источник: [diskio.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L30) · [diskio.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L28)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_7de8397035465e24"></a>
## `disk_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive, определяющий drive. |
| `buff` | `@const_BYTE` | Записываемые данные. |
| `sector` | `LBA_t` | Начальный sector в LBA. |
| `count` | `UINT` | Число sectors для записи. |

**Тип результата LMX:** `DRESULT`.

```c
DRESULT disk_write ( BYTE pdrv , const BYTE * buff , LBA_t sector , UINT count )
```

**Нативный результат:** `DRESULT`.

**Форма вызова `disk_write`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C:** [diskio.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=ru#line-153)

Источник: [diskio.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L32) · [diskio.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L155) · [diskio.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L157) · [diskio.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L154) · [diskio.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L156)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f577d9c0633b09c8"></a>
## `f_chdir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Pointer на directory path. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_chdir ( const TCHAR * path )
```

Изменить текущий каталог

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_chdir`](../fs.lm2#L1945):**

```lm2
fs\fatfs\f_chdir(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4362)

Источник: [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) · [ff.c:4363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4363)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_bd2f150a1217df5d"></a>
## `f_chdrive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Устанавливаемый drive number. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_chdrive ( const TCHAR * path )
```

Изменить текущий диск

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_chdrive`](../fs.lm2#L1951):**

```lm2
fs\fatfs\f_chdrive(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4340)

Источник: [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) · [ff.c:4341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4341)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_cede3b1efc930057"></a>
## `f_chmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Pointer на file path. |
| `attr` | `BYTE` | Attribute bits для установки/сброса. |
| `mask` | `BYTE` | Mask изменяемых attributes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_chmod ( const TCHAR * path , BYTE attr , BYTE mask )
```

Изменить атрибут файла/каталога

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_chmod`](../fs.lm2#L1772):**

```lm2
fs\fatfs\f_chmod(input_path input_attr input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5390)

Источник: [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) · [ff.c:5392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5392) · [ff.c:5393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5393) · [ff.c:5391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5391)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_40d9de916f340e83"></a>
## `f_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Открытый файл, который нужно закрыть. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_close ( FIL * fp )
```

Закрыть открытый файловый object

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_close`](../fs.lm2#L1900):**

```lm2
fs\fatfs\f_close(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4304)

Источник: [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) · [ff.c:4305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4305)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_1ba4f53c16859693"></a>
## `f_closedir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на directory object, который нужно закрыть. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_closedir ( DIR * dp )
```

Закрыть открытый каталог

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_closedir`](../fs.lm2#L1889):**

```lm2
fs\fatfs\f_closedir(input_dp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4786)

Источник: [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) · [ff.c:4787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4787)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_d54c3636327add94"></a>
## `f_expand`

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

Выделить файлу непрерывный блок

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_expand`](../fs.lm2#L1663):**

```lm2
fs\fatfs\f_expand(input_fp input_fsz input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5731)

Источник: [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) · [ff.c:5732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5732) · [ff.c:5733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5733) · [ff.c:5734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5734)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_ac57f737ccf36558"></a>
## `f_fdisk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Номер physical drive. |
| `ptbl` | `const_LBA_t_array` | Pointer на table размеров partitions. |
| `work` | `@` | Pointer на working buffer; при null используется heap memory. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_fdisk ( BYTE pdrv , const LBA_t ptbl [ ] , void * work )
```

Разделите физический диск на несколько разделов

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_fdisk`](../fs.lm2#L1531):**

```lm2
fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:6554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6554)

Источник: [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) · [ff.c:6555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6555) · [ff.c:6556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6556) · [ff.c:6557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6557)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_8ec1ca3dd8b399b6"></a>
## `f_findfirst`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на пустой directory object. |
| `fno` | `@FILINFO` | Pointer на structure со сведениями о файле. |
| `path` | `@const_TCHAR` | Pointer на открываемую directory. |
| `pattern` | `@const_TCHAR` | Pointer на pattern для сопоставления. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_findfirst ( DIR * dp , FILINFO * fno , const TCHAR * path , const TCHAR * pattern )
```

Найти первый файл

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_findfirst`](../fs.lm2#L1607):**

```lm2
fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4880)

Источник: [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) · [ff.c:4881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4881) · [ff.c:4882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4882) · [ff.c:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4883) · [ff.c:4884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4884)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_b63876a51434d249"></a>
## `f_findnext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на открытый directory object. |
| `fno` | `@FILINFO` | Pointer на structure со сведениями о файле. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_findnext ( DIR * dp , FILINFO * fno )
```

Найти следующий файл

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_findnext`](../fs.lm2#L1583):**

```lm2
fs\fatfs\f_findnext(input_dp input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4855)

Источник: [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) · [ff.c:4856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4856) · [ff.c:4857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4857)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_b164a46a855ab0ee"></a>
## `f_forward`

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

Пересылать данные в stream

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_forward`](../fs.lm2#L1697):**

```lm2
fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5827)

Источник: [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) · [ff.c:5831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5831) · [ff.c:5830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5830) · [ff.c:5828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5828) · [ff.c:5829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5829)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_7191cb83e00d0cab"></a>
## `f_getcwd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buff` | `@TCHAR` | Pointer на buffer для path текущей directory. |
| `len` | `UINT` | Размер buff в единицах TCHAR. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_getcwd ( TCHAR * buff , UINT len )
```

Получить текущий каталог

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_getcwd`](../fs.lm2#L1742):**

```lm2
fs\fatfs\f_getcwd(input_buff input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4424)

Источник: [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) · [ff.c:4425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4425) · [ff.c:4426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4426)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_161f538904957afb"></a>
## `f_getfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Номер logical drive. |
| `nclst` | `@DWORD` | Pointer на variable для возврата числа свободных clusters. |
| `fatfs` | `@@FATFS` | Pointer на pointer для возврата соответствующего filesystem object. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_getfree ( const TCHAR * path , DWORD * nclst , FATFS * * fatfs )
```

Получить количество свободных кластеров на диске

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_getfree`](../fs.lm2#L1787):**

```lm2
fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4944)

Источник: [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) · [ff.c:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4947) · [ff.c:4946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4946) · [ff.c:4945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4945)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_eeab82ac7969cd42"></a>
## `f_getlabel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Номер logical drive. |
| `label` | `@TCHAR` | Buffer для volume label. |
| `vsn` | `@DWORD` | Variable для volume serial number. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_getlabel ( const TCHAR * path , TCHAR * label , DWORD * vsn )
```

Получить метку тома

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_getlabel`](../fs.lm2#L1828):**

```lm2
fs\fatfs\f_getlabel(input_path input_label input_vsn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5507)

Источник: [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) · [ff.c:5509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5509) · [ff.c:5508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5508) · [ff.c:5510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5510)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0f9485a2f0b0de64"></a>
## `f_gets`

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

Получить string из файла

**Нативный результат:** `TCHAR *`.

**Форма вызова [`f_gets`](../fs.lm2#L1757):**

```lm2
fs\fatfs\f_gets(input_buff input_len input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6594)

Источник: [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) · [ff.c:6595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6595) · [ff.c:6597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6597) · [ff.c:6596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6596)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_52fdb19ad85e85a2"></a>
## `f_lseek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |
| `ofs` | `FSIZE_t` | Позиция file pointer от начала файла. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_lseek ( FIL * fp , FSIZE_t ofs )
```

Переместить pointer файла файлового object

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_lseek`](../fs.lm2#L1648):**

```lm2
fs\fatfs\f_lseek(input_fp input_ofs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4560)

Источник: [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) · [ff.c:4561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4561) · [ff.c:4562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4562)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_749028598b9b9a9c"></a>
## `f_mkdir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Pointer на directory path. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_mkdir ( const TCHAR * path )
```

Создать подкаталог

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_mkdir`](../fs.lm2#L1957):**

```lm2
fs\fatfs\f_mkdir(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5181)

Источник: [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) · [ff.c:5182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5182)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_3ba4962843481532"></a>
## `f_mkfs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Номер logical drive. |
| `opt` | `@const_MKFS_PARM` | Format options. |
| `work` | `@` | Pointer на working buffer; при null используются len bytes heap memory. |
| `len` | `UINT` | Размер working buffer в bytes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_mkfs ( const TCHAR * path , const MKFS_PARM * opt , void * work , UINT len )
```

Создайте том FAT.

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_mkfs`](../fs.lm2#L1858):**

```lm2
fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:6048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6048)

Источник: [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) · [ff.c:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6052) · [ff.c:6050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6050) · [ff.c:6049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6049) · [ff.c:6051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6051)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_3d0c9226b48a115f"></a>
## `f_mount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@FATFS` | Pointer на регистрируемый filesystem object; NULL означает unmount. |
| `path` | `@const_TCHAR` | Номер logical drive для mount/unmount. |
| `opt` | `BYTE` | Mount option: 0 — отложенный mount; 1 — немедленный mount. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_mount ( FATFS * fs , const TCHAR * path , BYTE opt )
```

Подключить/отключить логический диск

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_mount`](../fs.lm2#L1635):**

```lm2
fs\fatfs\f_mount(input_fs input_path input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:3744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3744)

Источник: [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) · [ff.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3745) · [ff.c:3747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3747) · [ff.c:3746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3746)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_9e5d0e73fde725df"></a>
## `f_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на пустой file object. |
| `path` | `@const_TCHAR` | Pointer на имя файла. |
| `mode` | `BYTE` | Access mode и flags режима открытия. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_open ( FIL * fp , const TCHAR * path , BYTE mode )
```

Открыть или создать файл

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_open`](../fs.lm2#L1729):**

```lm2
fs\fatfs\f_open(input_fp input_path input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:3804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-3804)

Источник: [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) · [ff.c:3805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3805) · [ff.c:3807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3807) · [ff.c:3806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3806)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_8f202c6ecdab47c7"></a>
## `f_opendir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на создаваемый directory object. |
| `path` | `@const_TCHAR` | Pointer на directory path. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_opendir ( DIR * dp , const TCHAR * path )
```

Открыть каталог

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_opendir`](../fs.lm2#L1620):**

```lm2
fs\fatfs\f_opendir(input_dp input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4724)

Источник: [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) · [ff.c:4725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4725) · [ff.c:4726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4726)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_2dd15c3e258451ba"></a>
## `f_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |
| `str` | `@const_TCHAR` | Pointer на format string. |
| `varargs` | `[]lmx` | Необязательные arguments... |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int f_printf ( FIL * fp , const TCHAR * str , ... )
```

Поместите форматированную string в файл

**Нативный результат:** `int`.

**Форма вызова `f_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [ff.c:7063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7063)

Источник: [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) · [ff.c:7064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7064) · [ff.c:7065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7065) · [ff.c:7066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7066)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0a164f301bf89b8c"></a>
## `f_putc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `TCHAR` | Выводимый character. |
| `fp` | `@FIL` | Pointer на file object. |

**Тип результата LMX:** `int`.

```c
int f_putc ( TCHAR c , FIL * fp )
```

Поместить символ в файл

**Нативный результат:** `int`.

**Форма вызова [`f_putc`](../fs.lm2#L1557):**

```lm2
fs\fatfs\f_putc(input_c input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:6900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6900)

Источник: [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) · [ff.c:6901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6901) · [ff.c:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6902)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_d1566d0689001688"></a>
## `f_puts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@const_TCHAR` | Pointer на выводимую string. |
| `cp` | `@FIL` | Pointer на file object. |

**Тип результата LMX:** `int`.

```c
int f_puts ( const TCHAR * str , FIL * cp )
```

Поместите string в файл

**Нативный результат:** `int`.

**Форма вызова [`f_puts`](../fs.lm2#L1800):**

```lm2
fs\fatfs\f_puts(input_str input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:6920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-6920)

Источник: [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) · [ff.c:6922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6922) · [ff.c:6921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6921)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_59fbb6e1ff4223b9"></a>
## `f_read`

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

Чтение данных из файла

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_read`](../fs.lm2#L1714):**

```lm2
fs\fatfs\f_read(input_fp input_buff input_btr input_br)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4001)

Источник: [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) · [ff.c:4005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4005) · [ff.c:4004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4004) · [ff.c:4003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4003) · [ff.c:4002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4002)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_4d5f0efef7654c48"></a>
## `f_readdir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dp` | `@DIR` | Pointer на открытый directory object. |
| `fno` | `@FILINFO` | Pointer для возврата сведений о файле. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_readdir ( DIR * dp , FILINFO * fno )
```

Чтение элемента каталога

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_readdir`](../fs.lm2#L1590):**

```lm2
fs\fatfs\f_readdir(input_dp input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4816)

Источник: [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) · [ff.c:4817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4817) · [ff.c:4818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4818)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_88250c5e2d917287"></a>
## `f_rename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path_old` | `@const_TCHAR` | Pointer на имя переименовываемого object. |
| `path_new` | `@const_TCHAR` | Pointer на новое имя. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_rename ( const TCHAR * path_old , const TCHAR * path_new )
```

Переименовать/переместить файл или каталог

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_rename`](../fs.lm2#L1935):**

```lm2
fs\fatfs\f_rename(input_path_old input_path_new)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5266)

Источник: [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) · [ff.c:5268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5268) · [ff.c:5267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5267)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_162b2d1a5b8bec64"></a>
## `f_setcp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `WORD` | Значение, устанавливаемое как active code page. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_setcp ( WORD cp )
```

Установить текущую кодовую страницу

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_setcp`](../fs.lm2#L1424):**

```lm2
fs\fatfs\f_setcp(input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:7232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-7232)

Источник: [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) · [ff.c:7233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7233)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f44ffb14ab3399f1"></a>
## `f_setlabel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `@const_TCHAR` | Устанавливаемый volume label с номером logical drive в начале. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_setlabel ( const TCHAR * label )
```

Установить метку тома

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_setlabel`](../fs.lm2#L1923):**

```lm2
fs\fatfs\f_setlabel(input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5608)

Источник: [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) · [ff.c:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5609)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_04909a77c6946780"></a>
## `f_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Pointer на file path. |
| `fno` | `@FILINFO` | Pointer для возврата сведений о файле. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_stat ( const TCHAR * path , FILINFO * fno )
```

Получить статус файла

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_stat`](../fs.lm2#L1813):**

```lm2
fs\fatfs\f_stat(input_path input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4907)

Источник: [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) · [ff.c:4909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4909) · [ff.c:4908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4908)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_70c715ab40f8b4d8"></a>
## `f_sync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Открытый файл для sync. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_sync ( FIL * fp )
```

Очистить кэшированные данные записывающего файла

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_sync`](../fs.lm2#L1906):**

```lm2
fs\fatfs\f_sync(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4223)

Источник: [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) · [ff.c:4224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4224)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_414c58f1bb7b512d"></a>
## `f_truncate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Pointer на file object. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_truncate ( FIL * fp )
```

Обрезать файл

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_truncate`](../fs.lm2#L1912):**

```lm2
fs\fatfs\f_truncate(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5041)

Источник: [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) · [ff.c:5042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5042)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_cb32b6184aa1540f"></a>
## `f_unlink`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Pointer на path файла или directory. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_unlink ( const TCHAR * path )
```

Удалить существующий файл или каталог

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_unlink`](../fs.lm2#L1963):**

```lm2
fs\fatfs\f_unlink(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5092)

Источник: [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) · [ff.c:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5093)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_423a51211db1ed86"></a>
## `f_utime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@const_TCHAR` | Pointer на имя файла/directory. |
| `fno` | `@const_FILINFO` | Устанавливаемый timestamp. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_utime ( const TCHAR * path , const FILINFO * fno )
```

Изменить timestamp файла/каталога

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_utime`](../fs.lm2#L1841):**

```lm2
fs\fatfs\f_utime(input_path input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:5439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-5439)

Источник: [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) · [ff.c:5441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5441) · [ff.c:5440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5440)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_39ebf2fc77beda30"></a>
## `f_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@FIL` | Открытый файл для записи. |
| `buff` | `const_void_ptr` | Записываемые данные. |
| `btw` | `UINT` | Число bytes для записи. |
| `bw` | `@UINT` | Число записанных bytes. |

**Тип результата LMX:** `FRESULT`.

```c
FRESULT f_write ( FIL * fp , const void * buff , UINT btw , UINT * bw )
```

Записать данные в файл

**Нативный результат:** `FRESULT`.

**Форма вызова [`f_write`](../fs.lm2#L1680):**

```lm2
fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ff.c:4102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=ru#line-4102)

Источник: [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) · [ff.c:4105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4105) · [ff.c:4104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4104) · [ff.c:4106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4106) · [ff.c:4103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4103)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_16f5f86e9828ccbc"></a>
## `ff_memalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msize` | `UINT` | Число выделяемых bytes. |

**Тип результата LMX:** `@`.

```c
void * ff_memalloc ( UINT msize )
```

Выделить блок memory

**Нативный результат:** `void *`.

**Форма вызова [`ff_memalloc`](../fs.lm2#L1393):**

```lm2
fs\fatfs\ff_memalloc(input_msize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffsystem.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-17)

Источник: [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) · [ffsystem.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L18)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_db041e9eb754e70b"></a>
## `ff_memfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mblock` | `@` | Pointer на освобождаемый memory block; null не имеет эффекта. |

```c
void ff_memfree ( void * mblock )
```

Свободный блок memory

**Нативный результат:** `void`.

**Форма вызова [`ff_memfree`](../fs.lm2#L1878):**

```lm2
fs\fatfs\ff_memfree(input_mblock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffsystem.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-25)

Источник: [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) · [ffsystem.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L26)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_70763e2c8a569165"></a>
## `ff_mutex_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

**Тип результата LMX:** `int`.

```c
int ff_mutex_create ( int vol )
```

Создать object синхронизации

**Нативный результат:** `int`.

**Форма вызова [`ff_mutex_create`](../fs.lm2#L1495):**

```lm2
fs\fatfs\ff_mutex_create(input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffsystem.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-79)

Источник: [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) · [ffsystem.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L80)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_20112cada1e07768"></a>
## `ff_mutex_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

```c
void ff_mutex_delete ( int vol )
```

Удаление object синхронизации

**Нативный результат:** `void`.

**Форма вызова [`ff_mutex_delete`](../fs.lm2#L1510):**

```lm2
fs\fatfs\ff_mutex_delete(input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffsystem.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-120)

Источник: [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) · [ffsystem.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L121)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_c9bc79d5ae9498a9"></a>
## `ff_mutex_give`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

```c
void ff_mutex_give ( int vol )
```

Разблокировать object синхронизации

**Нативный результат:** `void`.

**Форма вызова [`ff_mutex_give`](../fs.lm2#L1516):**

```lm2
fs\fatfs\ff_mutex_give(input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffsystem.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-185)

Источник: [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) · [ffsystem.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L186)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_399423854342c596"></a>
## `ff_mutex_take`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vol` | `int` | ID mutex: volume mutex (от 0 до FF_VOLUMES - 1) или system mutex (FF_VOLUMES). |

**Тип результата LMX:** `int`.

```c
int ff_mutex_take ( int vol )
```

Заблокировать object синхронизации

**Нативный результат:** `int`.

**Форма вызова [`ff_mutex_take`](../fs.lm2#L1501):**

```lm2
fs\fatfs\ff_mutex_take(input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffsystem.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=ru#line-152)

Источник: [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) · [ffsystem.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L153)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_a0eb8380a2094c06"></a>
## `ff_oem2uni`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `oem` | `WCHAR` | OEM code для преобразования; DBC, если >=0x100. |
| `cp` | `WORD` | Code page для преобразования. |

**Тип результата LMX:** `WCHAR`.

```c
WCHAR ff_oem2uni ( WCHAR oem , WORD cp )
```

function поддержки LFN (определены в ffunicode.c)

**Нативный результат:** `WCHAR`.

**Форма вызова [`ff_oem2uni`](../fs.lm2#L1570):**

```lm2
fs\fatfs\ff_oem2uni(input_oem input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffunicode.c:10758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10758)

Источник: [ff.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L382) · [ff.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L385) · [ffunicode.c:10760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10760) · [ffunicode.c:10759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10759)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_97db878b74e3c424"></a>
## `ff_uni2oem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uni` | `DWORD` | Character в UTF-16 для преобразования. |
| `cp` | `WORD` | Code page для преобразования. |

**Тип результата LMX:** `WCHAR`.

```c
WCHAR ff_uni2oem ( DWORD uni , WORD cp )
```

Преобразование кода Unicode в OEM

**Нативный результат:** `WCHAR`.

**Форма вызова [`ff_uni2oem`](../fs.lm2#L1544):**

```lm2
fs\fatfs\ff_uni2oem(input_uni input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffunicode.c:10735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10735)

Источник: [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) · [ffunicode.c:10737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10737) · [ffunicode.c:10736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10736)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_234f37c346faef77"></a>
## `ff_wtoupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uni` | `DWORD` | Unicode code point для преобразования в верхний регистр. |

**Тип результата LMX:** `DWORD`.

```c
DWORD ff_wtoupper ( DWORD uni )
```

Преобразование верхнего регистра Юникода

**Нативный результат:** `DWORD`.

**Форма вызова [`ff_wtoupper`](../fs.lm2#L1302):**

```lm2
fs\fatfs\ff_wtoupper(input_uni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ffunicode.c:10780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=ru#line-10780)

Источник: [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) · [ffunicode.c:10781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10781)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_6ece739b2b358b5c"></a>
## `get_fattime`

### Аргументы

Без аргументов.

**Тип результата LMX:** `DWORD`.

```c
DWORD get_fattime ( void )
```

function RTC (предоставляется пользователем)

**Нативный результат:** `DWORD`.

**Форма вызова [`get_fattime`](../fs.lm2#L1868):**

```lm2
fs\fatfs\get_fattime()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ff.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L376) · [ff.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L378)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FAT](https://ru.wikipedia.org/wiki/FAT) · [Исходники автора: fatfs](https://elm-chan.org/fsw/ff/)
