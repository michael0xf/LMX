# storage_extra:spiffs — справка по методам

Закреплённая версия исходников: `0.3.7 README version at pinned snapshot`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_987d276ada44983a"></a>
## `SPIFFS_buffer_bytes_for_cache`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | Смонтированный экземпляр SPIFFS с геометрией флеш-памяти, обработчиками, рабочими буферами и состоянием открытых файлов. † |
| `num_pages` | `u32_t` | Число страниц файлов, для которых требуется память кэша. † |

**Тип результата LMX:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_cache ( spiffs * fs , u32_t num_pages )
```

Возвращает количество byte, необходимое для buffer cache, учитывая количество страниц cache.

**Нативный результат:** `u32_t`.

**Форма вызова [`SPIFFS_buffer_bytes_for_cache`](../fs.lm2#L4299):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-20)

Источник: [spiffs.h:811](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L811) · [spiffs.h:815](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815) · [spiffs.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L811)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_buffer_bytes_for_cache](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815)


<a id="method-capi_cbd45b4bc8c53f12"></a>
## `SPIFFS_buffer_bytes_for_filedescs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | Смонтированный экземпляр SPIFFS с геометрией флеш-памяти, обработчиками, рабочими буферами и состоянием открытых файлов. † |
| `num_descs` | `u32_t` | Число одновременно используемых файловых дескрипторов, для которых запрашивается память. † |

**Тип результата LMX:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_filedescs ( spiffs * fs , u32_t num_descs )
```

Возвращает количество byte, необходимое для buffer file descriptor при заданном количестве file descriptor.

**Нативный результат:** `u32_t`.

**Форма вызова [`SPIFFS_buffer_bytes_for_filedescs`](../fs.lm2#L4287):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-16)

Источник: [spiffs.h:804](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L804) · [spiffs.h:808](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808) · [spiffs.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L804)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_buffer_bytes_for_filedescs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808)


<a id="method-capi_faad740fc7c28d8f"></a>
## `SPIFFS_bytes_to_ix_map_entries`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `bytes` | `u32_t` | количество byte данных файла для сопоставления |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_bytes_to_ix_map_entries ( spiffs * fs , u32_t bytes )
```

Служебная function для получения количества записей spiffs_page_ix, которые должен содержать buffer карты, чтобы сопоставить заданный объем данных файла в byte. См. function SPIFFS_ix_map и SPIFFS_ix_map_entries_to_bytes.

**Результат:** необходимое количество элементов в array spiffs_page_ix, необходимое для отображения заданного количества byte в файле

**Форма вызова [`SPIFFS_bytes_to_ix_map_entries`](../fs.lm2#L4260):**

```lm2
fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1416)

Источник: [spiffs.h:770](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L770) · [spiffs.h:779](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_bytes_to_ix_map_entries](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)


<a id="method-capi_031d6b881f475947"></a>
## `SPIFFS_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_check ( spiffs * fs )
```

Запускает проверку целостности данной файловой системы.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_check`](../fs.lm2#L4325):**

```lm2
fs\spiffs\SPIFFS_check(input_fs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1147)

Источник: [spiffs.h:601](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L601) · [spiffs.h:605](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_check](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)


<a id="method-capi_cbb5602700c22c54"></a>
## `SPIFFS_clearerr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

```c
void SPIFFS_clearerr ( spiffs * fs )
```

Удаляет последнюю ошибку.

**Нативный результат:** `void`.

**Форма вызова [`SPIFFS_clearerr`](../fs.lm2#L4362):**

```lm2
fs\spiffs\SPIFFS_clearerr(input_fs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-179)

Источник: [spiffs.h:570](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L570) · [spiffs.h:574](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_clearerr](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)


<a id="method-capi_173f1b6ea97c8787"></a>
## `SPIFFS_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла, который нужно закрыть |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_close ( spiffs * fs , spiffs_file fh )
```

Закрывает дескриптор файла. Если есть ожидающие операции записи, они завершаются перед закрытием.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_close`](../fs.lm2#L4022):**

```lm2
fs\spiffs\SPIFFS_close(input_fs input_fh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-894)

Источник: [spiffs.h:531](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L531) · [spiffs.h:536](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_close](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)


<a id="method-capi_d1d0605692f34462"></a>
## `SPIFFS_closedir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@spiffs_DIR` | stream каталога, который нужно закрыть |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_closedir ( spiffs_DIR * d )
```

Закрывает stream каталога

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_closedir`](../fs.lm2#L4379):**

```lm2
fs\spiffs\SPIFFS_closedir(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1140)

Источник: [spiffs.h:587](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L587) · [spiffs.h:591](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_closedir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)


<a id="method-capi_3b805087fd28709b"></a>
## `SPIFFS_creat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const_char_ptr` | путь нового файла |
| `mode` | `spiffs_mode` | игнорируется, для соответствия posix |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_creat ( spiffs * fs , const char * path , spiffs_mode mode )
```

Создает новый файл.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_creat`](../fs.lm2#L3942):**

```lm2
fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-184)

Источник: [spiffs.h:403](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L403) · [spiffs.h:409](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_creat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)


<a id="method-capi_cb9acf17835425ae"></a>
## `SPIFFS_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла для проверки |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_eof ( spiffs * fs , spiffs_file fh )
```

Проверьте, достиг ли EOF.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_eof`](../fs.lm2#L4029):**

```lm2
fs\spiffs\SPIFFS_eof(input_fs input_fh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1238)

Источник: [spiffs.h:686](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L686) · [spiffs.h:691](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_eof](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)


<a id="method-capi_064dc8b54420982e"></a>
## `SPIFFS_errno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_errno ( spiffs * fs )
```

Возвращает последнюю ошибку последней операции с файлом.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_errno`](../fs.lm2#L4331):**

```lm2
fs\spiffs\SPIFFS_errno(input_fs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-175)

Источник: [spiffs.h:564](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L564) · [spiffs.h:568](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_errno](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)


<a id="method-capi_cbcbaa717885764c"></a>
## `SPIFFS_fflush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла для очистки |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_fflush ( spiffs * fs , spiffs_file fh )
```

Сбрасывает все ожидающие операции записи из cache для данного файла.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fflush`](../fs.lm2#L4036):**

```lm2
fs\spiffs\SPIFFS_fflush(input_fs input_fh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-877)

Источник: [spiffs.h:524](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L524) · [spiffs.h:529](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fflush](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)


<a id="method-capi_dca7746b18558b3d"></a>
## `SPIFFS_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_format ( spiffs * fs )
```

Форматирует всю файловую систему. Все данные будут потеряны. Файловая система не должна быть смонтирована при вызове этого метода.

NB: форматирование неудобно. Из-за обратной совместимости перед форматированием необходимо вызвать SPIFFS_mount, чтобы настроить файловую систему.
Если SPIFFS_mount завершается успешно, перед вызовом SPIFFS_format необходимо вызвать SPIFFS_unmount.
В случае сбоя SPIFFS_mount можно вызвать SPIFFS_format напрямую, без предварительного вызова SPIFFS_unmount.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_format`](../fs.lm2#L4337):**

```lm2
fs\spiffs\SPIFFS_format(input_fs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-30)

Источник: [spiffs.h:621](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L621) · [spiffs.h:634](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_format](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)


<a id="method-capi_b0f084af325fcfbc"></a>
## `SPIFFS_fremove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла, который нужно удалить |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_fremove ( spiffs * fs , spiffs_file fh )
```

Удаляет файл по дескриптору файла

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fremove`](../fs.lm2#L4043):**

```lm2
fs\spiffs\SPIFFS_fremove(input_fs input_fh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-694)

Источник: [spiffs.h:492](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L492) · [spiffs.h:497](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fremove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)


<a id="method-capi_5234e69ce0b9efd2"></a>
## `SPIFFS_fstat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла для статистики |
| `s` | `@spiffs_stat` | структура статистики для заполнения |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_fstat ( spiffs * fs , spiffs_file fh , spiffs_stat * s )
```

Получает статус файла по дескриптору файла

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fstat`](../fs.lm2#L4159):**

```lm2
fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-817)

Источник: [spiffs.h:516](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L516) · [spiffs.h:522](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fstat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)


<a id="method-capi_00062190d14f2844"></a>
## `SPIFFS_ftruncate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла, который нужно обрезать |
| `new_size` | `u32_t` | новый размер должен быть меньше существующего размера файла |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_ftruncate ( spiffs * fs , spiffs_file fh , u32_t new_size )
```

Усекает файл до заданного размера

**Результат:** 0 в случае успеха, в противном случае — error code.

**Форма вызова [`SPIFFS_ftruncate`](../fs.lm2#L4195):**

```lm2
fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-729)

Источник: [spiffs.h:499](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L499) · [spiffs.h:506](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ftruncate](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)


<a id="method-capi_460b0907e5239997"></a>
## `SPIFFS_fupdate_meta`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | file handle |
| `meta` | `const_void_ptr` | новые метаданные. должна иметь длину SPIFFS_OBJ_META_LEN byte. |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_fupdate_meta ( spiffs * fs , spiffs_file fh , const void * meta )
```

Обновляет метаданные файла

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fupdate_meta`](../fs.lm2#L4091):**

```lm2
fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1011)

Источник: [spiffs.h:555](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L555) · [spiffs.h:561](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_fupdate_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)


<a id="method-capi_0174057ca7a93fa8"></a>
## `SPIFFS_gc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `size` | `u32_t` | количество byte, которое должно быть освобождено |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_gc ( spiffs * fs , u32_t size )
```

Попытается освободить место для заданного количества byte в файловой системе путем перемещения страниц и стирания блоков. Если это физически невозможно, err_no будет установлен на SPIFFS_ERR_FULL. Если такое количество (или больше) свободного места уже есть, SPIFFS_gc автоматически вернется. Рекомендуется вызвать SPIFFS_info перед вызовом этого method, чтобы определить, какое количество byte нужно передать.

NB: garbage collector вызывается автоматически, когда spiffs требуются свободные страницы. Целью этой function является предоставление возможности выполнять фоновую уборку, когда пользователь знает, что система простаивает.

Используйте с осторожностью.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_gc`](../fs.lm2#L4314):**

```lm2
fs\spiffs\SPIFFS_gc(input_fs input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1219)

Источник: [spiffs.h:667](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L667) · [spiffs.h:684](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_gc](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)


<a id="method-capi_5c1f460d045df2e3"></a>
## `SPIFFS_gc_quick`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `max_free_pages` | `u16_t` | максимальное разрешенное количество свободных страниц в блоке |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_gc_quick ( spiffs * fs , u16_t max_free_pages )
```

Пытается найти блок, в котором удалено большинство или все страницы, и стереть этот блок, если он найден. Не заботится о выравнивании износа. Не перемещает страницы. Если parameter max_free_pages установлен на 0, будут выбраны только блоки только с удаленными страницами.

NB: garbage collector вызывается автоматически, когда spiffs требуются свободные страницы. Целью этой function является предоставление возможности выполнять фоновую уборку, когда пользователь знает, что система простаивает.

Используйте с осторожностью.

Установка max_free_pages значения больше нуля в конечном итоге приведет к большему износу флэш-памяти, поскольку блок, содержащий свободные страницы, может быть удален.

Для err_no будет установлено значение SPIFFS_OK, если блок был найден и удален, SPIFFS_ERR_NO_DELETED_BLOCK, если соответствующий блок не найден или другая ошибка.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_gc_quick`](../fs.lm2#L4245):**

```lm2
fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1199)

Источник: [spiffs.h:642](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L642) · [spiffs.h:665](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_gc_quick](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)


<a id="method-capi_2736da3112d6b159"></a>
## `SPIFFS_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `total` | `@u32_t` | общее количество byte в файловой системе |
| `used` | `@u32_t` | используемое количество byte в файловой системе |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_info ( spiffs * fs , u32_t * total , u32_t * used )
```

Возвращает общее количество доступных byte и количество использованных byte. Это приблизительная оценка, которая зависит от того, много ли файлов с небольшим количеством данных или мало файлов с большим количеством данных. NB: Если использованное количество byte превышает общее количество byte, должен запуститься SPIFFS_check. Это указывает на потерю мощности в разгар событий. В худшем случае (повторяющиеся сбои питания при исправлении или сборке мусора) вам, возможно, придется удалить некоторые файлы.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_info`](../fs.lm2#L4009):**

```lm2
fs\spiffs\SPIFFS_info(input_fs input_total input_used)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1174)

Источник: [spiffs.h:607](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L607) · [spiffs.h:619](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_info](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)


<a id="method-capi_e299f66c1cbf6e30"></a>
## `SPIFFS_ix_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | file handle для сопоставления |
| `map` | `@spiffs_ix_map` | структура spiffs_ix_map, описывающая карту index |
| `offset` | `u32_t` | абсолютное offset файла, где начинать карту index |
| `len` | `u32_t` | длина отображения в фактических byte файла |
| `map_buf` | `@spiffs_page_ix` | buffer array для поиска данных — количество необходимых элементов в array можно получить из function SPIFFS_bytes_to_ix_map_entries, учитывая длину |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_ix_map ( spiffs * fs , spiffs_file fh , spiffs_ix_map * map , u32_t offset , u32_t len , spiffs_page_ix * map_buf )
```

Сопоставляет поиск index первого уровня с заданной картой memory. Это ускорит чтение больших файлов, поскольку карта memory будет использоваться для поиска страниц данных, а не для поиска index на физическом носителе. При сопоставлении обнаруживаются все затронутые index и информация копируется в array. Можно сопоставить весь файл или только его части. Карта index будет охватывать содержимое файла от offset argument до argument (offset+длина) включительно. Допустимо отображать более длинный диапазон, чем текущий размер файла. Карта будет заполняться по мере роста файла. При сборке мусора и перемещении страниц данных файла array карт будет автоматически обновляться. Не изменяйте array карты, поскольку он содержит ссылки на страницы данных. Изменение его извне приведет к повреждению любых будущих показаний с использованием этого file descriptor. Карта больше не будет использоваться, когда file descriptor закрыт или файл не сопоставлен. Это может быть полезно для получения более быстрого и более детерминированного времени при чтении больших файлов или при поиске и чтении большого количества файлов в файле.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_ix_map`](../fs.lm2#L4144):**

```lm2
fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1296)

Источник: [spiffs.h:718](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L718) · [spiffs.h:745](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_map](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)


<a id="method-capi_fd36db41e0b707f7"></a>
## `SPIFFS_ix_map_entries_to_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `map_page_ix_entries` | `u32_t` | количество записей в array spiffs_page_ix |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_ix_map_entries_to_bytes ( spiffs * fs , u32_t map_page_ix_entries )
```

Служебная function для количества byte данных файла, которые могут быть сопоставлены при сопоставлении файла с buffer, имеющим заданное количество записей spiffs_page_ix. См. function SPIFFS_ix_map и SPIFFS_bytes_to_ix_map_entries.

**Результат:** количество данных файла в byte, которые могут быть сопоставлены с учетом buffer карты, имеющего заданное количество записей spiffs_page_ix

**Форма вызова [`SPIFFS_ix_map_entries_to_bytes`](../fs.lm2#L4275):**

```lm2
fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1422)

Источник: [spiffs.h:781](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L781) · [spiffs.h:790](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_map_entries_to_bytes](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)


<a id="method-capi_9164d3b0c2a61b3a"></a>
## `SPIFFS_ix_remap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | handle сопоставленного файла для переназначения |
| `offs` | `u32_t` | Байтовое смещение файла, с которого начинается переназначенное окно карты индексов. † |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_ix_remap ( spiffs * fs , spiffs_file fh , u32_t offs )
```

Перемещает offset для карты index, заданной в function SPIFFS_ix_map. Части или весь buffer карты будут перезаселены.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_ix_remap`](../fs.lm2#L4210):**

```lm2
fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1353)

Источник: [spiffs.h:761](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L761) · [spiffs.h:768](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768) · [spiffs.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L761)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_remap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768)


<a id="method-capi_0a84ba82c555a96d"></a>
## `SPIFFS_ix_unmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | file handle для отмены сопоставления |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_ix_unmap ( spiffs * fs , spiffs_file fh )
```

Отменяет поиск по index из этого дескриптора файла. Все последующие чтения будут проходить как обычно, требуя чтения index первого уровня с физического носителя. Карта и buffer карты, заданные в function SPIFFS_ix_map, больше не будут ссылаться на spiffs. Нет строгой необходимости отменять сопоставление файла перед его закрытием, поскольку закрытие файла автоматически отменяет сопоставление.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_ix_unmap`](../fs.lm2#L4053):**

```lm2
fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1330)

Источник: [spiffs.h:748](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L748) · [spiffs.h:759](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_ix_unmap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)


<a id="method-capi_5cc8653fdc3557d3"></a>
## `SPIFFS_lseek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла |
| `offs` | `s32_t` | сколько/куда переместить offset |
| `whence` | `int` | если SPIFFS_SEEK_SET, offset файла должно быть установлено в byte offset. Если SPIFFS_SEEK_CUR, offset файла должно быть установлено в его текущее местоположение плюс offset. Если SPIFFS_SEEK_END, offset файла должно быть установлено в размер файла плюс offset, которое должно быть отрицательным. |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_lseek ( spiffs * fs , spiffs_file fh , s32_t offs , int whence )
```

Перемещает offset файла чтения/записи. Результирующее offset возвращается или отрицательное в случае ошибки. Таким образом, lseek(fs, fd, 0, SPIFFS_SEEK_CUR)  вернет текущее offset.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_lseek`](../fs.lm2#L4179):**

```lm2
fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-599)

Источник: [spiffs.h:473](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L473) · [spiffs.h:483](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_lseek](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)


<a id="method-capi_ba9e4ef8efb9bb83"></a>
## `SPIFFS_mount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `config` | `@spiffs_config` | физическая и логическая конфигурация файловой системы |
| `work` | `@u8_t` | рабочий buffer memory, содержащий byte 2*config->log_page_size, используемые во всех операциях с файловой системой. |
| `fd_space` | `@u8_t` | memory для file descriptor |
| `fd_space_size` | `u32_t` | размер memory file descriptor |
| `cache` | `@` | memory для cache, может быть нулевой |
| `cache_size` | `u32_t` | размер cache |
| `check_cb_f` | `spiffs_check_callback` | callback для создания отчетов во время проверок согласованности |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_mount ( spiffs * fs , spiffs_config * config , u8_t * work , u8_t * fd_space , u32_t fd_space_size , void * cache , u32_t cache_size , spiffs_check_callback check_cb_f )
```

Инициализирует динамические parameter файловой системы и монтирует файловую систему. Если SPIFFS_USE_MAGIC включен, монтирование может завершиться неудачно с SPIFFS_ERR_NOT_A_FS, если флэш-память не содержит распознаваемой файловой системы. В этом случае перед перемонтированием необходимо вызвать SPIFFS_format.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_mount`](../fs.lm2#L3970):**

```lm2
fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-71)

Источник: [spiffs.h:376](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L376) · [spiffs.h:391](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_mount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)


<a id="method-capi_9f858b4a3277e95d"></a>
## `SPIFFS_mounted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `u8_t`.

```c
u8_t SPIFFS_mounted ( spiffs * fs )
```

Возвращает ненулевое значение, если spiffs смонтирован, или ноль, если он не смонтирован.

**Нативный результат:** `u8_t`.

**Форма вызова [`SPIFFS_mounted`](../fs.lm2#L4353):**

```lm2
fs\spiffs\SPIFFS_mounted(input_fs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-26)

Источник: [spiffs.h:636](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L636) · [spiffs.h:640](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_mounted](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)


<a id="method-capi_7828c9983e54fee1"></a>
## `SPIFFS_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const_char_ptr` | путь нового файла |
| `flags` | `spiffs_flags` | flag для команды открытия могут быть комбинацией SPIFFS_O_APPEND, SPIFFS_O_TRUNC, SPIFFS_O_CREAT, SPIFFS_O_RDONLY, SPIFFS_O_WRONLY, SPIFFS_O_RDWR, SPIFFS_O_DIRECT, SPIFFS_O_EXCL |
| `mode` | `spiffs_mode` | игнорируется, для соответствия posix |

**Тип результата LMX:** `spiffs_file`.

```c
spiffs_file SPIFFS_open ( spiffs * fs , const char * path , spiffs_flags flags , spiffs_mode mode )
```

Открывает/создает файл.

**Нативный результат:** `spiffs_file`.

**Форма вызова [`SPIFFS_open`](../fs.lm2#L3927):**

```lm2
fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-209)

Источник: [spiffs.h:411](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L411) · [spiffs.h:420](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_open](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)


<a id="method-capi_e73c615f884b2035"></a>
## `SPIFFS_open_by_dirent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `e` | `@struct_spiffs_dirent` | запись в каталоге файла |
| `flags` | `spiffs_flags` | flag для команды открытия могут представлять собой комбинации SPIFFS_APPEND, SPIFFS_TRUNC, SPIFFS_CREAT, SPIFFS_RD_ONLY, SPIFFS_WR_ONLY, SPIFFS_RDWR, SPIFFS_DIRECT. SPIFFS_CREAT , в этом случае они не будут иметь никакого эффекта. |
| `mode` | `spiffs_mode` | игнорируется, для соответствия posix |

**Тип результата LMX:** `spiffs_file`.

```c
spiffs_file SPIFFS_open_by_dirent ( spiffs * fs , struct spiffs_dirent * e , spiffs_flags flags , spiffs_mode mode )
```

Открывает файл по указанной записи каталога. В целях оптимизации при обходе файловой системы с помощью SPIFFS_readdir обычному SPIFFS_open потребуется снова пройти через файловую систему, чтобы найти файл, в то время как SPIFFS_open_by_dirent уже знает, где находится файл.

**Нативный результат:** `spiffs_file`.

**Форма вызова [`SPIFFS_open_by_dirent`](../fs.lm2#L3991):**

```lm2
fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-290)

Источник: [spiffs.h:422](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L422) · [spiffs.h:435](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_open_by_dirent](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)


<a id="method-capi_6b5a3d4c7e487728"></a>
## `SPIFFS_open_by_page`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `page_ix` | `spiffs_page_ix` | index страницы |
| `flags` | `spiffs_flags` | flag для команды открытия могут представлять собой комбинации SPIFFS_APPEND, SPIFFS_TRUNC, SPIFFS_CREAT, SPIFFS_RD_ONLY, SPIFFS_WR_ONLY, SPIFFS_RDWR, SPIFFS_DIRECT. SPIFFS_CREAT , в этом случае они не будут иметь никакого эффекта. |
| `mode` | `spiffs_mode` | игнорируется, для соответствия posix |

**Тип результата LMX:** `spiffs_file`.

```c
spiffs_file SPIFFS_open_by_page ( spiffs * fs , spiffs_page_ix page_ix , spiffs_flags flags , spiffs_mode mode )
```

Открывает файл по заданному index страницы. В целях оптимизации файл открывается путем прямого указания index страницы во флэш-памяти spi. Если index страницы не указывает на заголовок файла, возвращается SPIFFS_ERR_NOT_A_FILE.

**Нативный результат:** `spiffs_file`.

**Форма вызова [`SPIFFS_open_by_page`](../fs.lm2#L4230):**

```lm2
fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-323)

Источник: [spiffs.h:437](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L437) · [spiffs.h:451](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_open_by_page](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)


<a id="method-capi_9455808d5c3552c4"></a>
## `SPIFFS_opendir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `name` | `const_char_ptr` | название каталога |
| `d` | `@spiffs_DIR` | pointer stream каталога, который необходимо заполнить |

**Тип результата LMX:** `@spiffs_DIR`.

```c
spiffs_DIR * SPIFFS_opendir ( spiffs * fs , const char * name , spiffs_DIR * d )
```

Открывает stream каталога, соответствующий данному имени. stream располагается в первой записи каталога. В водородных сборках argument имени игнорируется, поскольку водородные сборки всегда соответствуют плоской файловой structure — без каталогов.

**Нативный результат:** `spiffs_DIR *`.

**Форма вызова [`SPIFFS_opendir`](../fs.lm2#L3894):**

```lm2
fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1045)

Источник: [spiffs.h:576](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L576) · [spiffs.h:585](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_opendir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)


<a id="method-capi_d2d4d784d9a22385"></a>
## `SPIFFS_probe_fs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@spiffs_config` | основные части физической и логической конфигурации файловой системы. |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_probe_fs ( spiffs_config * config )
```

Специальная function. Это принимает структуру конфигурации spiffs и возвращает количество блоков, в которых была отформатирована эта файловая система. Эта function полагается на то, что в данной структуре конфигурации правильно установлена следующая информация:

phys_addr, log_page_size,  и log_block_size.

Кроме того, в структуре конфигурации должен быть установлен hal_read_f.

При вызове этой function необходимо быть уверенным в правильном размере страницы и правильности физического адреса в исследуемой файловой системе. Не проверяется, действительно ли phys_addr указывает на начало файловой системы, поэтому можно получить ложное срабатывание, если ввести phys_addr где-то в середине файловой системы на границе блока. Кроме того, не проверяется, правильный ли размер страницы. Если это не так, будут возвращены странные размеры файловой системы.

Если эта function обнаруживает файловую систему, она возвращает предполагаемый размер файловой системы, который можно использовать для установки phys_size.

В противном случае возвращается ошибка, указывающая, почему она не рассматривается как файловая система.

Примечание: эта function не защищена макросами SPIFFS_LOCK и SPIFFS_UNLOCK. Он возвращает error code напрямую, а не так, как читает SPIFFS_errno.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_probe_fs`](../fs.lm2#L4391):**

```lm2
fs\spiffs\SPIFFS_probe_fs(input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-63)

Источник: [spiffs.h:343](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L343) · [spiffs.h:373](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_probe_fs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)


<a id="method-capi_5066c634cb8c45e1"></a>
## `SPIFFS_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла |
| `buf` | `@` | куда поместить прочитанные данные |
| `len` | `s32_t` | сколько читать |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_read ( spiffs * fs , spiffs_file fh , void * buf , s32_t len )
```

Читает из заданного дескриптора файла.

**Результат:** количество прочитанных byte или -1 в случае ошибки

**Форма вызова [`SPIFFS_read`](../fs.lm2#L4109):**

```lm2
fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-424)

Источник: [spiffs.h:453](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L453) · [spiffs.h:461](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_read](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)


<a id="method-capi_b4ad350957b1335f"></a>
## `SPIFFS_readdir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@spiffs_DIR` | pointer на stream каталога |
| `e` | `@struct_spiffs_dirent` | прямая структура, которая будет заполнена |

**Тип результата LMX:** `@struct_spiffs_dirent`.

```c
struct spiffs_dirent * SPIFFS_readdir ( spiffs_DIR * d , struct spiffs_dirent * e )
```

Считывает каталог в заданную структуру spifs_dirent.

**Результат:** null, если ошибка или конец stream, иначе возвращается указанный адрес

**Форма вызова [`SPIFFS_readdir`](../fs.lm2#L3834):**

```lm2
fs\spiffs\SPIFFS_readdir(input_d input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1103)

Источник: [spiffs.h:593](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L593) · [spiffs.h:599](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_readdir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)


<a id="method-capi_d73c4f68368b6d7d"></a>
## `SPIFFS_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const_char_ptr` | путь к файлу, который нужно удалить |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_remove ( spiffs * fs , const char * path )
```

Удаляет файл по пути

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_remove`](../fs.lm2#L3847):**

```lm2
fs\spiffs\SPIFFS_remove(input_fs input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-651)

Источник: [spiffs.h:485](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L485) · [spiffs.h:490](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_remove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)


<a id="method-capi_4fdf5f03beb3949b"></a>
## `SPIFFS_rename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `old` | `const_char_ptr` | путь к файлу для переименования |
| `newPath` | `const_char_ptr` | новый путь к файлу |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_rename ( spiffs * fs , const char * old , const char * newPath )
```

Переименовывает файл

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_rename`](../fs.lm2#L3862):**

```lm2
fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-915)

Источник: [spiffs.h:538](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L538) · [spiffs.h:544](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_rename](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)


<a id="method-capi_f1174040a3d05cbb"></a>
## `SPIFFS_set_file_callback_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `cb_func` | `spiffs_file_callback` | callback при файловых операциях |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_set_file_callback_func ( spiffs * fs , spiffs_file_callback cb_func )
```

Регистрирует callback, которая отслеживает операции с заголовками файлов. Обратите внимание, что этот callback вызывается из внутренних механизмов spiffs. Любые операции с фактической файловой системой, из которой выполняется callback в этом callback, наверняка все испортят - не делайте этого. Это можно использовать для отслеживания местонахождения файлов и их перемещения во время garbage collection, что, в свою очередь, можно использовать для построения таблиц местоположений в оперативной памяти. При использовании совместно с SPIFFS_open_by_page это может повысить производительность при открытии большого количества файлов. Должен быть вызван после монтирования.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_set_file_callback_func`](../fs.lm2#L4076):**

```lm2
fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1286)

Источник: [spiffs.h:700](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L700) · [spiffs.h:714](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_set_file_callback_func](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)


<a id="method-capi_3e398e7ee15d5ca2"></a>
## `SPIFFS_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const_char_ptr` | путь к файлу stat |
| `s` | `@spiffs_stat` | структура статистики для заполнения |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_stat ( spiffs * fs , const char * path , spiffs_stat * s )
```

Получает статус файла по пути

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_stat`](../fs.lm2#L3909):**

```lm2
fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-795)

Источник: [spiffs.h:508](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L508) · [spiffs.h:514](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_stat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)


<a id="method-capi_fd1061728c57b3a0"></a>
## `SPIFFS_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла для проверки |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_tell ( spiffs * fs , spiffs_file fh )
```

Получить позицию в файле.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_tell`](../fs.lm2#L4060):**

```lm2
fs\spiffs\SPIFFS_tell(input_fs input_fh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1262)

Источник: [spiffs.h:693](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L693) · [spiffs.h:698](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_tell](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)


<a id="method-capi_bc3e2686f725ce0d"></a>
## `SPIFFS_unmount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

```c
void SPIFFS_unmount ( spiffs * fs )
```

Размонтирует файловую систему. Все file handle будут очищены от всех кэшированных записей и закрыты.

**Нативный результат:** `void`.

**Форма вызова [`SPIFFS_unmount`](../fs.lm2#L4368):**

```lm2
fs\spiffs\SPIFFS_unmount(input_fs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-155)

Источник: [spiffs.h:396](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L396) · [spiffs.h:401](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_unmount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)


<a id="method-capi_ecabda1cb65f9601"></a>
## `SPIFFS_update_meta`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `name` | `const_char_ptr` | Имя файла SPIFFS, определяющее объект изменения пользовательских метаданных. † |
| `meta` | `const_void_ptr` | новые метаданные. должна иметь длину SPIFFS_OBJ_META_LEN byte. |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_update_meta ( spiffs * fs , const char * name , const void * meta )
```

Обновляет метаданные файла

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_update_meta`](../fs.lm2#L3877):**

```lm2
fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-971)

Источник: [spiffs.h:547](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L547) · [spiffs.h:553](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553) · [spiffs.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L547)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_update_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553)


<a id="method-capi_9c3719bb0e0fe071"></a>
## `SPIFFS_vis`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_vis ( spiffs * fs )
```

Распечатывает визуализацию файловой системы.

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_vis`](../fs.lm2#L4343):**

```lm2
fs\spiffs\SPIFFS_vis(input_fs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1430)

Источник: [spiffs.h:796](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L796) · [spiffs.h:800](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_vis](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)


<a id="method-capi_9d3ee9e9dc17d877"></a>
## `SPIFFS_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла |
| `buf` | `@` | данные для записи |
| `len` | `s32_t` | сколько написать |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_write ( spiffs * fs , spiffs_file fh , void * buf , s32_t len )
```

Записывает в заданный дескриптор файла.

**Результат:** количество записанных byte или -1 в случае ошибки

**Форма вызова [`SPIFFS_write`](../fs.lm2#L4119):**

```lm2
fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [spiffs_hydrogen.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-458)

Источник: [spiffs.h:463](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L463) · [spiffs.h:471](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: spiffs: SPIFFS_write](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)
