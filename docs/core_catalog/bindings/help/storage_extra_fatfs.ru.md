# storage_extra:fatfs — справка по методам

Закреплённая версия исходников: `R0.16 + official patch 1 + patch 2 (2026-07-10) + official compact Unicode source`. Лицензия: LicenseRef-FatFs-ChaN.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_294fd1e9db8023cd"></a>
## `disk_initialize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Параметр исходного C-объявления. |

```c
DSTATUS disk_initialize ( BYTE pdrv )
```

Прототипы function управления дисками

**Native result:** `DSTATUS`.

**Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

Источник: [diskio.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L26) · [diskio.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L29)


<a id="method-capi_f3e0a702e5211500"></a>
## `disk_ioctl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Параметр исходного C-объявления. |
| `cmd` | `BYTE` | Параметр исходного C-объявления. |
| `buff` | `void *` | Параметр исходного C-объявления. |

```c
DRESULT disk_ioctl ( BYTE pdrv , BYTE cmd , void * buff )
```

**Native result:** `DRESULT`.

**Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

Источник: [diskio.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53c49a3680375bd3"></a>
## `disk_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Параметр исходного C-объявления. |
| `buff` | `BYTE *` | Параметр исходного C-объявления. |
| `sector` | `LBA_t` | Параметр исходного C-объявления. |
| `count` | `UINT` | Параметр исходного C-объявления. |

```c
DRESULT disk_read ( BYTE pdrv , BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

Источник: [diskio.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0445fa7edc9e5266"></a>
## `disk_status`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Параметр исходного C-объявления. |

```c
DSTATUS disk_status ( BYTE pdrv )
```

**Native result:** `DSTATUS`.

**Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

Источник: [diskio.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7de8397035465e24"></a>
## `disk_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Параметр исходного C-объявления. |
| `buff` | `const BYTE *` | Параметр исходного C-объявления. |
| `sector` | `LBA_t` | Параметр исходного C-объявления. |
| `count` | `UINT` | Параметр исходного C-объявления. |

```c
DRESULT disk_write ( BYTE pdrv , const BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

Источник: [diskio.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f577d9c0633b09c8"></a>
## `f_chdir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_chdir ( const TCHAR * path )
```

Изменить текущий каталог

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_chdir(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) · [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341)


<a id="method-capi_bd2f150a1217df5d"></a>
## `f_chdrive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_chdrive ( const TCHAR * path )
```

Изменить текущий диск

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_chdrive(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) · [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342)


<a id="method-capi_cede3b1efc930057"></a>
## `f_chmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `attr` | `BYTE` | Параметр исходного C-объявления. |
| `mask` | `BYTE` | Параметр исходного C-объявления. |

```c
FRESULT f_chmod ( const TCHAR * path , BYTE attr , BYTE mask )
```

Изменить атрибут файла/каталога

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_chmod(path := input_path; attr := input_attr; mask := input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) · [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339)


<a id="method-capi_40d9de916f340e83"></a>
## `f_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |

```c
FRESULT f_close ( FIL * fp )
```

Закрыть открытый файловый object

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_close(fp := input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) · [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324)


<a id="method-capi_1ba4f53c16859693"></a>
## `f_closedir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dp` | `DIR *` | Параметр исходного C-объявления. |

```c
FRESULT f_closedir ( DIR * dp )
```

Закрыть открытый каталог

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_closedir(dp := input_dp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) · [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331)


<a id="method-capi_d54c3636327add94"></a>
## `f_expand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |
| `fsz` | `FSIZE_t` | Параметр исходного C-объявления. |
| `opt` | `BYTE` | Параметр исходного C-объявления. |

```c
FRESULT f_expand ( FIL * fp , FSIZE_t fsz , BYTE opt )
```

Выделить файлу непрерывный блок

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_expand(fp := input_fp; fsz := input_fsz; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) · [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348)


<a id="method-capi_ac57f737ccf36558"></a>
## `f_fdisk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdrv` | `BYTE` | Параметр исходного C-объявления. |
| `ptbl` | `const LBA_t [ ]` | Параметр исходного C-объявления. |
| `work` | `void *` | Параметр исходного C-объявления. |

```c
FRESULT f_fdisk ( BYTE pdrv , const LBA_t ptbl [ ] , void * work )
```

Разделите физический диск на несколько разделов

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_fdisk(pdrv := input_pdrv; ptbl := input_ptbl; work := input_work)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) · [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351)


<a id="method-capi_8ec1ca3dd8b399b6"></a>
## `f_findfirst`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dp` | `DIR *` | Параметр исходного C-объявления. |
| `fno` | `FILINFO *` | Параметр исходного C-объявления. |
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `pattern` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_findfirst ( DIR * dp , FILINFO * fno , const TCHAR * path , const TCHAR * pattern )
```

Найти первый файл

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_findfirst(dp := input_dp; fno := input_fno; path := input_path; pattern := input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) · [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333)


<a id="method-capi_b63876a51434d249"></a>
## `f_findnext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dp` | `DIR *` | Параметр исходного C-объявления. |
| `fno` | `FILINFO *` | Параметр исходного C-объявления. |

```c
FRESULT f_findnext ( DIR * dp , FILINFO * fno )
```

Найти следующий файл

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_findnext(dp := input_dp; fno := input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) · [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334)


<a id="method-capi_b164a46a855ab0ee"></a>
## `f_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |
| `func` | `UINT ( * ) ( const BYTE * , UINT )` | Параметр исходного C-объявления. |
| `btf` | `UINT` | Параметр исходного C-объявления. |
| `bf` | `UINT *` | Параметр исходного C-объявления. |

```c
FRESULT f_forward ( FIL * fp , UINT ( * func ) ( const BYTE * , UINT ) , UINT btf , UINT * bf )
```

Пересылать данные в stream

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_forward(fp := input_fp; func := input_func; btf := input_btf; bf := input_bf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) · [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347)


<a id="method-capi_7191cb83e00d0cab"></a>
## `f_getcwd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buff` | `TCHAR *` | Параметр исходного C-объявления. |
| `len` | `UINT` | Параметр исходного C-объявления. |

```c
FRESULT f_getcwd ( TCHAR * buff , UINT len )
```

Получить текущий каталог

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_getcwd(buff := input_buff; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) · [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343)


<a id="method-capi_161f538904957afb"></a>
## `f_getfree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `nclst` | `DWORD *` | Параметр исходного C-объявления. |
| `fatfs` | `FATFS * *` | Параметр исходного C-объявления. |

```c
FRESULT f_getfree ( const TCHAR * path , DWORD * nclst , FATFS * * fatfs )
```

Получить количество свободных кластеров на диске

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_getfree(path := input_path; nclst := input_nclst; fatfs := input_fatfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) · [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344)


<a id="method-capi_eeab82ac7969cd42"></a>
## `f_getlabel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `label` | `TCHAR *` | Параметр исходного C-объявления. |
| `vsn` | `DWORD *` | Параметр исходного C-объявления. |

```c
FRESULT f_getlabel ( const TCHAR * path , TCHAR * label , DWORD * vsn )
```

Получить метку тома

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_getlabel(path := input_path; label := input_label; vsn := input_vsn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) · [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345)


<a id="method-capi_0f9485a2f0b0de64"></a>
## `f_gets`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buff` | `TCHAR *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `fp` | `FIL *` | Параметр исходного C-объявления. |

```c
TCHAR * f_gets ( TCHAR * buff , int len , FIL * fp )
```

Получить string из файла

**Native result:** `TCHAR *`.

**Форма вызова:**

```lm2
fs\fatfs\f_gets(buff := input_buff; len := input_len; fp := input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) · [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356)


<a id="method-capi_52fdb19ad85e85a2"></a>
## `f_lseek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |
| `ofs` | `FSIZE_t` | Параметр исходного C-объявления. |

```c
FRESULT f_lseek ( FIL * fp , FSIZE_t ofs )
```

Переместить pointer файла файлового object

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_lseek(fp := input_fp; ofs := input_ofs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) · [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327)


<a id="method-capi_749028598b9b9a9c"></a>
## `f_mkdir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_mkdir ( const TCHAR * path )
```

Создать подкаталог

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_mkdir(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) · [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335)


<a id="method-capi_3ba4962843481532"></a>
## `f_mkfs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `opt` | `const MKFS_PARM *` | Параметр исходного C-объявления. |
| `work` | `void *` | Параметр исходного C-объявления. |
| `len` | `UINT` | Параметр исходного C-объявления. |

```c
FRESULT f_mkfs ( const TCHAR * path , const MKFS_PARM * opt , void * work , UINT len )
```

Создайте том FAT.

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_mkfs(path := input_path; opt := input_opt; work := input_work; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) · [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350)


<a id="method-capi_3d0c9226b48a115f"></a>
## `f_mount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fs` | `FATFS *` | Параметр исходного C-объявления. |
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `opt` | `BYTE` | Параметр исходного C-объявления. |

```c
FRESULT f_mount ( FATFS * fs , const TCHAR * path , BYTE opt )
```

Подключить/отключить логический диск

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_mount(fs := input_fs; path := input_path; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) · [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349)


<a id="method-capi_9e5d0e73fde725df"></a>
## `f_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `mode` | `BYTE` | Параметр исходного C-объявления. |

```c
FRESULT f_open ( FIL * fp , const TCHAR * path , BYTE mode )
```

Открыть или создать файл

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_open(fp := input_fp; path := input_path; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) · [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323)


<a id="method-capi_8f202c6ecdab47c7"></a>
## `f_opendir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dp` | `DIR *` | Параметр исходного C-объявления. |
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_opendir ( DIR * dp , const TCHAR * path )
```

Открыть каталог

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_opendir(dp := input_dp; path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) · [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330)


<a id="method-capi_2dd15c3e258451ba"></a>
## `f_printf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |
| `str` | `const TCHAR *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
int f_printf ( FIL * fp , const TCHAR * str , ... )
```

Поместите форматированную string в файл

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) · [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355)


<a id="method-capi_0a164f301bf89b8c"></a>
## `f_putc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `TCHAR` | Параметр исходного C-объявления. |
| `fp` | `FIL *` | Параметр исходного C-объявления. |

```c
int f_putc ( TCHAR c , FIL * fp )
```

Поместить символ в файл

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\fatfs\f_putc(c := input_c; fp := input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) · [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353)


<a id="method-capi_d1566d0689001688"></a>
## `f_puts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const TCHAR *` | Параметр исходного C-объявления. |
| `cp` | `FIL *` | Параметр исходного C-объявления. |

```c
int f_puts ( const TCHAR * str , FIL * cp )
```

Поместите string в файл

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\fatfs\f_puts(str := input_str; cp := input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) · [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354)


<a id="method-capi_59fbb6e1ff4223b9"></a>
## `f_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |
| `buff` | `void *` | Параметр исходного C-объявления. |
| `btr` | `UINT` | Параметр исходного C-объявления. |
| `br` | `UINT *` | Параметр исходного C-объявления. |

```c
FRESULT f_read ( FIL * fp , void * buff , UINT btr , UINT * br )
```

Чтение данных из файла

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_read(fp := input_fp; buff := input_buff; btr := input_btr; br := input_br)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) · [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325)


<a id="method-capi_4d5f0efef7654c48"></a>
## `f_readdir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dp` | `DIR *` | Параметр исходного C-объявления. |
| `fno` | `FILINFO *` | Параметр исходного C-объявления. |

```c
FRESULT f_readdir ( DIR * dp , FILINFO * fno )
```

Чтение элемента каталога

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_readdir(dp := input_dp; fno := input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) · [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332)


<a id="method-capi_88250c5e2d917287"></a>
## `f_rename`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path_old` | `const TCHAR *` | Параметр исходного C-объявления. |
| `path_new` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_rename ( const TCHAR * path_old , const TCHAR * path_new )
```

Переименовать/переместить файл или каталог

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_rename(path_old := input_path_old; path_new := input_path_new)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) · [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337)


<a id="method-capi_162b2d1a5b8bec64"></a>
## `f_setcp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cp` | `WORD` | Параметр исходного C-объявления. |

```c
FRESULT f_setcp ( WORD cp )
```

Установить текущую кодовую страницу

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_setcp(cp := input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) · [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352)


<a id="method-capi_f44ffb14ab3399f1"></a>
## `f_setlabel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `label` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_setlabel ( const TCHAR * label )
```

Установить метку тома

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_setlabel(label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) · [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346)


<a id="method-capi_04909a77c6946780"></a>
## `f_stat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `fno` | `FILINFO *` | Параметр исходного C-объявления. |

```c
FRESULT f_stat ( const TCHAR * path , FILINFO * fno )
```

Получить статус файла

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_stat(path := input_path; fno := input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) · [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338)


<a id="method-capi_70c715ab40f8b4d8"></a>
## `f_sync`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |

```c
FRESULT f_sync ( FIL * fp )
```

Очистить кэшированные данные записывающего файла

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_sync(fp := input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) · [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329)


<a id="method-capi_414c58f1bb7b512d"></a>
## `f_truncate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |

```c
FRESULT f_truncate ( FIL * fp )
```

Обрезать файл

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_truncate(fp := input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) · [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328)


<a id="method-capi_cb32b6184aa1540f"></a>
## `f_unlink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |

```c
FRESULT f_unlink ( const TCHAR * path )
```

Удалить существующий файл или каталог

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_unlink(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) · [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336)


<a id="method-capi_423a51211db1ed86"></a>
## `f_utime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const TCHAR *` | Параметр исходного C-объявления. |
| `fno` | `const FILINFO *` | Параметр исходного C-объявления. |

```c
FRESULT f_utime ( const TCHAR * path , const FILINFO * fno )
```

Изменить timestamp файла/каталога

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_utime(path := input_path; fno := input_fno)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) · [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340)


<a id="method-capi_39ebf2fc77beda30"></a>
## `f_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FIL *` | Параметр исходного C-объявления. |
| `buff` | `const void *` | Параметр исходного C-объявления. |
| `btw` | `UINT` | Параметр исходного C-объявления. |
| `bw` | `UINT *` | Параметр исходного C-объявления. |

```c
FRESULT f_write ( FIL * fp , const void * buff , UINT btw , UINT * bw )
```

Записать данные в файл

**Native result:** `FRESULT`.

**Форма вызова:**

```lm2
fs\fatfs\f_write(fp := input_fp; buff := input_buff; btw := input_btw; bw := input_bw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) · [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326)


<a id="method-capi_16f5f86e9828ccbc"></a>
## `ff_memalloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msize` | `UINT` | Параметр исходного C-объявления. |

```c
void * ff_memalloc ( UINT msize )
```

Выделить блок memory

**Native result:** `void *`.

**Форма вызова:**

```lm2
fs\fatfs\ff_memalloc(msize := input_msize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) · [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394)


<a id="method-capi_db041e9eb754e70b"></a>
## `ff_memfree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mblock` | `void *` | Параметр исходного C-объявления. |

```c
void ff_memfree ( void * mblock )
```

Свободный блок memory

**Native result:** `void`.

**Форма вызова:**

```lm2
fs\fatfs\ff_memfree(mblock := input_mblock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) · [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395)


<a id="method-capi_70763e2c8a569165"></a>
## `ff_mutex_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vol` | `int` | Параметр исходного C-объявления. |

```c
int ff_mutex_create ( int vol )
```

Создать object синхронизации

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\fatfs\ff_mutex_create(vol := input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) · [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398)


<a id="method-capi_20112cada1e07768"></a>
## `ff_mutex_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vol` | `int` | Параметр исходного C-объявления. |

```c
void ff_mutex_delete ( int vol )
```

Удаление object синхронизации

**Native result:** `void`.

**Форма вызова:**

```lm2
fs\fatfs\ff_mutex_delete(vol := input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) · [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399)


<a id="method-capi_c9bc79d5ae9498a9"></a>
## `ff_mutex_give`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vol` | `int` | Параметр исходного C-объявления. |

```c
void ff_mutex_give ( int vol )
```

Разблокировать object синхронизации

**Native result:** `void`.

**Форма вызова:**

```lm2
fs\fatfs\ff_mutex_give(vol := input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) · [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401)


<a id="method-capi_399423854342c596"></a>
## `ff_mutex_take`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vol` | `int` | Параметр исходного C-объявления. |

```c
int ff_mutex_take ( int vol )
```

Заблокировать object синхронизации

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\fatfs\ff_mutex_take(vol := input_vol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) · [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400)


<a id="method-capi_a0eb8380a2094c06"></a>
## `ff_oem2uni`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `oem` | `WCHAR` | Параметр исходного C-объявления. |
| `cp` | `WORD` | Параметр исходного C-объявления. |

```c
WCHAR ff_oem2uni ( WCHAR oem , WORD cp )
```

function поддержки LFN (определены в ffunicode.c)

**Native result:** `WCHAR`.

**Форма вызова:**

```lm2
fs\fatfs\ff_oem2uni(oem := input_oem; cp := input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L382) · [ff.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L385)


<a id="method-capi_97db878b74e3c424"></a>
## `ff_uni2oem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uni` | `DWORD` | Параметр исходного C-объявления. |
| `cp` | `WORD` | Параметр исходного C-объявления. |

```c
WCHAR ff_uni2oem ( DWORD uni , WORD cp )
```

Преобразование кода Unicode в OEM

**Native result:** `WCHAR`.

**Форма вызова:**

```lm2
fs\fatfs\ff_uni2oem(uni := input_uni; cp := input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) · [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386)


<a id="method-capi_234f37c346faef77"></a>
## `ff_wtoupper`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uni` | `DWORD` | Параметр исходного C-объявления. |

```c
DWORD ff_wtoupper ( DWORD uni )
```

Преобразование верхнего регистра Юникода

**Native result:** `DWORD`.

**Форма вызова:**

```lm2
fs\fatfs\ff_wtoupper(uni := input_uni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) · [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387)


<a id="method-capi_6ece739b2b358b5c"></a>
## `get_fattime`

### Аргументы

Без аргументов.

```c
DWORD get_fattime ( void )
```

function RTC (предоставляется пользователем)

**Native result:** `DWORD`.

**Форма вызова:**

```lm2
fs\fatfs\get_fattime()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ff.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L376) · [ff.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L378)
