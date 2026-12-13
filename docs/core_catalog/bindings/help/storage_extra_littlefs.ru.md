# storage_extra:littlefs — справка по методам

Закреплённая версия исходников: `2.11 (LFS_VERSION 0x0002000b; disk 2.1)`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `lfs_crc`

Для littlefs начнём CRC с 32 единиц в двоичной записи. Обработаем девять байтов ASCII `123456789`.

```lm2
CrcState:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0xFFFFFFFF
        size_t: count := 9
        return: fs\littlefs\lfs_crc(initial bytes count)
```

Состояние расчёта равно 873187033. Функция оставляет его без завершающей инверсии, поэтому можно продолжить вычисление на следующей порции.

[`lfs_crc`](#method-capi_f288d7d026fe4d39)

## Практические примеры

- [Сохранить файл littlefs после повторного монтирования](#scenario-more_data_littlefs_remount)

## Примеры вызовов

[`lfs_fs_size`](#worked-capi_2b2c64b0a60be730)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_c67498f5d593b974"></a>
## `lfs_aligndown`

Выровнять по ближайшему размеру, кратному размеру

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |
| `alignment` | `uint32_t` | Граница выравнивания для округления целого вверх или вниз. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_aligndown ( uint32_t a , uint32_t alignment )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_aligndown`](../fs.lm2#L3138):**

```lm2
fs\littlefs\lfs_aligndown(input_a input_alignment)
```

**Реализация в заголовке:** [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130)

Источник: [lfs_util.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-134) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130) · [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130) · [lfs_util.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-134) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:135 (littlefs: lfs_aligndown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130)


<a id="method-capi_736ce293ff8efd3e"></a>
## `lfs_alignup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |
| `alignment` | `uint32_t` | Граница выравнивания для округления целого вверх или вниз. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_alignup ( uint32_t a , uint32_t alignment )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_alignup`](../fs.lm2#L3144):**

```lm2
fs\littlefs\lfs_alignup(input_a input_alignment)
```

**Реализация в заголовке:** [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130)

Источник: [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:139 (littlefs: lfs_alignup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [Адаптер LMX: fs.lm2:3130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3130)


<a id="method-capi_f288d7d026fe4d39"></a>
## `lfs_crc`

Программная реализация CRC с небольшой справочной таблицей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `uint32_t` | Текущий накопитель CRC для обновления переданными байтами. † |
| `buffer` | `const: @` | Исходные байты для записи либо включения в контрольную сумму. † |
| `size` | `size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t lfs_crc ( uint32_t crc , const void * buffer , size_t size )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_crc`](../fs.lm2#L2987):**

```lm2
fs\littlefs\lfs_crc(input_crc input_buffer input_size)
```

**Реализация C:** [lfs_util.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-17)

**Реализация в заголовке:** [lfs_util.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-234) · [Адаптер LMX: fs.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2977)

Источник: [lfs_util.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-16) · [lfs_util.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-238) · [Адаптер LMX: fs.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2977) · [lfs_util.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-16)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:238 (littlefs: lfs_crc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-238) · [Адаптер LMX: fs.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2977)


<a id="method-capi_2d0092af553b87ec"></a>
## `lfs_ctz`

Подсчитайте количество конечных двоичных нулей в lfs_ctz(0) , может быть неопределенным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_ctz ( uint32_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_ctz`](../fs.lm2#L3092):**

```lm2
fs\littlefs\lfs_ctz(input_a)
```

**Реализация в заголовке:** [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

Источник: [lfs_util.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-159) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-159) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:161 (littlefs: lfs_ctz)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)


<a id="method-capi_888448bad9b79919"></a>
## `lfs_dir_close`

Закрыть каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_close ( lfs_t * lfs , lfs_dir_t * dir )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_close`](../fs.lm2#L2746):**

```lm2
fs\littlefs\lfs_dir_close(input_lfs input_dir)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Освобождает все выделенные ресурсы.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6365)

Источник: [lfs.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-676) · [Адаптер LMX: fs.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2738) · [lfs.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-680) · [Адаптер LMX: fs.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2738)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:680 (littlefs: lfs_dir_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-680) · [Адаптер LMX: fs.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2738)


<a id="method-capi_d228af52ecc9100b"></a>
## `lfs_dir_open`

Открыть каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_open ( lfs_t * lfs , lfs_dir_t * dir , const char * path )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_open`](../fs.lm2#L2780):**

```lm2
fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После открытия каталога его можно использовать с чтением для перебора файлов.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6350)

Источник: [lfs.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-670) · [Адаптер LMX: fs.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2770) · [lfs.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-674) · [Адаптер LMX: fs.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2770)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:674 (littlefs: lfs_dir_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-674) · [Адаптер LMX: fs.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2770)


<a id="method-capi_45e9f601871c8e69"></a>
## `lfs_dir_read`

Прочитать запись в каталоге

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |
| `info` | `@struct_lfs_info` | Принимает метаданные файла или элемента каталога: имя, вид и размер файла. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_read ( lfs_t * lfs , lfs_dir_t * dir , struct lfs_info * info )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_read`](../fs.lm2#L2810):**

```lm2
fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает положительное значение в случае успеха, 0 в конце каталога или отрицательный error code в случае неудачи.

</details>

**Реализация C:** [lfs.c:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6379)

Источник: [lfs.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-682) · [Адаптер LMX: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2800) · [lfs.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-687) · [Адаптер LMX: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2800) · [lfs.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-682) · [Адаптер LMX: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2800)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:687 (littlefs: lfs_dir_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-687) · [Адаптер LMX: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2800)


<a id="method-capi_6ee038a45fe40691"></a>
## `lfs_dir_rewind`

Измените положение каталога на начало каталога

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_rewind ( lfs_t * lfs , lfs_dir_t * dir )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_rewind`](../fs.lm2#L2753):**

```lm2
fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6423)

Источник: [lfs.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-705) · [Адаптер LMX: fs.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2738) · [lfs.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-708) · [Адаптер LMX: fs.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2738)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:708 (littlefs: lfs_dir_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-708) · [Адаптер LMX: fs.lm2:2738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2738)


<a id="method-capi_83d833cf91e17ead"></a>
## `lfs_dir_seek`

Изменить положение каталога

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |
| `off` | `lfs_off_t` | Позиция каталога, ранее полученная от курсора каталога. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_seek ( lfs_t * lfs , lfs_dir_t * dir , lfs_off_t off )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_seek`](../fs.lm2#L2795):**

```lm2
fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Новое значение off должно быть значением, полученным ранее из команды Tell, и задает абсолютное offset при поиске в каталоге.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6394)

Источник: [lfs.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-689) · [Адаптер LMX: fs.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2785) · [lfs.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-695) · [Адаптер LMX: fs.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2785) · [lfs.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-689) · [Адаптер LMX: fs.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2785)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:695 (littlefs: lfs_dir_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-695) · [Адаптер LMX: fs.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2785)


<a id="method-capi_da313469df66e007"></a>
## `lfs_dir_tell`

Вернуть позицию каталога

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |

**Тип результата LMX:** `lfs_soff_t`.

```c
lfs_soff_t lfs_dir_tell ( lfs_t * lfs , lfs_dir_t * dir )
```

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_dir_tell`](../fs.lm2#L2765):**

```lm2
fs\littlefs\lfs_dir_tell(input_lfs input_dir)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращенное offset предназначено только для использования поиском и может не иметь смысла, но указывает текущую позицию в итерации каталога.

Возвращает позицию каталога или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6409)

Источник: [lfs.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-697) · [Адаптер LMX: fs.lm2:2757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2757) · [lfs.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-703) · [Адаптер LMX: fs.lm2:2757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2757)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:703 (littlefs: lfs_dir_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-703) · [Адаптер LMX: fs.lm2:2757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2757)


<a id="method-capi_fac298f7bfa02e40"></a>
## `lfs_file_close`

Закрыть файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_close ( lfs_t * lfs , lfs_file_t * file )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_close`](../fs.lm2#L2823):**

```lm2
fs\littlefs\lfs_file_close(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Любые ожидающие записи записываются в storage, как если бы была вызвана синхронизация, и освобождают все выделенные ресурсы.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6187)

Источник: [lfs.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-596) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815) · [lfs.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-602) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:602 (littlefs: lfs_file_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-602) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815)


<a id="method-capi_690940a9fd865800"></a>
## `lfs_file_open`

Открыть файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `int` | Флаги открытия файла для доступа на чтение или запись, создания, усечения либо добавления. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_open ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_open`](../fs.lm2#L2873):**

```lm2
fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6150)

Источник: [lfs.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-569) · [Адаптер LMX: fs.lm2:2861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2861) · [lfs.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-575) · [Адаптер LMX: fs.lm2:2861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2861) · [lfs.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-569) · [Адаптер LMX: fs.lm2:2861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2861)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:575 (littlefs: lfs_file_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-575) · [Адаптер LMX: fs.lm2:2861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2861)


<a id="method-capi_6e8b268b535e49a0"></a>
## `lfs_file_opencfg`

Открыть файл с дополнительной конфигурацией

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `int` | Флаги открытия файла для доступа на чтение или запись, создания, усечения либо добавления. † |
| `config` | `const: @struct_lfs_file_config` | Индивидуальные настройки файла с буфером кэша и пользовательскими атрибутами. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_opencfg ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags , const struct lfs_file_config * config )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_opencfg`](../fs.lm2#L2893):**

```lm2
fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Структура конфигурации предоставляет дополнительные параметры конфигурации для каждого файла, как описано выше. Структура конфигурации должна оставаться выделенной, пока файл открыт, а структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6167)

Источник: [lfs.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-582) · [Адаптер LMX: fs.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2878) · [lfs.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-592) · [Адаптер LMX: fs.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2878) · [lfs.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-582) · [Адаптер LMX: fs.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2878)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:592 (littlefs: lfs_file_opencfg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-592) · [Адаптер LMX: fs.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2878)


<a id="method-capi_10fd33f8982a93bb"></a>
## `lfs_file_read`

Чтение данных из файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `buffer` | `@` | Место записи байтов, прочитанных из файла или его атрибута. † |
| `size` | `lfs_size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_file_read ( lfs_t * lfs , lfs_file_t * file , void * buffer , lfs_size_t size )
```

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_file_read`](../fs.lm2#L2959):**

```lm2
fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Принимает buffer и размер, указывающий, где хранить считанные данные.
Возвращает количество прочитанных byte или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6219)

Источник: [lfs.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-610) · [Адаптер LMX: fs.lm2:2947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2947) · [lfs.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-614) · [Адаптер LMX: fs.lm2:2947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2947) · [lfs.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-610) · [Адаптер LMX: fs.lm2:2947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2947)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:614 (littlefs: lfs_file_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-614) · [Адаптер LMX: fs.lm2:2947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2947)


<a id="method-capi_1ce652a11d5ec996"></a>
## `lfs_file_rewind`

Измените положение файла на начало файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_rewind ( lfs_t * lfs , lfs_file_t * file )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_rewind`](../fs.lm2#L2830):**

```lm2
fs\littlefs\lfs_file_rewind(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
. Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6305)

Источник: [lfs.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-648) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815) · [lfs.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-652) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:652 (littlefs: lfs_file_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-652) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815)


<a id="method-capi_fd0262a1d612a677"></a>
## `lfs_file_seek`

Изменить положение файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `off` | `lfs_soff_t` | Смещение в байтах относительно точки отсчёта whence. † |
| `whence` | `int` | Точка отсчёта перемещения: начало файла, текущая позиция или конец. † |

**Тип результата LMX:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_seek ( lfs_t * lfs , lfs_file_t * file , lfs_soff_t off , int whence )
```

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_file_seek`](../fs.lm2#L2942):**

```lm2
fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Изменение позиции определяется flag offset и откуда.
Возвращает новую позицию файла или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6255)

Источник: [lfs.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-628) · [Адаптер LMX: fs.lm2:2930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2930) · [lfs.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-632) · [Адаптер LMX: fs.lm2:2930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2930) · [lfs.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-628) · [Адаптер LMX: fs.lm2:2930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2930)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:632 (littlefs: lfs_file_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-632) · [Адаптер LMX: fs.lm2:2930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2930)


<a id="method-capi_184f71b945ba3346"></a>
## `lfs_file_size`

Вернуть размер файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_size ( lfs_t * lfs , lfs_file_t * file )
```

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_file_size`](../fs.lm2#L2849):**

```lm2
fs\littlefs\lfs_file_size(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Аналогично lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
Возвращает размер файла или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6319)

Источник: [lfs.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-654) · [Адаптер LMX: fs.lm2:2841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2841) · [lfs.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-658) · [Адаптер LMX: fs.lm2:2841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2841)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:658 (littlefs: lfs_file_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-658) · [Адаптер LMX: fs.lm2:2841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2841)


<a id="method-capi_fbd86351756b9f08"></a>
## `lfs_file_sync`

Синхронизировать файл в storage

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_sync ( lfs_t * lfs , lfs_file_t * file )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_sync`](../fs.lm2#L2837):**

```lm2
fs\littlefs\lfs_file_sync(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Любые ожидающие записи записываются в storage.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6203)

Источник: [lfs.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-604) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815) · [lfs.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-608) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:608 (littlefs: lfs_file_sync)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-608) · [Адаптер LMX: fs.lm2:2815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2815)


<a id="method-capi_695b3e309f358952"></a>
## `lfs_file_tell`

Вернуть позицию файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_tell ( lfs_t * lfs , lfs_file_t * file )
```

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_file_tell`](../fs.lm2#L2856):**

```lm2
fs\littlefs\lfs_file_tell(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
Возвращает позицию файла или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6290)

Источник: [lfs.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-642) · [Адаптер LMX: fs.lm2:2841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2841) · [lfs.h:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-646) · [Адаптер LMX: fs.lm2:2841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2841)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:646 (littlefs: lfs_file_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-646) · [Адаптер LMX: fs.lm2:2841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2841)


<a id="method-capi_aaa6f67f738228e6"></a>
## `lfs_file_truncate`

Усекает размер файла до указанного размера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `size` | `lfs_off_t` | Новая длина файла в байтах. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_truncate ( lfs_t * lfs , lfs_file_t * file , lfs_off_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_truncate`](../fs.lm2#L2925):**

```lm2
fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6273)

Источник: [lfs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-636) · [Адаптер LMX: fs.lm2:2915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2915) · [lfs.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-639) · [Адаптер LMX: fs.lm2:2915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2915) · [lfs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-636) · [Адаптер LMX: fs.lm2:2915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2915)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:639 (littlefs: lfs_file_truncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-639) · [Адаптер LMX: fs.lm2:2915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2915)


<a id="method-capi_9de086690de004a7"></a>
## `lfs_file_write`

Записать данные в файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `buffer` | `const: @` | Исходные байты для записи либо включения в контрольную сумму. † |
| `size` | `lfs_size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_file_write ( lfs_t * lfs , lfs_file_t * file , const void * buffer , lfs_size_t size )
```

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_file_write`](../fs.lm2#L2910):**

```lm2
fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Принимает buffer и размер, указывающие данные для записи. Фактически файл не будет обновляться в storage до тех пор, пока не будет вызвана синхронизация или закрытие.

Возвращает количество записанных byte или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6237)

Источник: [lfs.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-618) · [Адаптер LMX: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898) · [lfs.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-624) · [Адаптер LMX: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898) · [lfs.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-618) · [Адаптер LMX: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:624 (littlefs: lfs_file_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-624) · [Адаптер LMX: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898)

<a id="scenario-more_data_littlefs_remount"></a>
**Сохранить файл littlefs после повторного монтирования**

Создадим littlefs на модели флеш-памяти в обычном массиве байтов. Обработчики чтения, записи и стирания проверяют границы; программирование меняет биты только из единицы в нуль.

```lm3
include: "../bindings/fs.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_littlefs.lm2"

LittlefsRemount:
    return: int
    run:
        fs\littlefs\lfs_t: filesystem
        fs\littlefs\lfs_file_t: file
        [7]char: output
        Standard\memset(@output[0], 0, 7)
        LittlefsNative\resetMemoryDevice()
        Standard\assert(fs\lfs_format(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
        Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
        Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_CREAT() | LittlefsNative\LFS_O_WRONLY()) = 0)
        Standard\assert(fs\lfs_file_write(@filesystem, @file, "abc123", 6) = 6)
        Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
        Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
        Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_RDONLY()) = 0)
        Standard\assert(fs\lfs_file_read(@filesystem, @file, @output[0], 6) = 6 && Standard\strcmp(@output[0], "abc123") = 0)
        Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
        Standard\puts("littlefs after remount: abc123")
        return: 0
```

После записи abc123 размонтируем и заново смонтируем файловую систему. Чтение возвращает те же шесть байтов, что подтверждает сохранение данных в модели устройства.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d121f19bace7d4eb"></a>
## `lfs_format`

Отформатируйте блочное устройство с помощью Littlefs.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `config` | `const: @struct_lfs_config` | Настройки файловой системы и блочного устройства: обработчики чтения, записи, стирания и синхронизации, геометрия и кэши. † |

**Тип результата LMX:** `int`.

```c
int lfs_format ( lfs_t * lfs , const struct lfs_config * config )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_format`](../fs.lm2#L2725):**

```lm2
fs\littlefs\lfs_format(input_lfs input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

Публичный API

</details>

**Реализация C:** [lfs.c:5980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5980)

Источник: [lfs.c:5978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5978) · [lfs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-477) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716) · [lfs.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-484) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716) · [lfs.c:5978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5978) · [lfs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-477) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:484 (littlefs: lfs_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-484) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716)


<a id="method-capi_9cca701c6004bf99"></a>
## `lfs_free`

Освободить memory, используется только в том случае, если buffer не предоставлены Littlefs.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Выделенный блок памяти для освобождения. † |

```c
static inline void lfs_free ( void * p )
```

**Нативный результат:** `void`.

**Форма вызова [`lfs_free`](../fs.lm2#L2997):**

```lm2
fs\littlefs\lfs_free(input_p)
```

**Реализация в заголовке:** [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [Адаптер LMX: fs.lm2:2992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2992)

Источник: [lfs_util.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-256) · [Адаптер LMX: fs.lm2:2992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2992) · [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [Адаптер LMX: fs.lm2:2992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2992) · [lfs_util.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-256) · [Адаптер LMX: fs.lm2:2992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2992)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:257 (littlefs: lfs_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [Адаптер LMX: fs.lm2:2992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2992)


<a id="method-capi_bd152e8b78fa2fcd"></a>
## `lfs_frombe32`

Преобразование между 32-битным прямым порядком байтов и собственным порядком

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | 32-битное значение для преобразования между порядком узла и указанным little/big-endian представлением. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_frombe32 ( uint32_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_frombe32`](../fs.lm2#L3098):**

```lm2
fs\littlefs\lfs_frombe32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

Источник: [lfs_util.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-209) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-209) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:210 (littlefs: lfs_frombe32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)


<a id="method-capi_58291d026c5bef02"></a>
## `lfs_fromle32`

Преобразование между 32-битным прямым порядком байтов и собственным порядком

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | 32-битное значение для преобразования между порядком узла и указанным little/big-endian представлением. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_fromle32 ( uint32_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_fromle32`](../fs.lm2#L3104):**

```lm2
fs\littlefs\lfs_fromle32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

Источник: [lfs_util.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-186) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-186) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:187 (littlefs: lfs_fromle32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)


<a id="method-capi_44fe64437205c7fa"></a>
## `lfs_fs_gc`

Попробуйте любую работу по уборке

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_gc ( lfs_t * lfs )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_gc`](../fs.lm2#L3008):**

```lm2
fs\littlefs\lfs_fs_gc(input_lfs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это на данный момент:
1. Вызывает mkconsistent, если он еще не согласован с 2. Сжимает метаданные > compact_thresh
3.  Заполняет allocator блоков

Хотя в будущем могут быть добавлены дополнительные работы по уборке.

Вызов этой function не является обязательным, но может позволить перенести дорогостоящую работу по очистке на менее критичный по времени путь кода.

Возвращает отрицательный error code в случае сбоя. Ничего не достичь – это не ошибка.

</details>

**Реализация C:** [lfs.c:6497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6497)

Источник: [lfs.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-749) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002) · [lfs.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-763) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:763 (littlefs: lfs_fs_gc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-763) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002)


<a id="method-capi_a00f8b023b4041c8"></a>
## `lfs_fs_grow`

Увеличивает файловую систему до нового размера, обновляя суперблок новым количеством блоков.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `block_count` | `lfs_size_t` | Новое общее число блоков файловой системы на устройстве. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_grow ( lfs_t * lfs , lfs_size_t block_count )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_grow`](../fs.lm2#L2698):**

```lm2
fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если определен LFS_SHRINKNONRELOCATING, эта function также примет block_counts меньшего размера, чем текущая конфигурация, после проверки того, что ни один из удаляемых блоков не используется.
Обратите внимание, что псевдослучайное распределение блоков в Littlefs означает, что в общем случае это вряд ли сработает.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6513)

Источник: [lfs.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-767) · [Адаптер LMX: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2690) · [lfs.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-777) · [Адаптер LMX: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2690) · [lfs.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-767) · [Адаптер LMX: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2690)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:777 (littlefs: lfs_fs_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-777) · [Адаптер LMX: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2690)


<a id="method-capi_a1e4e1d35ef5a281"></a>
## `lfs_fs_mkconsistent`

Попытайтесь сделать файловую систему согласованной и готовой к записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_mkconsistent ( lfs_t * lfs )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_mkconsistent`](../fs.lm2#L3014):**

```lm2
fs\littlefs\lfs_fs_mkconsistent(input_lfs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызов этой function не является обязательным, согласованность будет неявно обеспечиваться при первой операции записи в файловую систему, но эта function позволяет выполнить работу раньше и без других изменений файловой системы.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6481)

Источник: [lfs.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-737) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002) · [lfs.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:745 (littlefs: lfs_fs_mkconsistent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-745) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002)


<a id="method-capi_2b2c64b0a60be730"></a>
## `lfs_fs_size`

Находит текущий размер файловой системы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_fs_size ( lfs_t * lfs )
```

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_fs_size`](../fs.lm2#L3030):**

```lm2
fs\littlefs\lfs_fs_size(input_lfs)
```

<a id="worked-capi_2b2c64b0a60be730"></a>
**Пример на LMX · `lfs_fs_size`**

Соберём входные данные для `lfs_fs_size` в одном описании метода.

```lm2
ReadLfsFsSize:
    @fs\littlefs\lfs_t: lfs
    return: fs\littlefs\lfs_ssize_t
    run:
        return: fs\littlefs\lfs_fs_size(lfs)
```

При вызове `run` получим значение типа `lfs_ssize_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Результат — это лучшее из возможного. Если файлы имеют общую structure COW, возвращаемый размер может быть больше, чем фактический размер файловой системы.

Возвращает количество выделенных блоков или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6451)

Источник: [lfs.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-719) · [Адаптер LMX: fs.lm2:3024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3024) · [lfs.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-725) · [Адаптер LMX: fs.lm2:3024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3024)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:725 (littlefs: lfs_fs_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-725) · [Адаптер LMX: fs.lm2:3024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3024)


<a id="method-capi_d3841decb195e8a7"></a>
## `lfs_fs_stat`

Операции файловой системы на уровне файловой системы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `fsinfo` | `@struct_lfs_fsinfo` | Принимает сведения о формате, версии и геометрии блоков файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_stat ( lfs_t * lfs , struct lfs_fsinfo * fsinfo )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_stat`](../fs.lm2#L2972):**

```lm2
fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Найдите на диске информацию о файловой системе

Заполняет structure fsinfo на основе файловой системы, найденной на диске.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6437)

Источник: [lfs.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-711) · [Адаптер LMX: fs.lm2:2964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2964) · [lfs.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-717) · [Адаптер LMX: fs.lm2:2964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2964) · [lfs.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-711) · [Адаптер LMX: fs.lm2:2964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2964)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:717 (littlefs: lfs_fs_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-717) · [Адаптер LMX: fs.lm2:2964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2964)


<a id="method-capi_d281d61542ee7c6e"></a>
## `lfs_fs_traverse`

Пройти через все блоки, используемые файловой системой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `cb` | `lfs_fs_traverse_cb_callback` | Обработчик, вызываемый для каждого занятого блока файловой системы. † |
| `data` | `@` | Контекст приложения для обработчика обхода занятых блоков. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_traverse ( lfs_t * lfs , int ( * cb ) ( void * , lfs_block_t ) , void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_traverse`](../fs.lm2#L2685):**

```lm2
fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Предоставленный callback будет вызываться для каждого адреса блока, который в данный момент используется файловой системой. Это можно использовать для определения того, какие блоки используются или какой объем памяти доступен.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6465)

Источник: [lfs.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-727) · [Адаптер LMX: fs.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2675) · [lfs.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-734) · [Адаптер LMX: fs.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2675) · [lfs.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-727) · [Адаптер LMX: fs.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2675)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:734 (littlefs: lfs_fs_traverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-734) · [Адаптер LMX: fs.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2675)


<a id="method-capi_980354c31342d150"></a>
## `lfs_getattr`

Получить пользовательский атрибут

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `uint8_t` | Определяемый приложением идентификатор типа атрибута файла или каталога. † |
| `buffer` | `@` | Место записи байтов, прочитанных из файла или его атрибута. † |
| `size` | `lfs_size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_getattr ( lfs_t * lfs , const char * path , uint8_t type , void * buffer , lfs_size_t size )
```

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_getattr`](../fs.lm2#L2670):**

```lm2
fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если при чтении сохраненный атрибут меньше buffer, он будет дополнен нулями. Если сохраненный атрибут больше, он будет автоматически усечен. Если атрибут не найден, возвращается ошибка LFS_ERR_NOATTR и buffer заполняется нулями.

Возвращает размер атрибута или отрицательный error code в случае сбоя.
Обратите внимание: возвращаемый размер — это размер атрибута на диске, независимо от размера buffer. Это можно использовать для динамического выделения buffer или проверки его существования.

</details>

**Реализация C:** [lfs.c:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6099)

Источник: [lfs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2656) · [lfs.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-541) · [Адаптер LMX: fs.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2656) · [lfs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-529) · [Адаптер LMX: fs.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2656)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:541 (littlefs: lfs_getattr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-541) · [Адаптер LMX: fs.lm2:2656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2656)


<a id="method-capi_e625f27624dd60c8"></a>
## `lfs_malloc`

Выделить memory, используется только в том случае, если для Littlefs не предоставлены buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрошенный размер выделения памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
static inline void * lfs_malloc ( size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`lfs_malloc`](../fs.lm2#L3041):**

```lm2
fs\littlefs\lfs_malloc(input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Littlefs current не имеет требований к alignment, поскольку он выделяет только buffer на уровне byte.

</details>

**Реализация в заголовке:** [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [Адаптер LMX: fs.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3035)

Источник: [lfs_util.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-241) · [Адаптер LMX: fs.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3035) · [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [Адаптер LMX: fs.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3035) · [lfs_util.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-241) · [Адаптер LMX: fs.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3035)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:245 (littlefs: lfs_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [Адаптер LMX: fs.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3035)


<a id="method-capi_685b4aac2078dfa0"></a>
## `lfs_max`

Встроенные function могут быть заменены более эффективными реализациями, специфичными для конкретной цепочки инструментов. LFS_NO_INTRINSICS возвращается к более дорогой базовой реализации C для целей отладки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |
| `b` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_max ( uint32_t a , uint32_t b )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_max`](../fs.lm2#L3157):**

```lm2
fs\littlefs\lfs_max(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function мин/макс для unsigned 32-битных чисел

</details>

**Реализация в заголовке:** [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148)

Источник: [lfs_util.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-121) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148) · [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148) · [lfs_util.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-121) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:126 (littlefs: lfs_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148)


<a id="method-capi_be348c9b5fab59dc"></a>
## `lfs_migrate`

Попытки перенести предыдущую версию Littlefs

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `cfg` | `const: @struct_lfs_config` | Настройки файловой системы и блочного устройства: обработчики чтения, записи, стирания и синхронизации, геометрия и кэши. † |

**Тип результата LMX:** `int`.

```c
int lfs_migrate ( lfs_t * lfs , const struct lfs_config * cfg )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_migrate`](../fs.lm2#L2712):**

```lm2
fs\littlefs\lfs_migrate(input_lfs input_cfg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Работает аналогично function lfs_format. Пытается смонтировать предыдущую версию Littlefs и обновить файловую систему, чтобы ее можно было смонтировать с текущей версией Littlefs.

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6529)

Источник: [lfs.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-782) · [Адаптер LMX: fs.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2703) · [lfs.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-793) · [Адаптер LMX: fs.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2703) · [lfs.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-782) · [Адаптер LMX: fs.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2703)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:793 (littlefs: lfs_migrate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-793) · [Адаптер LMX: fs.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2703)


<a id="method-capi_2f4bbe1e1dcf2f49"></a>
## `lfs_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |
| `b` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_min ( uint32_t a , uint32_t b )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_min`](../fs.lm2#L3163):**

```lm2
fs\littlefs\lfs_min(input_a input_b)
```

**Реализация в заголовке:** [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148)

Источник: [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:130 (littlefs: lfs_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [Адаптер LMX: fs.lm2:3148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3148)


<a id="method-capi_6236ae4923d8b151"></a>
## `lfs_mkdir`

Создать каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
int lfs_mkdir ( lfs_t * lfs , const char * path )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_mkdir`](../fs.lm2#L2580):**

```lm2
fs\littlefs\lfs_mkdir(input_lfs input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6335)

Источник: [lfs.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-664) · [Адаптер LMX: fs.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2572) · [lfs.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-667) · [Адаптер LMX: fs.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2572)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:667 (littlefs: lfs_mkdir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-667) · [Адаптер LMX: fs.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2572)


<a id="method-capi_aced235de146b953"></a>
## `lfs_mount`

Крепится немного

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `config` | `const: @struct_lfs_config` | Настройки файловой системы и блочного устройства: обработчики чтения, записи, стирания и синхронизации, геометрия и кэши. † |

**Тип результата LMX:** `int`.

```c
int lfs_mount ( lfs_t * lfs , const struct lfs_config * config )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_mount`](../fs.lm2#L2733):**

```lm2
fs\littlefs\lfs_mount(input_lfs input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется object Littlefs и структура конфигурации. Несколько файловых систем могут быть смонтированы одновременно с несколькими object Littlefs. И lfs, и config должны быть выделены во время монтирования. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6010)

Источник: [lfs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-487) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716) · [lfs.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-495) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716) · [lfs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-487) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:495 (littlefs: lfs_mount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-495) · [Адаптер LMX: fs.lm2:2716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2716)


<a id="method-capi_3476f2a76bf94a23"></a>
## `lfs_npw2`

Найдите наименьшую степень 2, большую или равную

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_npw2 ( uint32_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_npw2`](../fs.lm2#L3110):**

```lm2
fs\littlefs\lfs_npw2(input_a)
```

**Реализация в заголовке:** [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

Источник: [lfs_util.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-143) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-143) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:144 (littlefs: lfs_npw2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)


<a id="method-capi_809c15c037b7bbfc"></a>
## `lfs_popc`

Посчитайте количество двоичных единиц в

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_popc ( uint32_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_popc`](../fs.lm2#L3116):**

```lm2
fs\littlefs\lfs_popc(input_a)
```

**Реализация в заголовке:** [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

Источник: [lfs_util.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-169) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086) · [lfs_util.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-169) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:170 (littlefs: lfs_popc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)


<a id="method-capi_7e16810b5cc7fb9c"></a>
## `lfs_remove`

Удаляет файл или каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
int lfs_remove ( lfs_t * lfs , const char * path )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_remove`](../fs.lm2#L2587):**

```lm2
fs\littlefs\lfs_remove(input_lfs input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При удалении каталога он должен быть пустым.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6054)

Источник: [lfs.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-506) · [Адаптер LMX: fs.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2572) · [lfs.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-510) · [Адаптер LMX: fs.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2572)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:510 (littlefs: lfs_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-510) · [Адаптер LMX: fs.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2572)


<a id="method-capi_605604dc0f4d5f20"></a>
## `lfs_removeattr`

Удаляет пользовательский атрибут

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `uint8_t` | Определяемый приложением идентификатор типа атрибута файла или каталога. † |

**Тип результата LMX:** `int`.

```c
int lfs_removeattr ( lfs_t * lfs , const char * path , uint8_t type )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_removeattr`](../fs.lm2#L2632):**

```lm2
fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если атрибут не найден, ничего не происходит.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6134)

Источник: [lfs.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-557) · [Адаптер LMX: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622) · [lfs.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-562) · [Адаптер LMX: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622) · [lfs.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-557) · [Адаптер LMX: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:562 (littlefs: lfs_removeattr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-562) · [Адаптер LMX: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622)


<a id="method-capi_165f07a9105c62e7"></a>
## `lfs_rename`

Переименуйте или переместите файл или каталог

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `oldpath` | `const: @char` | Существующий путь файловой системы для переименования. † |
| `newpath` | `const: @char` | Целевой путь файловой системы после переименования. † |

**Тип результата LMX:** `int`.

```c
int lfs_rename ( lfs_t * lfs , const char * oldpath , const char * newpath )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_rename`](../fs.lm2#L2602):**

```lm2
fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если пункт назначения существует, он должен соответствовать type источника.
Если местом назначения является каталог, он должен быть пустым.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6070)

Источник: [lfs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-514) · [Адаптер LMX: fs.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2592) · [lfs.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-520) · [Адаптер LMX: fs.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2592) · [lfs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-514) · [Адаптер LMX: fs.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2592)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:520 (littlefs: lfs_rename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-520) · [Адаптер LMX: fs.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2592)


<a id="method-capi_6e6913024e7ed885"></a>
## `lfs_scmp`

Найдите сравнение последовательностей a и b, это расстояние между a и b, игнорируя переполнение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |
| `b` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |

**Тип результата LMX:** `int`.

```c
static inline int lfs_scmp ( uint32_t a , uint32_t b )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_scmp`](../fs.lm2#L3175):**

```lm2
fs\littlefs\lfs_scmp(input_a input_b)
```

**Реализация в заголовке:** [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [Адаптер LMX: fs.lm2:3167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3167)

Источник: [lfs_util.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-180) · [Адаптер LMX: fs.lm2:3167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3167) · [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [Адаптер LMX: fs.lm2:3167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3167) · [lfs_util.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-180) · [Адаптер LMX: fs.lm2:3167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3167)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:182 (littlefs: lfs_scmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [Адаптер LMX: fs.lm2:3167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3167)


<a id="method-capi_9c2b2494b2cf7a90"></a>
## `lfs_setattr`

Установить пользовательские атрибуты

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `uint8_t` | Определяемый приложением идентификатор типа атрибута файла или каталога. † |
| `buffer` | `const: @` | Исходные байты для записи либо включения в контрольную сумму. † |
| `size` | `lfs_size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `int`.

```c
int lfs_setattr ( lfs_t * lfs , const char * path , uint8_t type , const void * buffer , lfs_size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_setattr`](../fs.lm2#L2651):**

```lm2
fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если атрибут не найден, он будет создан неявно.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6116)

Источник: [lfs.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-545) · [Адаптер LMX: fs.lm2:2637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2637) · [lfs.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-552) · [Адаптер LMX: fs.lm2:2637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2637) · [lfs.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-545) · [Адаптер LMX: fs.lm2:2637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2637)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:552 (littlefs: lfs_setattr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-552) · [Адаптер LMX: fs.lm2:2637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2637)


<a id="method-capi_627816752992aa9c"></a>
## `lfs_stat`

Найти информацию о файле или каталоге

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `info` | `@struct_lfs_info` | Принимает метаданные файла или элемента каталога: имя, вид и размер файла. † |

**Тип результата LMX:** `int`.

```c
int lfs_stat ( lfs_t * lfs , const char * path , struct lfs_info * info )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_stat`](../fs.lm2#L2617):**

```lm2
fs\littlefs\lfs_stat(input_lfs input_path input_info)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6085)

Источник: [lfs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-523) · [Адаптер LMX: fs.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2607) · [lfs.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-527) · [Адаптер LMX: fs.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2607) · [lfs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-523) · [Адаптер LMX: fs.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2607)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:527 (littlefs: lfs_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-527) · [Адаптер LMX: fs.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2607)


<a id="method-capi_c2e9f788e7390168"></a>
## `lfs_tobe32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | 32-битное значение для преобразования между порядком узла и указанным little/big-endian представлением. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_tobe32 ( uint32_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_tobe32`](../fs.lm2#L3121):**

```lm2
fs\littlefs\lfs_tobe32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

Источник: [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:228 (littlefs: lfs_tobe32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)


<a id="method-capi_df9ba43deda98c35"></a>
## `lfs_tole32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | 32-битное значение для преобразования между порядком узла и указанным little/big-endian представлением. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_tole32 ( uint32_t a )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_tole32`](../fs.lm2#L3126):**

```lm2
fs\littlefs\lfs_tole32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

Источник: [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs_util.h:205 (littlefs: lfs_tole32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [Адаптер LMX: fs.lm2:3086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3086)


<a id="method-capi_d2935483c91c5e03"></a>
## `lfs_unmount`

Размонтирует немногоfs

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_unmount ( lfs_t * lfs )
```

**Нативный результат:** `int`.

**Форма вызова [`lfs_unmount`](../fs.lm2#L3020):**

```lm2
fs\littlefs\lfs_unmount(input_lfs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ничего не делает, кроме освобождения выделенных ресурсов.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6039)

Источник: [lfs.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-497) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002) · [lfs.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-501) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Исходник C: lfs.h:501 (littlefs: lfs_unmount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-501) · [Адаптер LMX: fs.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3002)
