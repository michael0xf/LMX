# storage_extra:littlefs — справка по методам

Закреплённая версия исходников: `2.11 (LFS_VERSION 0x0002000b; disk 2.1)`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `lfs_crc`

Для littlefs начнём CRC с 32 единиц в двоичной записи. Обработаем девять байтов ASCII `123456789`.

```lm2
CrcState:
    const: bytes :@
    return: uint32_t
    run:
        initial :uint32_t 0xFFFFFFFF
        count :size_t 9
        return: fs.littlefs\lfs_crc(initial bytes count)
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

**Форма вызова [`lfs_aligndown`](../fs.lm2#L3003):**

```lm2
fs.littlefs\lfs_aligndown(input_a input_alignment)
```

**Реализация в заголовке:** [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [LMX adapter: fs.lm2:2996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2996)

Источник: [lfs_util.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-134) · [LMX adapter: fs.lm2:2996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2996) · [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135) · [LMX adapter: fs.lm2:2996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2996) · [lfs_util.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-134) · [LMX adapter: fs.lm2:2996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2996)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_alignup`](../fs.lm2#L3009):**

```lm2
fs.littlefs\lfs_alignup(input_a input_alignment)
```

**Реализация в заголовке:** [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [LMX adapter: fs.lm2:2996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2996)

Источник: [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139) · [LMX adapter: fs.lm2:2996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2996)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_crc`](../fs.lm2#L2893):**

```lm2
fs.littlefs\lfs_crc(input_crc input_buffer input_size)
```

**Реализация C:** [lfs_util.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-17)

**Реализация в заголовке:** [lfs_util.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-234) · [LMX adapter: fs.lm2:2883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2883)

Источник: [lfs_util.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-16) · [lfs_util.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-238) · [LMX adapter: fs.lm2:2883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2883) · [lfs_util.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-16)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_ctz`](../fs.lm2#L2958):**

```lm2
fs.littlefs\lfs_ctz(input_a)
```

**Реализация в заголовке:** [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

Источник: [lfs_util.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-159) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-159) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_dir_close`](../fs.lm2#L2652):**

```lm2
fs.littlefs\lfs_dir_close(input_lfs input_dir)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Освобождает все выделенные ресурсы.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6365)

Источник: [lfs.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-676) · [LMX adapter: fs.lm2:2644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2644) · [lfs.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-680) · [LMX adapter: fs.lm2:2644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2644)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_dir_open`](../fs.lm2#L2686):**

```lm2
fs.littlefs\lfs_dir_open(input_lfs input_dir input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После открытия каталога его можно использовать с чтением для перебора файлов.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6350)

Источник: [lfs.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-670) · [LMX adapter: fs.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2676) · [lfs.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-674) · [LMX adapter: fs.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2676)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_dir_read`](../fs.lm2#L2716):**

```lm2
fs.littlefs\lfs_dir_read(input_lfs input_dir input_info)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает положительное значение в случае успеха, 0 в конце каталога или отрицательный error code в случае неудачи.

</details>

**Реализация C:** [lfs.c:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6379)

Источник: [lfs.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-682) · [LMX adapter: fs.lm2:2706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2706) · [lfs.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-687) · [LMX adapter: fs.lm2:2706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2706) · [lfs.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-682) · [LMX adapter: fs.lm2:2706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2706)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_dir_rewind`](../fs.lm2#L2659):**

```lm2
fs.littlefs\lfs_dir_rewind(input_lfs input_dir)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6423)

Источник: [lfs.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-705) · [LMX adapter: fs.lm2:2644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2644) · [lfs.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-708) · [LMX adapter: fs.lm2:2644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2644)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_dir_seek`](../fs.lm2#L2701):**

```lm2
fs.littlefs\lfs_dir_seek(input_lfs input_dir input_off)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Новое значение off должно быть значением, полученным ранее из команды Tell, и задает абсолютное offset при поиске в каталоге.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6394)

Источник: [lfs.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-689) · [LMX adapter: fs.lm2:2691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2691) · [lfs.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-695) · [LMX adapter: fs.lm2:2691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2691) · [lfs.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-689) · [LMX adapter: fs.lm2:2691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2691)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_dir_tell`](../fs.lm2#L2671):**

```lm2
fs.littlefs\lfs_dir_tell(input_lfs input_dir)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращенное offset предназначено только для использования поиском и может не иметь смысла, но указывает текущую позицию в итерации каталога.

Возвращает позицию каталога или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6409)

Источник: [lfs.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-697) · [LMX adapter: fs.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2663) · [lfs.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-703) · [LMX adapter: fs.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2663)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_close`](../fs.lm2#L2729):**

```lm2
fs.littlefs\lfs_file_close(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Любые ожидающие записи записываются в storage, как если бы была вызвана синхронизация, и освобождают все выделенные ресурсы.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6187)

Источник: [lfs.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-596) · [LMX adapter: fs.lm2:2721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2721) · [lfs.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-602) · [LMX adapter: fs.lm2:2721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2721)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_open`](../fs.lm2#L2779):**

```lm2
fs.littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6150)

Источник: [lfs.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-569) · [LMX adapter: fs.lm2:2767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2767) · [lfs.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-575) · [LMX adapter: fs.lm2:2767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2767) · [lfs.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-569) · [LMX adapter: fs.lm2:2767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2767)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_opencfg`](../fs.lm2#L2799):**

```lm2
fs.littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Структура конфигурации предоставляет дополнительные параметры конфигурации для каждого файла, как описано выше. Структура конфигурации должна оставаться выделенной, пока файл открыт, а структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6167)

Источник: [lfs.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-582) · [LMX adapter: fs.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2784) · [lfs.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-592) · [LMX adapter: fs.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2784) · [lfs.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-582) · [LMX adapter: fs.lm2:2784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2784)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_read`](../fs.lm2#L2865):**

```lm2
fs.littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Принимает buffer и размер, указывающий, где хранить считанные данные.
Возвращает количество прочитанных byte или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6219)

Источник: [lfs.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-610) · [LMX adapter: fs.lm2:2853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2853) · [lfs.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-614) · [LMX adapter: fs.lm2:2853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2853) · [lfs.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-610) · [LMX adapter: fs.lm2:2853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2853)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_rewind`](../fs.lm2#L2736):**

```lm2
fs.littlefs\lfs_file_rewind(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
. Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6305)

Источник: [lfs.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-648) · [LMX adapter: fs.lm2:2721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2721) · [lfs.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-652) · [LMX adapter: fs.lm2:2721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2721)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_seek`](../fs.lm2#L2848):**

```lm2
fs.littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Изменение позиции определяется flag offset и откуда.
Возвращает новую позицию файла или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6255)

Источник: [lfs.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-628) · [LMX adapter: fs.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2836) · [lfs.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-632) · [LMX adapter: fs.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2836) · [lfs.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-628) · [LMX adapter: fs.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2836)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_size`](../fs.lm2#L2755):**

```lm2
fs.littlefs\lfs_file_size(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Аналогично lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
Возвращает размер файла или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6319)

Источник: [lfs.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-654) · [LMX adapter: fs.lm2:2747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2747) · [lfs.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-658) · [LMX adapter: fs.lm2:2747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2747)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_sync`](../fs.lm2#L2743):**

```lm2
fs.littlefs\lfs_file_sync(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Любые ожидающие записи записываются в storage.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6203)

Источник: [lfs.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-604) · [LMX adapter: fs.lm2:2721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2721) · [lfs.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-608) · [LMX adapter: fs.lm2:2721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2721)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_tell`](../fs.lm2#L2762):**

```lm2
fs.littlefs\lfs_file_tell(input_lfs input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
Возвращает позицию файла или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6290)

Источник: [lfs.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-642) · [LMX adapter: fs.lm2:2747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2747) · [lfs.h:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-646) · [LMX adapter: fs.lm2:2747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2747)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_truncate`](../fs.lm2#L2831):**

```lm2
fs.littlefs\lfs_file_truncate(input_lfs input_file input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6273)

Источник: [lfs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-636) · [LMX adapter: fs.lm2:2821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2821) · [lfs.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-639) · [LMX adapter: fs.lm2:2821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2821) · [lfs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-636) · [LMX adapter: fs.lm2:2821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2821)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_file_write`](../fs.lm2#L2816):**

```lm2
fs.littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Принимает buffer и размер, указывающие данные для записи. Фактически файл не будет обновляться в storage до тех пор, пока не будет вызвана синхронизация или закрытие.

Возвращает количество записанных byte или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6237)

Источник: [lfs.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-618) · [LMX adapter: fs.lm2:2804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2804) · [lfs.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-624) · [LMX adapter: fs.lm2:2804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2804) · [lfs.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-618) · [LMX adapter: fs.lm2:2804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2804)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)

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
        filesystem :fs.littlefs\lfs_t
        file :fs.littlefs\lfs_file_t
        output :[7]char
        standard.memset(@output[0], 0, 7)
        storage_extra_littlefs.resetMemoryDevice()
        standard.assert(fs.lfs_format(@filesystem, storage_extra_littlefs.memoryDeviceConfig()) = 0)
        standard.assert(fs.lfs_mount(@filesystem, storage_extra_littlefs.memoryDeviceConfig()) = 0)
        standard.assert(fs.lfs_file_open(@filesystem, @file, "sample", storage_extra_littlefs.LFS_O_CREAT() | storage_extra_littlefs.LFS_O_WRONLY()) = 0)
        standard.assert(fs.lfs_file_write(@filesystem, @file, "abc123", 6) = 6)
        standard.assert(fs.lfs_file_close(@filesystem, @file) = 0 && fs.lfs_unmount(@filesystem) = 0)
        standard.assert(fs.lfs_mount(@filesystem, storage_extra_littlefs.memoryDeviceConfig()) = 0)
        standard.assert(fs.lfs_file_open(@filesystem, @file, "sample", storage_extra_littlefs.LFS_O_RDONLY()) = 0)
        standard.assert(fs.lfs_file_read(@filesystem, @file, @output[0], 6) = 6 && standard.strcmp(@output[0], "abc123") = 0)
        standard.assert(fs.lfs_file_close(@filesystem, @file) = 0 && fs.lfs_unmount(@filesystem) = 0)
        standard.puts("littlefs after remount: abc123")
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

**Форма вызова [`lfs_format`](../fs.lm2#L2631):**

```lm2
fs.littlefs\lfs_format(input_lfs input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

Публичный API

</details>

**Реализация C:** [lfs.c:5980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5980)

Источник: [lfs.c:5978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5978) · [lfs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-477) · [LMX adapter: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622) · [lfs.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-484) · [LMX adapter: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622) · [lfs.c:5978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5978) · [lfs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-477) · [LMX adapter: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_free`](../fs.lm2#L2903):**

```lm2
fs.littlefs\lfs_free(input_p)
```

**Реализация в заголовке:** [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [LMX adapter: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898)

Источник: [lfs_util.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-256) · [LMX adapter: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898) · [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257) · [LMX adapter: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898) · [lfs_util.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-256) · [LMX adapter: fs.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2898)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_frombe32`](../fs.lm2#L2964):**

```lm2
fs.littlefs\lfs_frombe32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

Источник: [lfs_util.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-209) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-209) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_fromle32`](../fs.lm2#L2970):**

```lm2
fs.littlefs\lfs_fromle32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

Источник: [lfs_util.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-186) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-186) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_fs_gc`](../fs.lm2#L2914):**

```lm2
fs.littlefs\lfs_fs_gc(input_lfs)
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

Источник: [lfs.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-749) · [LMX adapter: fs.lm2:2908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2908) · [lfs.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-763) · [LMX adapter: fs.lm2:2908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2908)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_fs_grow`](../fs.lm2#L2604):**

```lm2
fs.littlefs\lfs_fs_grow(input_lfs input_block_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если определен LFS_SHRINKNONRELOCATING, эта function также примет block_counts меньшего размера, чем текущая конфигурация, после проверки того, что ни один из удаляемых блоков не используется.
Обратите внимание, что псевдослучайное распределение блоков в Littlefs означает, что в общем случае это вряд ли сработает.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6513)

Источник: [lfs.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-767) · [LMX adapter: fs.lm2:2596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2596) · [lfs.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-777) · [LMX adapter: fs.lm2:2596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2596) · [lfs.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-767) · [LMX adapter: fs.lm2:2596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2596)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_fs_mkconsistent`](../fs.lm2#L2920):**

```lm2
fs.littlefs\lfs_fs_mkconsistent(input_lfs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызов этой function не является обязательным, согласованность будет неявно обеспечиваться при первой операции записи в файловую систему, но эта function позволяет выполнить работу раньше и без других изменений файловой системы.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6481)

Источник: [lfs.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-737) · [LMX adapter: fs.lm2:2908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2908) · [lfs.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-745) · [LMX adapter: fs.lm2:2908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2908)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_fs_size`](../fs.lm2#L2936):**

```lm2
fs.littlefs\lfs_fs_size(input_lfs)
```

<a id="worked-capi_2b2c64b0a60be730"></a>
**Пример на LMX · `lfs_fs_size`**

Соберём входные данные для `lfs_fs_size` в одном описании метода.

```lm2
ReadLfsFsSize:
    lfs :@fs.littlefs\lfs_t
    return: fs.littlefs\lfs_ssize_t
    run:
        return: fs.littlefs\lfs_fs_size(lfs)
```

При вызове `run` получим значение типа `lfs_ssize_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Результат — это лучшее из возможного. Если файлы имеют общую structure COW, возвращаемый размер может быть больше, чем фактический размер файловой системы.

Возвращает количество выделенных блоков или отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6451)

Источник: [lfs.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-719) · [LMX adapter: fs.lm2:2930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2930) · [lfs.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-725) · [LMX adapter: fs.lm2:2930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2930)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_fs_stat`](../fs.lm2#L2878):**

```lm2
fs.littlefs\lfs_fs_stat(input_lfs input_fsinfo)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Найдите на диске информацию о файловой системе

Заполняет structure fsinfo на основе файловой системы, найденной на диске.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6437)

Источник: [lfs.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-711) · [LMX adapter: fs.lm2:2870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2870) · [lfs.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-717) · [LMX adapter: fs.lm2:2870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2870) · [lfs.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-711) · [LMX adapter: fs.lm2:2870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2870)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_fs_traverse`](../fs.lm2#L2591):**

```lm2
fs.littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Предоставленный callback будет вызываться для каждого адреса блока, который в данный момент используется файловой системой. Это можно использовать для определения того, какие блоки используются или какой объем памяти доступен.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6465)

Источник: [lfs.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-727) · [LMX adapter: fs.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2581) · [lfs.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-734) · [LMX adapter: fs.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2581) · [lfs.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-727) · [LMX adapter: fs.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2581)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_getattr`](../fs.lm2#L2576):**

```lm2
fs.littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если при чтении сохраненный атрибут меньше buffer, он будет дополнен нулями. Если сохраненный атрибут больше, он будет автоматически усечен. Если атрибут не найден, возвращается ошибка LFS_ERR_NOATTR и buffer заполняется нулями.

Возвращает размер атрибута или отрицательный error code в случае сбоя.
Обратите внимание: возвращаемый размер — это размер атрибута на диске, независимо от размера buffer. Это можно использовать для динамического выделения buffer или проверки его существования.

</details>

**Реализация C:** [lfs.c:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6099)

Источник: [lfs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-529) · [LMX adapter: fs.lm2:2562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2562) · [lfs.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-541) · [LMX adapter: fs.lm2:2562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2562) · [lfs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-529) · [LMX adapter: fs.lm2:2562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2562)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_malloc`](../fs.lm2#L2947):**

```lm2
fs.littlefs\lfs_malloc(input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Littlefs current не имеет требований к alignment, поскольку он выделяет только buffer на уровне byte.

</details>

**Реализация в заголовке:** [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [LMX adapter: fs.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2941)

Источник: [lfs_util.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-241) · [LMX adapter: fs.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2941) · [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245) · [LMX adapter: fs.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2941) · [lfs_util.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-241) · [LMX adapter: fs.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2941)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_max`](../fs.lm2#L3021):**

```lm2
fs.littlefs\lfs_max(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function мин/макс для unsigned 32-битных чисел

</details>

**Реализация в заголовке:** [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [LMX adapter: fs.lm2:3013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3013)

Источник: [lfs_util.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-121) · [LMX adapter: fs.lm2:3013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3013) · [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126) · [LMX adapter: fs.lm2:3013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3013) · [lfs_util.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-121) · [LMX adapter: fs.lm2:3013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3013)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_migrate`](../fs.lm2#L2618):**

```lm2
fs.littlefs\lfs_migrate(input_lfs input_cfg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Работает аналогично function lfs_format. Пытается смонтировать предыдущую версию Littlefs и обновить файловую систему, чтобы ее можно было смонтировать с текущей версией Littlefs.

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6529)

Источник: [lfs.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-782) · [LMX adapter: fs.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2609) · [lfs.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-793) · [LMX adapter: fs.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2609) · [lfs.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-782) · [LMX adapter: fs.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2609)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_min`](../fs.lm2#L3027):**

```lm2
fs.littlefs\lfs_min(input_a input_b)
```

**Реализация в заголовке:** [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [LMX adapter: fs.lm2:3013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3013)

Источник: [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130) · [LMX adapter: fs.lm2:3013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3013)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_mkdir`](../fs.lm2#L2487):**

```lm2
fs.littlefs\lfs_mkdir(input_lfs input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6335)

Источник: [lfs.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-664) · [LMX adapter: fs.lm2:2479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2479) · [lfs.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-667) · [LMX adapter: fs.lm2:2479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2479)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_mount`](../fs.lm2#L2639):**

```lm2
fs.littlefs\lfs_mount(input_lfs input_config)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется object Littlefs и структура конфигурации. Несколько файловых систем могут быть смонтированы одновременно с несколькими object Littlefs. И lfs, и config должны быть выделены во время монтирования. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6010)

Источник: [lfs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-487) · [LMX adapter: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622) · [lfs.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-495) · [LMX adapter: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622) · [lfs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-487) · [LMX adapter: fs.lm2:2622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2622)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_npw2`](../fs.lm2#L2976):**

```lm2
fs.littlefs\lfs_npw2(input_a)
```

**Реализация в заголовке:** [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

Источник: [lfs_util.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-143) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-143) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_popc`](../fs.lm2#L2982):**

```lm2
fs.littlefs\lfs_popc(input_a)
```

**Реализация в заголовке:** [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

Источник: [lfs_util.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-169) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952) · [lfs_util.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-169) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_remove`](../fs.lm2#L2494):**

```lm2
fs.littlefs\lfs_remove(input_lfs input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При удалении каталога он должен быть пустым.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6054)

Источник: [lfs.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-506) · [LMX adapter: fs.lm2:2479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2479) · [lfs.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-510) · [LMX adapter: fs.lm2:2479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2479)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_removeattr`](../fs.lm2#L2538):**

```lm2
fs.littlefs\lfs_removeattr(input_lfs input_path input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если атрибут не найден, ничего не происходит.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6134)

Источник: [lfs.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-557) · [LMX adapter: fs.lm2:2528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2528) · [lfs.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-562) · [LMX adapter: fs.lm2:2528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2528) · [lfs.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-557) · [LMX adapter: fs.lm2:2528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2528)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_rename`](../fs.lm2#L2508):**

```lm2
fs.littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если пункт назначения существует, он должен соответствовать type источника.
Если местом назначения является каталог, он должен быть пустым.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6070)

Источник: [lfs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-514) · [LMX adapter: fs.lm2:2499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2499) · [lfs.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-520) · [LMX adapter: fs.lm2:2499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2499) · [lfs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-514) · [LMX adapter: fs.lm2:2499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2499)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_scmp`](../fs.lm2#L3038):**

```lm2
fs.littlefs\lfs_scmp(input_a input_b)
```

**Реализация в заголовке:** [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [LMX adapter: fs.lm2:3031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3031)

Источник: [lfs_util.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-180) · [LMX adapter: fs.lm2:3031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3031) · [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182) · [LMX adapter: fs.lm2:3031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3031) · [lfs_util.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-180) · [LMX adapter: fs.lm2:3031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-3031)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_setattr`](../fs.lm2#L2557):**

```lm2
fs.littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если атрибут не найден, он будет создан неявно.

Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6116)

Источник: [lfs.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-545) · [LMX adapter: fs.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2543) · [lfs.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-552) · [LMX adapter: fs.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2543) · [lfs.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-545) · [LMX adapter: fs.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2543)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_stat`](../fs.lm2#L2523):**

```lm2
fs.littlefs\lfs_stat(input_lfs input_path input_info)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6085)

Источник: [lfs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-523) · [LMX adapter: fs.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2513) · [lfs.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-527) · [LMX adapter: fs.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2513) · [lfs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-523) · [LMX adapter: fs.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2513)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_tobe32`](../fs.lm2#L2987):**

```lm2
fs.littlefs\lfs_tobe32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

Источник: [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_tole32`](../fs.lm2#L2992):**

```lm2
fs.littlefs\lfs_tole32(input_a)
```

**Реализация в заголовке:** [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

Источник: [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205) · [LMX adapter: fs.lm2:2952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2952)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)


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

**Форма вызова [`lfs_unmount`](../fs.lm2#L2926):**

```lm2
fs.littlefs\lfs_unmount(input_lfs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ничего не делает, кроме освобождения выделенных ресурсов.
Возвращает отрицательный error code в случае сбоя.

</details>

**Реализация C:** [lfs.c:6039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6039)

Источник: [lfs.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-497) · [LMX adapter: fs.lm2:2908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2908) · [lfs.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=ru#line-501) · [LMX adapter: fs.lm2:2908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=ru#line-2908)

[По теме: Как path, file handle и filesystem связывают имя с хранилищем](../../../../html/read.html?doc=html/reading/files-paths.ru.md&lang=ru)
