# storage_extra:spiffs — справка по методам

Закреплённая версия исходников: `0.3.7 README version at pinned snapshot`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `SPIFFS_read`

В смонтированной SPIFFS откроем для чтения файл `LMX` из трёх байтов. Предоставим трёхбайтовый буфер и начнём с позиции 0.

```lm2
ReadThreeBytes:
    @fs\spiffs\spiffs: filesystem
    fs\spiffs\spiffs_file: file
    @: buffer
    return: fs\spiffs\s32_t
    run:
        fs\spiffs\s32_t: count := 3
        return: fs\spiffs\SPIFFS_read(filesystem file buffer count)
```

Функция возвращает 3, то есть фактически прочитанную длину. Буфер содержит буквы L, M и X.

[`SPIFFS_read`](#method-capi_5066c634cb8c45e1)

## Практические примеры

- [Сохранить файл SPIFFS в модели флеш-памяти](#scenario-more_data_spiffs_remount)

## Примеры вызовов

[`SPIFFS_bytes_to_ix_map_entries`](#worked-capi_faad740fc7c28d8f)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_987d276ada44983a"></a>
## `SPIFFS_buffer_bytes_for_cache`

Возвращает количество byte, необходимое для buffer cache, учитывая количество страниц cache.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | Смонтированный экземпляр SPIFFS с геометрией флеш-памяти, обработчиками, рабочими буферами и состоянием открытых файлов. † |
| `num_pages` | `u32_t` | Число страниц файлов, для которых требуется память кэша. † |

**Тип результата LMX:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_cache ( spiffs * fs , u32_t num_pages )
```

**Нативный результат:** `u32_t`.

**Форма вызова [`SPIFFS_buffer_bytes_for_cache`](../fs.lm2#L4366):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
```

**Реализация C:** [spiffs_hydrogen.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-20)

Источник: [spiffs.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-811) · [Адаптер LMX: fs.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4358) · [spiffs.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-815) · [Адаптер LMX: fs.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4358) · [spiffs.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-811) · [Адаптер LMX: fs.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4358)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:815 (spiffs: SPIFFS_buffer_bytes_for_cache)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-815) · [Адаптер LMX: fs.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4358)


<a id="method-capi_cbd45b4bc8c53f12"></a>
## `SPIFFS_buffer_bytes_for_filedescs`

Возвращает количество byte, необходимое для buffer file descriptor при заданном количестве file descriptor.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | Смонтированный экземпляр SPIFFS с геометрией флеш-памяти, обработчиками, рабочими буферами и состоянием открытых файлов. † |
| `num_descs` | `u32_t` | Число одновременно используемых файловых дескрипторов, для которых запрашивается память. † |

**Тип результата LMX:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_filedescs ( spiffs * fs , u32_t num_descs )
```

**Нативный результат:** `u32_t`.

**Форма вызова [`SPIFFS_buffer_bytes_for_filedescs`](../fs.lm2#L4354):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
```

**Реализация C:** [spiffs_hydrogen.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-16)

Источник: [spiffs.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-804) · [Адаптер LMX: fs.lm2:4346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4346) · [spiffs.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-808) · [Адаптер LMX: fs.lm2:4346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4346) · [spiffs.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-804) · [Адаптер LMX: fs.lm2:4346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4346)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:808 (spiffs: SPIFFS_buffer_bytes_for_filedescs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-808) · [Адаптер LMX: fs.lm2:4346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4346)


<a id="method-capi_faad740fc7c28d8f"></a>
## `SPIFFS_bytes_to_ix_map_entries`

Служебная function для получения количества записей spiffs_page_ix, которые должен содержать buffer карты, чтобы сопоставить заданный объем данных файла в byte. См. function SPIFFS_ix_map и SPIFFS_ix_map_entries_to_bytes.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `bytes` | `u32_t` | количество byte данных файла для сопоставления |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_bytes_to_ix_map_entries ( spiffs * fs , u32_t bytes )
```

**Результат:** необходимое количество элементов в array spiffs_page_ix, необходимое для отображения заданного количества byte в файле

**Форма вызова [`SPIFFS_bytes_to_ix_map_entries`](../fs.lm2#L4327):**

```lm2
fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
```

<a id="worked-capi_faad740fc7c28d8f"></a>
**Пример на LMX · `SPIFFS_bytes_to_ix_map_entries`**

Для участка файла длиной 4096 байт подготовлена таблица из 32 номеров страниц. Проверим её размер до заполнения.

```lm2
fs\spiffs\u32_t: byteCount := 4096
fs\spiffs\s32_t: entries := fs\spiffs\SPIFFS_bytes_to_ix_map_entries(volume byteCount)
int: fits := entries > 0 && entries <= 32
```

Функция учитывает размер страницы и запас на смещение внутри неё. Если `fits` равно 1, выделенных мест достаточно.

**Реализация C:** [spiffs_hydrogen.c:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1416)

Источник: [spiffs.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-770) · [Адаптер LMX: fs.lm2:4317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4317) · [spiffs.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-779) · [Адаптер LMX: fs.lm2:4317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4317)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:779 (spiffs: SPIFFS_bytes_to_ix_map_entries)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-779) · [Адаптер LMX: fs.lm2:4317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4317)


<a id="method-capi_031d6b881f475947"></a>
## `SPIFFS_check`

Запускает проверку целостности данной файловой системы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_check ( spiffs * fs )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_check`](../fs.lm2#L4392):**

```lm2
fs\spiffs\SPIFFS_check(input_fs)
```

**Реализация C:** [spiffs_hydrogen.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1147)

Источник: [spiffs.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-601) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-605) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:605 (spiffs: SPIFFS_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-605) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)


<a id="method-capi_cbb5602700c22c54"></a>
## `SPIFFS_clearerr`

Удаляет последнюю ошибку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

```c
void SPIFFS_clearerr ( spiffs * fs )
```

**Нативный результат:** `void`.

**Форма вызова [`SPIFFS_clearerr`](../fs.lm2#L4429):**

```lm2
fs\spiffs\SPIFFS_clearerr(input_fs)
```

**Реализация C:** [spiffs_hydrogen.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-179)

Источник: [spiffs.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-570) · [Адаптер LMX: fs.lm2:4424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424) · [spiffs.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-574) · [Адаптер LMX: fs.lm2:4424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:574 (spiffs: SPIFFS_clearerr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-574) · [Адаптер LMX: fs.lm2:4424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)


<a id="method-capi_173f1b6ea97c8787"></a>
## `SPIFFS_close`

Закрывает дескриптор файла. Если есть ожидающие операции записи, они завершаются перед закрытием.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла, который нужно закрыть |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_close ( spiffs * fs , spiffs_file fh )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_close`](../fs.lm2#L4090):**

```lm2
fs\spiffs\SPIFFS_close(input_fs input_fh)
```

**Реализация C:** [spiffs_hydrogen.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-894)

Источник: [spiffs.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-531) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-536) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:536 (spiffs: SPIFFS_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-536) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)


<a id="method-capi_d1d0605692f34462"></a>
## `SPIFFS_closedir`

Закрывает stream каталога

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@spiffs_DIR` | stream каталога, который нужно закрыть |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_closedir ( spiffs_DIR * d )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_closedir`](../fs.lm2#L4446):**

```lm2
fs\spiffs\SPIFFS_closedir(input_d)
```

**Реализация C:** [spiffs_hydrogen.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1140)

Источник: [spiffs.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-587) · [Адаптер LMX: fs.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4440) · [spiffs.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-591) · [Адаптер LMX: fs.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4440)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:591 (spiffs: SPIFFS_closedir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-591) · [Адаптер LMX: fs.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4440)


<a id="method-capi_3b805087fd28709b"></a>
## `SPIFFS_creat`

Создает новый файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const: @char` | путь нового файла |
| `mode` | `spiffs_mode` | игнорируется, для соответствия posix |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_creat ( spiffs * fs , const char * path , spiffs_mode mode )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_creat`](../fs.lm2#L4012):**

```lm2
fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
```

**Реализация C:** [spiffs_hydrogen.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-184)

Источник: [spiffs.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-403) · [Адаптер LMX: fs.lm2:4002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4002) · [spiffs.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-409) · [Адаптер LMX: fs.lm2:4002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4002)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:409 (spiffs: SPIFFS_creat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-409) · [Адаптер LMX: fs.lm2:4002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4002)


<a id="method-capi_cb9acf17835425ae"></a>
## `SPIFFS_eof`

Проверьте, достиг ли EOF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла для проверки |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_eof ( spiffs * fs , spiffs_file fh )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_eof`](../fs.lm2#L4097):**

```lm2
fs\spiffs\SPIFFS_eof(input_fs input_fh)
```

**Реализация C:** [spiffs_hydrogen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1238)

Источник: [spiffs.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-686) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-691) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:691 (spiffs: SPIFFS_eof)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-691) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)


<a id="method-capi_064dc8b54420982e"></a>
## `SPIFFS_errno`

Возвращает последнюю ошибку последней операции с файлом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_errno ( spiffs * fs )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_errno`](../fs.lm2#L4398):**

```lm2
fs\spiffs\SPIFFS_errno(input_fs)
```

**Реализация C:** [spiffs_hydrogen.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-175)

Источник: [spiffs.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-564) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-568) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:568 (spiffs: SPIFFS_errno)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-568) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)


<a id="method-capi_cbcbaa717885764c"></a>
## `SPIFFS_fflush`

Сбрасывает все ожидающие операции записи из cache для данного файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла для очистки |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_fflush ( spiffs * fs , spiffs_file fh )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fflush`](../fs.lm2#L4104):**

```lm2
fs\spiffs\SPIFFS_fflush(input_fs input_fh)
```

**Реализация C:** [spiffs_hydrogen.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-877)

Источник: [spiffs.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-524) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:529 (spiffs: SPIFFS_fflush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)


<a id="method-capi_dca7746b18558b3d"></a>
## `SPIFFS_format`

Форматирует всю файловую систему. Все данные будут потеряны. Файловая система не должна быть смонтирована при вызове этого метода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_format ( spiffs * fs )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_format`](../fs.lm2#L4404):**

```lm2
fs\spiffs\SPIFFS_format(input_fs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NB: форматирование неудобно. Из-за обратной совместимости перед форматированием необходимо вызвать SPIFFS_mount, чтобы настроить файловую систему.
Если SPIFFS_mount завершается успешно, перед вызовом SPIFFS_format необходимо вызвать SPIFFS_unmount.
В случае сбоя SPIFFS_mount можно вызвать SPIFFS_format напрямую, без предварительного вызова SPIFFS_unmount.

</details>

**Реализация C:** [spiffs_hydrogen.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-30)

Источник: [spiffs.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-621) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-634) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:634 (spiffs: SPIFFS_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-634) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)


<a id="method-capi_b0f084af325fcfbc"></a>
## `SPIFFS_fremove`

Удаляет файл по дескриптору файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла, который нужно удалить |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_fremove ( spiffs * fs , spiffs_file fh )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fremove`](../fs.lm2#L4111):**

```lm2
fs\spiffs\SPIFFS_fremove(input_fs input_fh)
```

**Реализация C:** [spiffs_hydrogen.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-694)

Источник: [spiffs.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-492) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-497) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:497 (spiffs: SPIFFS_fremove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-497) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)


<a id="method-capi_5234e69ce0b9efd2"></a>
## `SPIFFS_fstat`

Получает статус файла по дескриптору файла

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

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fstat`](../fs.lm2#L4226):**

```lm2
fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
```

**Реализация C:** [spiffs_hydrogen.c:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-817)

Источник: [spiffs.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-516) · [Адаптер LMX: fs.lm2:4216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4216) · [spiffs.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-522) · [Адаптер LMX: fs.lm2:4216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4216)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:522 (spiffs: SPIFFS_fstat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-522) · [Адаптер LMX: fs.lm2:4216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4216)


<a id="method-capi_00062190d14f2844"></a>
## `SPIFFS_ftruncate`

Усекает файл до заданного размера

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

**Результат:** 0 в случае успеха, в противном случае — error code.

**Форма вызова [`SPIFFS_ftruncate`](../fs.lm2#L4262):**

```lm2
fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
```

**Реализация C:** [spiffs_hydrogen.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-729)

Источник: [spiffs.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-499) · [Адаптер LMX: fs.lm2:4251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4251) · [spiffs.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:4251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4251)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:506 (spiffs: SPIFFS_ftruncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:4251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4251)


<a id="method-capi_460b0907e5239997"></a>
## `SPIFFS_fupdate_meta`

Обновляет метаданные файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | file handle |
| `meta` | `const: @` | новые метаданные. должна иметь длину SPIFFS_OBJ_META_LEN byte. |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_fupdate_meta ( spiffs * fs , spiffs_file fh , const void * meta )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_fupdate_meta`](../fs.lm2#L4159):**

```lm2
fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
```

**Реализация C:** [spiffs_hydrogen.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1011)

Источник: [spiffs.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-555) · [Адаптер LMX: fs.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4149) · [spiffs.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-561) · [Адаптер LMX: fs.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4149)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:561 (spiffs: SPIFFS_fupdate_meta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-561) · [Адаптер LMX: fs.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4149)


<a id="method-capi_0174057ca7a93fa8"></a>
## `SPIFFS_gc`

Попытается освободить место для заданного количества byte в файловой системе путем перемещения страниц и стирания блоков. Если это физически невозможно, err_no будет установлен на SPIFFS_ERR_FULL. Если такое количество (или больше) свободного места уже есть, SPIFFS_gc автоматически вернется. Рекомендуется вызвать SPIFFS_info перед вызовом этого method, чтобы определить, какое количество byte нужно передать.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `size` | `u32_t` | количество byte, которое должно быть освобождено |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_gc ( spiffs * fs , u32_t size )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_gc`](../fs.lm2#L4381):**

```lm2
fs\spiffs\SPIFFS_gc(input_fs input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NB: garbage collector вызывается автоматически, когда spiffs требуются свободные страницы. Целью этой function является предоставление возможности выполнять фоновую уборку, когда пользователь знает, что система простаивает.

Используйте с осторожностью.

</details>

**Реализация C:** [spiffs_hydrogen.c:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1219)

Источник: [spiffs.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-667) · [Адаптер LMX: fs.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4370) · [spiffs.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-684) · [Адаптер LMX: fs.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4370)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:684 (spiffs: SPIFFS_gc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-684) · [Адаптер LMX: fs.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4370)


<a id="method-capi_5c1f460d045df2e3"></a>
## `SPIFFS_gc_quick`

Пытается найти блок, в котором удалено большинство или все страницы, и стереть этот блок, если он найден. Не заботится о выравнивании износа. Не перемещает страницы. Если parameter max_free_pages установлен на 0, будут выбраны только блоки только с удаленными страницами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `max_free_pages` | `u16_t` | максимальное разрешенное количество свободных страниц в блоке |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_gc_quick ( spiffs * fs , u16_t max_free_pages )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_gc_quick`](../fs.lm2#L4312):**

```lm2
fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NB: garbage collector вызывается автоматически, когда spiffs требуются свободные страницы. Целью этой function является предоставление возможности выполнять фоновую уборку, когда пользователь знает, что система простаивает.

Используйте с осторожностью.

Установка max_free_pages значения больше нуля в конечном итоге приведет к большему износу флэш-памяти, поскольку блок, содержащий свободные страницы, может быть удален.

Для err_no будет установлено значение SPIFFS_OK, если блок был найден и удален, SPIFFS_ERR_NO_DELETED_BLOCK, если соответствующий блок не найден или другая ошибка.

</details>

**Реализация C:** [spiffs_hydrogen.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1199)

Источник: [spiffs.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-642) · [Адаптер LMX: fs.lm2:4302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4302) · [spiffs.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-665) · [Адаптер LMX: fs.lm2:4302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4302)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:665 (spiffs: SPIFFS_gc_quick)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-665) · [Адаптер LMX: fs.lm2:4302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4302)


<a id="method-capi_2736da3112d6b159"></a>
## `SPIFFS_info`

Возвращает общее количество доступных byte и количество использованных byte. Это приблизительная оценка, которая зависит от того, много ли файлов с небольшим количеством данных или мало файлов с большим количеством данных. NB: Если использованное количество byte превышает общее количество byte, должен запуститься SPIFFS_check. Это указывает на потерю мощности в разгар событий. В худшем случае (повторяющиеся сбои питания при исправлении или сборке мусора) вам, возможно, придется удалить некоторые файлы.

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

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_info`](../fs.lm2#L4077):**

```lm2
fs\spiffs\SPIFFS_info(input_fs input_total input_used)
```

**Реализация C:** [spiffs_hydrogen.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1174)

Источник: [spiffs.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-607) · [Адаптер LMX: fs.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4065) · [spiffs.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-619) · [Адаптер LMX: fs.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4065)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:619 (spiffs: SPIFFS_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-619) · [Адаптер LMX: fs.lm2:4065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4065)


<a id="method-capi_e299f66c1cbf6e30"></a>
## `SPIFFS_ix_map`

Сопоставляет поиск index первого уровня с заданной картой memory. Это ускорит чтение больших файлов, поскольку карта memory будет использоваться для поиска страниц данных, а не для поиска index на физическом носителе. При сопоставлении обнаруживаются все затронутые index и информация копируется в array.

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

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_ix_map`](../fs.lm2#L4211):**

```lm2
fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сопоставляет поиск index первого уровня с заданной картой memory. Это ускорит чтение больших файлов, поскольку карта memory будет использоваться для поиска страниц данных, а не для поиска index на физическом носителе. При сопоставлении обнаруживаются все затронутые index и информация копируется в array.

Можно сопоставить весь файл или только его части. Карта index будет охватывать содержимое файла от offset argument до argument (offset+длина) включительно. Допустимо отображать более длинный диапазон, чем текущий размер файла.

Карта будет заполняться по мере роста файла. При сборке мусора и перемещении страниц данных файла array карт будет автоматически обновляться. Не изменяйте array карты, поскольку он содержит ссылки на страницы данных.

Изменение его извне приведет к повреждению любых будущих показаний с использованием этого file descriptor. Карта больше не будет использоваться, когда file descriptor закрыт или файл не сопоставлен. Это может быть полезно для получения более быстрого и более детерминированного времени при чтении больших файлов или при поиске и чтении большого количества файлов в файле.

</details>

**Реализация C:** [spiffs_hydrogen.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1296)

Источник: [spiffs.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-718) · [Адаптер LMX: fs.lm2:4192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4192) · [spiffs.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:4192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4192)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:745 (spiffs: SPIFFS_ix_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:4192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4192)


<a id="method-capi_fd36db41e0b707f7"></a>
## `SPIFFS_ix_map_entries_to_bytes`

Служебная function для количества byte данных файла, которые могут быть сопоставлены при сопоставлении файла с buffer, имеющим заданное количество записей spiffs_page_ix. См. function SPIFFS_ix_map и SPIFFS_bytes_to_ix_map_entries.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `map_page_ix_entries` | `u32_t` | количество записей в array spiffs_page_ix |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_ix_map_entries_to_bytes ( spiffs * fs , u32_t map_page_ix_entries )
```

**Результат:** количество данных файла в byte, которые могут быть сопоставлены с учетом buffer карты, имеющего заданное количество записей spiffs_page_ix

**Форма вызова [`SPIFFS_ix_map_entries_to_bytes`](../fs.lm2#L4342):**

```lm2
fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
```

**Реализация C:** [spiffs_hydrogen.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1422)

Источник: [spiffs.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-781) · [Адаптер LMX: fs.lm2:4331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4331) · [spiffs.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-790) · [Адаптер LMX: fs.lm2:4331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4331)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:790 (spiffs: SPIFFS_ix_map_entries_to_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-790) · [Адаптер LMX: fs.lm2:4331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4331)


<a id="method-capi_9164d3b0c2a61b3a"></a>
## `SPIFFS_ix_remap`

Перемещает offset для карты index, заданной в function SPIFFS_ix_map. Части или весь buffer карты будут перезаселены.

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

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_ix_remap`](../fs.lm2#L4277):**

```lm2
fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
```

**Реализация C:** [spiffs_hydrogen.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1353)

Источник: [spiffs.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-761) · [Адаптер LMX: fs.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4266) · [spiffs.h:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-768) · [Адаптер LMX: fs.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4266) · [spiffs.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-761) · [Адаптер LMX: fs.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4266)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:768 (spiffs: SPIFFS_ix_remap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-768) · [Адаптер LMX: fs.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4266)


<a id="method-capi_0a84ba82c555a96d"></a>
## `SPIFFS_ix_unmap`

Отменяет поиск по index из этого дескриптора файла. Все последующие чтения будут проходить как обычно, требуя чтения index первого уровня с физического носителя. Карта и buffer карты, заданные в function SPIFFS_ix_map, больше не будут ссылаться на spiffs. Нет строгой необходимости отменять сопоставление файла перед его закрытием, поскольку закрытие файла автоматически отменяет сопоставление.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | file handle для отмены сопоставления |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_ix_unmap ( spiffs * fs , spiffs_file fh )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_ix_unmap`](../fs.lm2#L4121):**

```lm2
fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
```

**Реализация C:** [spiffs_hydrogen.c:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1330)

Источник: [spiffs.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-748) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-759) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:759 (spiffs: SPIFFS_ix_unmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-759) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)


<a id="method-capi_5cc8653fdc3557d3"></a>
## `SPIFFS_lseek`

Перемещает offset файла чтения/записи. Результирующее offset возвращается или отрицательное в случае ошибки. Таким образом, lseek(fs, fd, 0, SPIFFS_SEEK_CUR)  вернет текущее offset.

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

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_lseek`](../fs.lm2#L4246):**

```lm2
fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
```

**Реализация C:** [spiffs_hydrogen.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-599)

Источник: [spiffs.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-473) · [Адаптер LMX: fs.lm2:4231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4231) · [spiffs.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-483) · [Адаптер LMX: fs.lm2:4231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4231)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:483 (spiffs: SPIFFS_lseek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-483) · [Адаптер LMX: fs.lm2:4231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4231)


<a id="method-capi_ba9e4ef8efb9bb83"></a>
## `SPIFFS_mount`

Инициализирует динамические parameter файловой системы и монтирует файловую систему. Если SPIFFS_USE_MAGIC включен, монтирование может завершиться неудачно с SPIFFS_ERR_NOT_A_FS, если флэш-память не содержит распознаваемой файловой системы. В этом случае перед перемонтированием необходимо вызвать SPIFFS_format.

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

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_mount`](../fs.lm2#L4039):**

```lm2
fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
```

**Реализация C:** [spiffs_hydrogen.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-71)

Источник: [spiffs.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-376) · [Адаптер LMX: fs.lm2:4017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4017) · [spiffs.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-391) · [Адаптер LMX: fs.lm2:4017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4017)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:391 (spiffs: SPIFFS_mount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-391) · [Адаптер LMX: fs.lm2:4017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4017)


<a id="method-capi_9f858b4a3277e95d"></a>
## `SPIFFS_mounted`

Возвращает ненулевое значение, если spiffs смонтирован, или ноль, если он не смонтирован.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `u8_t`.

```c
u8_t SPIFFS_mounted ( spiffs * fs )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`SPIFFS_mounted`](../fs.lm2#L4420):**

```lm2
fs\spiffs\SPIFFS_mounted(input_fs)
```

**Реализация C:** [spiffs_hydrogen.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-26)

Источник: [spiffs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-636) · [Адаптер LMX: fs.lm2:4414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4414) · [spiffs.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-640) · [Адаптер LMX: fs.lm2:4414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4414)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:640 (spiffs: SPIFFS_mounted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-640) · [Адаптер LMX: fs.lm2:4414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4414)


<a id="method-capi_7828c9983e54fee1"></a>
## `SPIFFS_open`

Открывает/создает файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const: @char` | путь нового файла |
| `flags` | `spiffs_flags` | flag для команды открытия могут быть комбинацией SPIFFS_O_APPEND, SPIFFS_O_TRUNC, SPIFFS_O_CREAT, SPIFFS_O_RDONLY, SPIFFS_O_WRONLY, SPIFFS_O_RDWR, SPIFFS_O_DIRECT, SPIFFS_O_EXCL |
| `mode` | `spiffs_mode` | игнорируется, для соответствия posix |

**Тип результата LMX:** `spiffs_file`.

```c
spiffs_file SPIFFS_open ( spiffs * fs , const char * path , spiffs_flags flags , spiffs_mode mode )
```

**Нативный результат:** `spiffs_file`.

**Форма вызова [`SPIFFS_open`](../fs.lm2#L3997):**

```lm2
fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
```

**Реализация C:** [spiffs_hydrogen.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-209)

Источник: [spiffs.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-411) · [Адаптер LMX: fs.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3984) · [spiffs.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-420) · [Адаптер LMX: fs.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3984)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:420 (spiffs: SPIFFS_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-420) · [Адаптер LMX: fs.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3984)


<a id="method-capi_e73c615f884b2035"></a>
## `SPIFFS_open_by_dirent`

Открывает файл по указанной записи каталога. В целях оптимизации при обходе файловой системы с помощью SPIFFS_readdir обычному SPIFFS_open потребуется снова пройти через файловую систему, чтобы найти файл, в то время как SPIFFS_open_by_dirent уже знает, где находится файл.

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

**Нативный результат:** `spiffs_file`.

**Форма вызова [`SPIFFS_open_by_dirent`](../fs.lm2#L4060):**

```lm2
fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
```

**Реализация C:** [spiffs_hydrogen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-290)

Источник: [spiffs.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-422) · [Адаптер LMX: fs.lm2:4044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4044) · [spiffs.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-435) · [Адаптер LMX: fs.lm2:4044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4044)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:435 (spiffs: SPIFFS_open_by_dirent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-435) · [Адаптер LMX: fs.lm2:4044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4044)


<a id="method-capi_6b5a3d4c7e487728"></a>
## `SPIFFS_open_by_page`

Открывает файл по заданному index страницы. В целях оптимизации файл открывается путем прямого указания index страницы во флэш-памяти spi. Если index страницы не указывает на заголовок файла, возвращается SPIFFS_ERR_NOT_A_FILE.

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

**Нативный результат:** `spiffs_file`.

**Форма вызова [`SPIFFS_open_by_page`](../fs.lm2#L4297):**

```lm2
fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
```

**Реализация C:** [spiffs_hydrogen.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-323)

Источник: [spiffs.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-437) · [Адаптер LMX: fs.lm2:4282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4282) · [spiffs.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-451) · [Адаптер LMX: fs.lm2:4282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4282)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:451 (spiffs: SPIFFS_open_by_page)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-451) · [Адаптер LMX: fs.lm2:4282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4282)


<a id="method-capi_9455808d5c3552c4"></a>
## `SPIFFS_opendir`

Открывает stream каталога, соответствующий данному имени. stream располагается в первой записи каталога. В водородных сборках argument имени игнорируется, поскольку водородные сборки всегда соответствуют плоской файловой structure — без каталогов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `name` | `const: @char` | название каталога |
| `d` | `@spiffs_DIR` | pointer stream каталога, который необходимо заполнить |

**Тип результата LMX:** `@spiffs_DIR`.

```c
spiffs_DIR * SPIFFS_opendir ( spiffs * fs , const char * name , spiffs_DIR * d )
```

**Нативный результат:** `spiffs_DIR *`.

**Форма вызова [`SPIFFS_opendir`](../fs.lm2#L3964):**

```lm2
fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
```

**Реализация C:** [spiffs_hydrogen.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1045)

Источник: [spiffs.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-576) · [Адаптер LMX: fs.lm2:3952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3952) · [spiffs.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-585) · [Адаптер LMX: fs.lm2:3952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3952)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:585 (spiffs: SPIFFS_opendir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-585) · [Адаптер LMX: fs.lm2:3952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3952)


<a id="method-capi_d2d4d784d9a22385"></a>
## `SPIFFS_probe_fs`

Специальная function. Это принимает структуру конфигурации spiffs и возвращает количество блоков, в которых была отформатирована эта файловая система. Эта function полагается на то, что в данной структуре конфигурации правильно установлена следующая информация:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@spiffs_config` | основные части физической и логической конфигурации файловой системы. |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_probe_fs ( spiffs_config * config )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_probe_fs`](../fs.lm2#L4458):**

```lm2
fs\spiffs\SPIFFS_probe_fs(input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

phys_addr, log_page_size,  и log_block_size.

Кроме того, в структуре конфигурации должен быть установлен hal_read_f.

При вызове этой function необходимо быть уверенным в правильном размере страницы и правильности физического адреса в исследуемой файловой системе. Не проверяется, действительно ли phys_addr указывает на начало файловой системы, поэтому можно получить ложное срабатывание, если ввести phys_addr где-то в середине файловой системы на границе блока. Кроме того, не проверяется, правильный ли размер страницы. Если это не так, будут возвращены странные размеры файловой системы.

Если эта function обнаруживает файловую систему, она возвращает предполагаемый размер файловой системы, который можно использовать для установки phys_size.

В противном случае возвращается ошибка, указывающая, почему она не рассматривается как файловая система.

Примечание: эта function не защищена макросами SPIFFS_LOCK и SPIFFS_UNLOCK. Он возвращает error code напрямую, а не так, как читает SPIFFS_errno.

</details>

**Реализация C:** [spiffs_hydrogen.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-63)

Источник: [spiffs.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-343) · [Адаптер LMX: fs.lm2:4451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4451) · [spiffs.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-373) · [Адаптер LMX: fs.lm2:4451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4451)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:373 (spiffs: SPIFFS_probe_fs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-373) · [Адаптер LMX: fs.lm2:4451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4451)


<a id="method-capi_5066c634cb8c45e1"></a>
## `SPIFFS_read`

Читает из заданного дескриптора файла.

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

**Результат:** количество прочитанных byte или -1 в случае ошибки

**Форма вызова [`SPIFFS_read`](../fs.lm2#L4177):**

```lm2
fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
```

**Реализация C:** [spiffs_hydrogen.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-424)

Источник: [spiffs.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-453) · [Адаптер LMX: fs.lm2:4164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164) · [spiffs.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-461) · [Адаптер LMX: fs.lm2:4164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:461 (spiffs: SPIFFS_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-461) · [Адаптер LMX: fs.lm2:4164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)


<a id="method-capi_b4ad350957b1335f"></a>
## `SPIFFS_readdir`

Считывает каталог в заданную структуру spifs_dirent.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@spiffs_DIR` | pointer на stream каталога |
| `e` | `@struct_spiffs_dirent` | прямая структура, которая будет заполнена |

**Тип результата LMX:** `@struct_spiffs_dirent`.

```c
struct spiffs_dirent * SPIFFS_readdir ( spiffs_DIR * d , struct spiffs_dirent * e )
```

**Результат:** null, если ошибка или конец stream, иначе возвращается указанный адрес

**Форма вызова [`SPIFFS_readdir`](../fs.lm2#L3905):**

```lm2
fs\spiffs\SPIFFS_readdir(input_d input_e)
```

**Реализация C:** [spiffs_hydrogen.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1103)

Источник: [spiffs.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-593) · [Адаптер LMX: fs.lm2:3896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3896) · [spiffs.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-599) · [Адаптер LMX: fs.lm2:3896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3896)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:599 (spiffs: SPIFFS_readdir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-599) · [Адаптер LMX: fs.lm2:3896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3896)


<a id="method-capi_d73c4f68368b6d7d"></a>
## `SPIFFS_remove`

Удаляет файл по пути

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const: @char` | путь к файлу, который нужно удалить |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_remove ( spiffs * fs , const char * path )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_remove`](../fs.lm2#L3918):**

```lm2
fs\spiffs\SPIFFS_remove(input_fs input_path)
```

**Реализация C:** [spiffs_hydrogen.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-651)

Источник: [spiffs.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-485) · [Адаптер LMX: fs.lm2:3910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3910) · [spiffs.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-490) · [Адаптер LMX: fs.lm2:3910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3910)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:490 (spiffs: SPIFFS_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-490) · [Адаптер LMX: fs.lm2:3910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3910)


<a id="method-capi_4fdf5f03beb3949b"></a>
## `SPIFFS_rename`

Переименовывает файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `old` | `const: @char` | путь к файлу для переименования |
| `newPath` | `const: @char` | новый путь к файлу |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_rename ( spiffs * fs , const char * old , const char * newPath )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_rename`](../fs.lm2#L3932):**

```lm2
fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
```

**Реализация C:** [spiffs_hydrogen.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-915)

Источник: [spiffs.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-538) · [Адаптер LMX: fs.lm2:3923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3923) · [spiffs.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-544) · [Адаптер LMX: fs.lm2:3923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3923)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:544 (spiffs: SPIFFS_rename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-544) · [Адаптер LMX: fs.lm2:3923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3923)


<a id="method-capi_f1174040a3d05cbb"></a>
## `SPIFFS_set_file_callback_func`

Регистрирует callback, которая отслеживает операции с заголовками файлов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `cb_func` | `spiffs_file_callback` | callback при файловых операциях |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_set_file_callback_func ( spiffs * fs , spiffs_file_callback cb_func )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_set_file_callback_func`](../fs.lm2#L4144):**

```lm2
fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Регистрирует callback, которая отслеживает операции с заголовками файлов. Обратите внимание, что этот callback вызывается из внутренних механизмов spiffs. Любые операции с фактической файловой системой, из которой выполняется callback в этом callback, наверняка все испортят - не делайте этого. Это можно использовать для отслеживания местонахождения файлов и их перемещения во время garbage collection, что, в свою очередь, можно использовать для построения таблиц местоположений в оперативной памяти. При использовании совместно с SPIFFS_open_by_page это может повысить производительность при открытии большого количества файлов. Должен быть вызван после монтирования.

</details>

**Реализация C:** [spiffs_hydrogen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1286)

Источник: [spiffs.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-700) · [Адаптер LMX: fs.lm2:4133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4133) · [spiffs.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-714) · [Адаптер LMX: fs.lm2:4133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4133)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:714 (spiffs: SPIFFS_set_file_callback_func)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-714) · [Адаптер LMX: fs.lm2:4133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4133)


<a id="method-capi_3e398e7ee15d5ca2"></a>
## `SPIFFS_stat`

Получает статус файла по пути

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `path` | `const: @char` | путь к файлу stat |
| `s` | `@spiffs_stat` | структура статистики для заполнения |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_stat ( spiffs * fs , const char * path , spiffs_stat * s )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_stat`](../fs.lm2#L3979):**

```lm2
fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
```

**Реализация C:** [spiffs_hydrogen.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-795)

Источник: [spiffs.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-508) · [Адаптер LMX: fs.lm2:3969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3969) · [spiffs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-514) · [Адаптер LMX: fs.lm2:3969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3969)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:514 (spiffs: SPIFFS_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-514) · [Адаптер LMX: fs.lm2:3969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3969)


<a id="method-capi_fd1061728c57b3a0"></a>
## `SPIFFS_tell`

Получить позицию в файле.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `fh` | `spiffs_file` | дескриптор файла для проверки |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_tell ( spiffs * fs , spiffs_file fh )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_tell`](../fs.lm2#L4128):**

```lm2
fs\spiffs\SPIFFS_tell(input_fs input_fh)
```

**Реализация C:** [spiffs_hydrogen.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1262)

Источник: [spiffs.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-693) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082) · [spiffs.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-698) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:698 (spiffs: SPIFFS_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-698) · [Адаптер LMX: fs.lm2:4082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4082)


<a id="method-capi_bc3e2686f725ce0d"></a>
## `SPIFFS_unmount`

Размонтирует файловую систему. Все file handle будут очищены от всех кэшированных записей и закрыты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

```c
void SPIFFS_unmount ( spiffs * fs )
```

**Нативный результат:** `void`.

**Форма вызова [`SPIFFS_unmount`](../fs.lm2#L4435):**

```lm2
fs\spiffs\SPIFFS_unmount(input_fs)
```

**Реализация C:** [spiffs_hydrogen.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-155)

Источник: [spiffs.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-396) · [Адаптер LMX: fs.lm2:4424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424) · [spiffs.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-401) · [Адаптер LMX: fs.lm2:4424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:401 (spiffs: SPIFFS_unmount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-401) · [Адаптер LMX: fs.lm2:4424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4424)


<a id="method-capi_ecabda1cb65f9601"></a>
## `SPIFFS_update_meta`

Обновляет метаданные файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |
| `name` | `const: @char` | Имя файла SPIFFS, определяющее объект изменения пользовательских метаданных. † |
| `meta` | `const: @` | новые метаданные. должна иметь длину SPIFFS_OBJ_META_LEN byte. |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_update_meta ( spiffs * fs , const char * name , const void * meta )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_update_meta`](../fs.lm2#L3947):**

```lm2
fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
```

**Реализация C:** [spiffs_hydrogen.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-971)

Источник: [spiffs.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-547) · [Адаптер LMX: fs.lm2:3937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3937) · [spiffs.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-553) · [Адаптер LMX: fs.lm2:3937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3937) · [spiffs.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-547) · [Адаптер LMX: fs.lm2:3937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3937)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:553 (spiffs: SPIFFS_update_meta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-553) · [Адаптер LMX: fs.lm2:3937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3937)


<a id="method-capi_9c3719bb0e0fe071"></a>
## `SPIFFS_vis`

Распечатывает визуализацию файловой системы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fs` | `@spiffs` | структура файловой системы |

**Тип результата LMX:** `s32_t`.

```c
s32_t SPIFFS_vis ( spiffs * fs )
```

**Нативный результат:** `s32_t`.

**Форма вызова [`SPIFFS_vis`](../fs.lm2#L4410):**

```lm2
fs\spiffs\SPIFFS_vis(input_fs)
```

**Реализация C:** [spiffs_hydrogen.c:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-1430)

Источник: [spiffs.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-796) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386) · [spiffs.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-800) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:800 (spiffs: SPIFFS_vis)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-800) · [Адаптер LMX: fs.lm2:4386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4386)


<a id="method-capi_9d3ee9e9dc17d877"></a>
## `SPIFFS_write`

Записывает в заданный дескриптор файла.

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

**Результат:** количество записанных byte или -1 в случае ошибки

**Форма вызова [`SPIFFS_write`](../fs.lm2#L4187):**

```lm2
fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
```

**Реализация C:** [spiffs_hydrogen.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=ru#line-458)

Источник: [spiffs.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-463) · [Адаптер LMX: fs.lm2:4164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164) · [spiffs.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-471) · [Адаптер LMX: fs.lm2:4164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: spiffs.h:471 (spiffs: SPIFFS_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=ru#line-471) · [Адаптер LMX: fs.lm2:4164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-4164)

<a id="scenario-more_data_spiffs_remount"></a>
**Сохранить файл SPIFFS в модели флеш-памяти**

Подключим SPIFFS к массиву памяти через обработчики чтения, программирования и стирания. Первое монтирование сообщает, что пустое устройство ещё не содержит файловой системы; после этого его можно форматировать.

```lm3
include: "../bindings/fs.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_spiffs.lm2"

SpiffsRemount:
    return: int
    run:
        fs\spiffs\spiffs: filesystem
        fs\spiffs\spiffs_config: options
        fs\spiffs\spiffs_file: file
        [512]uint8_t: work
        [6]char: output
        Standard\memset(@output[0], 0, 6)
        @:
            descriptors := Standard\malloc(4096)
            cache := Standard\malloc(4096)
        Standard\assert(descriptors != 0 && cache != 0)
        Standard\memset(@filesystem, 0, sizeof(filesystem))
        Standard\memset(@options, 0, sizeof(options))
        SpiffsNative\resetMemoryDevice()
        options\phys_size := SpiffsNative\memoryDeviceSize()
        options\phys_erase_block := 4096
        options\log_block_size := 4096
        options\log_page_size := 256
        options\hal_read_f := SpiffsNative\readCallback()
        options\hal_write_f := SpiffsNative\writeCallback()
        options\hal_erase_f := SpiffsNative\eraseCallback()
        Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_ERR_NOT_A_FS())
        Standard\assert(fs\SPIFFS_format(@filesystem) = SpiffsNative\SPIFFS_OK())
        Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
        file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_CREAT() | SpiffsNative\SPIFFS_RDWR(), 0)
        Standard\assert(file >= 0)
        Standard\assert(fs\SPIFFS_write(@filesystem, file, "flash", 5) = 5)
        Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
        fs\SPIFFS_unmount(@filesystem)
        Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
        file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_RDONLY(), 0)
        Standard\assert(file >= 0)
        Standard\assert(fs\SPIFFS_read(@filesystem, file, @output[0], 5) = 5 && Standard\strcmp(@output[0], "flash") = 0)
        Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
        fs\SPIFFS_unmount(@filesystem)
        Standard\free(cache)
        Standard\free(descriptors)
        Standard\puts("SPIFFS after remount: flash")
        return: 0
```

Запишем flash, размонтируем устройство и прочитаем то же значение после нового монтирования. Буферы дескрипторов и кэша выделяются с подходящим выравниванием через malloc и освобождаются после размонтирования.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.lm3&lang=ru&ref=main#line-1)
