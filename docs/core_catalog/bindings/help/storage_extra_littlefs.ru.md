# storage_extra:littlefs — справка по методам

Закреплённая версия исходников: `2.11 (LFS_VERSION 0x0002000b; disk 2.1)`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_c67498f5d593b974"></a>
## `lfs_aligndown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |
| `alignment` | `uint32_t` | Граница выравнивания для округления целого вверх или вниз. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_aligndown ( uint32_t a , uint32_t alignment )
```

Выровнять по ближайшему размеру, кратному размеру

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_aligndown`](../fs.lm2#L3183):**

```lm2
fs\littlefs\lfs_aligndown(input_a input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-135)

Источник: [lfs_util.h:134](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L134) · [lfs_util.h:135](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135) · [lfs_util.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L134)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_aligndown](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135)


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

**Форма вызова [`lfs_alignup`](../fs.lm2#L3189):**

```lm2
fs\littlefs\lfs_alignup(input_a input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-139)

Источник: [lfs_util.h:139](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_alignup](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)


<a id="method-capi_f288d7d026fe4d39"></a>
## `lfs_crc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `uint32_t` | Текущий накопитель CRC для обновления переданными байтами. † |
| `buffer` | `const_void_ptr` | Исходные байты для записи либо включения в контрольную сумму. † |
| `size` | `size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t lfs_crc ( uint32_t crc , const void * buffer , size_t size )
```

Программная реализация CRC с небольшой справочной таблицей

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_crc`](../fs.lm2#L3052):**

```lm2
fs\littlefs\lfs_crc(input_crc input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs_util.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=ru#line-17)

**Реализация в заголовке:** [lfs_util.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-234)

Источник: [lfs_util.c:16](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.c#L16) · [lfs_util.h:238](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238) · [lfs_util.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.c#L16)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_crc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238)


<a id="method-capi_2d0092af553b87ec"></a>
## `lfs_ctz`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_ctz ( uint32_t a )
```

Подсчитайте количество конечных двоичных нулей в lfs_ctz(0) , может быть неопределенным.

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_ctz`](../fs.lm2#L3137):**

```lm2
fs\littlefs\lfs_ctz(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-161)

Источник: [lfs_util.h:159](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L159) · [lfs_util.h:161](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161) · [lfs_util.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L159)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_ctz](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161)


<a id="method-capi_888448bad9b79919"></a>
## `lfs_dir_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_close ( lfs_t * lfs , lfs_dir_t * dir )
```

Закрыть каталог

Освобождает все выделенные ресурсы.
Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_close`](../fs.lm2#L2812):**

```lm2
fs\littlefs\lfs_dir_close(input_lfs input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6365)

Источник: [lfs.h:676](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L676) · [lfs.h:680](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)


<a id="method-capi_d228af52ecc9100b"></a>
## `lfs_dir_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_open ( lfs_t * lfs , lfs_dir_t * dir , const char * path )
```

Открыть каталог

После открытия каталога его можно использовать с чтением для перебора файлов.
Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_open`](../fs.lm2#L2846):**

```lm2
fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6350)

Источник: [lfs.h:670](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L670) · [lfs.h:674](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)


<a id="method-capi_45e9f601871c8e69"></a>
## `lfs_dir_read`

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

Прочитать запись в каталоге

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает положительное значение в случае успеха, 0 в конце каталога или отрицательный error code в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_read`](../fs.lm2#L2876):**

```lm2
fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6379)

Источник: [lfs.h:682](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L682) · [lfs.h:687](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687) · [lfs.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L682)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687)


<a id="method-capi_6ee038a45fe40691"></a>
## `lfs_dir_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |

**Тип результата LMX:** `int`.

```c
int lfs_dir_rewind ( lfs_t * lfs , lfs_dir_t * dir )
```

Измените положение каталога на начало каталога

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_rewind`](../fs.lm2#L2819):**

```lm2
fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6423)

Источник: [lfs.h:705](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L705) · [lfs.h:708](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)


<a id="method-capi_83d833cf91e17ead"></a>
## `lfs_dir_seek`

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

Изменить положение каталога

Новое значение off должно быть значением, полученным ранее из команды Tell, и задает абсолютное offset при поиске в каталоге.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_dir_seek`](../fs.lm2#L2861):**

```lm2
fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6394)

Источник: [lfs.h:689](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L689) · [lfs.h:695](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695) · [lfs.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L689)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695)


<a id="method-capi_da313469df66e007"></a>
## `lfs_dir_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `dir` | `@lfs_dir_t` | Итератор по каталогу LittleFS. † |

**Тип результата LMX:** `lfs_soff_t`.

```c
lfs_soff_t lfs_dir_tell ( lfs_t * lfs , lfs_dir_t * dir )
```

Вернуть позицию каталога

Возвращенное offset предназначено только для использования поиском и может не иметь смысла, но указывает текущую позицию в итерации каталога.

Возвращает позицию каталога или отрицательный error code в случае сбоя.

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_dir_tell`](../fs.lm2#L2831):**

```lm2
fs\littlefs\lfs_dir_tell(input_lfs input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6409)

Источник: [lfs.h:697](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L697) · [lfs.h:703](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_dir_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)


<a id="method-capi_fac298f7bfa02e40"></a>
## `lfs_file_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_close ( lfs_t * lfs , lfs_file_t * file )
```

Закрыть файл

Любые ожидающие записи записываются в storage, как если бы была вызвана синхронизация, и освобождают все выделенные ресурсы.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_close`](../fs.lm2#L2889):**

```lm2
fs\littlefs\lfs_file_close(input_lfs input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6187)

Источник: [lfs.h:596](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L596) · [lfs.h:602](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)


<a id="method-capi_690940a9fd865800"></a>
## `lfs_file_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `int` | Флаги открытия файла для доступа на чтение или запись, создания, усечения либо добавления. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_open ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags )
```

Открыть файл

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_open`](../fs.lm2#L2939):**

```lm2
fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6150)

Источник: [lfs.h:569](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L569) · [lfs.h:575](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575) · [lfs.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L569)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575)


<a id="method-capi_6e8b268b535e49a0"></a>
## `lfs_file_opencfg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `int` | Флаги открытия файла для доступа на чтение или запись, создания, усечения либо добавления. † |
| `config` | `@const_struct_lfs_file_config` | Индивидуальные настройки файла с буфером кэша и пользовательскими атрибутами. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_opencfg ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags , const struct lfs_file_config * config )
```

Открыть файл с дополнительной конфигурацией

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Структура конфигурации предоставляет дополнительные параметры конфигурации для каждого файла, как описано выше. Структура конфигурации должна оставаться выделенной, пока файл открыт, а структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_opencfg`](../fs.lm2#L2958):**

```lm2
fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6167)

Источник: [lfs.h:582](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L582) · [lfs.h:592](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592) · [lfs.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L582)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_opencfg](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592)


<a id="method-capi_10fd33f8982a93bb"></a>
## `lfs_file_read`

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

Чтение данных из файла

Принимает buffer и размер, указывающий, где хранить считанные данные.
Возвращает количество прочитанных byte или отрицательный error code в случае сбоя.

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_file_read`](../fs.lm2#L3024):**

```lm2
fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6219)

Источник: [lfs.h:610](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L610) · [lfs.h:614](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614) · [lfs.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L610)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614)


<a id="method-capi_1ce652a11d5ec996"></a>
## `lfs_file_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_rewind ( lfs_t * lfs , lfs_file_t * file )
```

Измените положение файла на начало файла

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
. Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_rewind`](../fs.lm2#L2896):**

```lm2
fs\littlefs\lfs_file_rewind(input_lfs input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6305)

Источник: [lfs.h:648](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L648) · [lfs.h:652](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)


<a id="method-capi_fd0262a1d612a677"></a>
## `lfs_file_seek`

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

Изменить положение файла

Изменение позиции определяется flag offset и откуда.
Возвращает новую позицию файла или отрицательный error code в случае сбоя.

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_file_seek`](../fs.lm2#L3007):**

```lm2
fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6255)

Источник: [lfs.h:628](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L628) · [lfs.h:632](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632) · [lfs.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L628)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632)


<a id="method-capi_184f71b945ba3346"></a>
## `lfs_file_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_size ( lfs_t * lfs , lfs_file_t * file )
```

Вернуть размер файла

Аналогично lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
Возвращает размер файла или отрицательный error code в случае сбоя.

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_file_size`](../fs.lm2#L2915):**

```lm2
fs\littlefs\lfs_file_size(input_lfs input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6319)

Источник: [lfs.h:654](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L654) · [lfs.h:658](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)


<a id="method-capi_fbd86351756b9f08"></a>
## `lfs_file_sync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `int`.

```c
int lfs_file_sync ( lfs_t * lfs , lfs_file_t * file )
```

Синхронизировать файл в storage

Любые ожидающие записи записываются в storage.
Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_sync`](../fs.lm2#L2903):**

```lm2
fs\littlefs\lfs_file_sync(input_lfs input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6203)

Источник: [lfs.h:604](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L604) · [lfs.h:608](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_sync](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)


<a id="method-capi_695b3e309f358952"></a>
## `lfs_file_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |

**Тип результата LMX:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_tell ( lfs_t * lfs , lfs_file_t * file )
```

Вернуть позицию файла

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
Возвращает позицию файла или отрицательный error code в случае сбоя.

**Нативный результат:** `lfs_soff_t`.

**Форма вызова [`lfs_file_tell`](../fs.lm2#L2922):**

```lm2
fs\littlefs\lfs_file_tell(input_lfs input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6290)

Источник: [lfs.h:642](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L642) · [lfs.h:646](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)


<a id="method-capi_aaa6f67f738228e6"></a>
## `lfs_file_truncate`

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

Усекает размер файла до указанного размера

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_file_truncate`](../fs.lm2#L2990):**

```lm2
fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6273)

Источник: [lfs.h:636](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L636) · [lfs.h:639](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639) · [lfs.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L636)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_truncate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639)


<a id="method-capi_9de086690de004a7"></a>
## `lfs_file_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `file` | `@lfs_file_t` | Файловый дескриптор LittleFS и текущая позиция в файле. † |
| `buffer` | `const_void_ptr` | Исходные байты для записи либо включения в контрольную сумму. † |
| `size` | `lfs_size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_file_write ( lfs_t * lfs , lfs_file_t * file , const void * buffer , lfs_size_t size )
```

Записать данные в файл

Принимает buffer и размер, указывающие данные для записи. Фактически файл не будет обновляться в storage до тех пор, пока не будет вызвана синхронизация или закрытие.

Возвращает количество записанных byte или отрицательный error code в случае сбоя.

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_file_write`](../fs.lm2#L2975):**

```lm2
fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6237)

Источник: [lfs.h:618](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L618) · [lfs.h:624](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624) · [lfs.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L618)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_file_write](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624)


<a id="method-capi_d121f19bace7d4eb"></a>
## `lfs_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `config` | `@const_struct_lfs_config` | Настройки файловой системы и блочного устройства: обработчики чтения, записи, стирания и синхронизации, геометрия и кэши. † |

**Тип результата LMX:** `int`.

```c
int lfs_format ( lfs_t * lfs , const struct lfs_config * config )
```

Отформатируйте блочное устройство с помощью Littlefs.

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

Публичный API

**Нативный результат:** `int`.

**Форма вызова [`lfs_format`](../fs.lm2#L2792):**

```lm2
fs\littlefs\lfs_format(input_lfs input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:5980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-5980)

Источник: [lfs.c:5978](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.c#L5978) · [lfs.h:477](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L477) · [lfs.h:484](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L484) · [lfs.c:5978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.c#L5978) · [lfs.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L477)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_format](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L484)


<a id="method-capi_9cca701c6004bf99"></a>
## `lfs_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Выделенный блок памяти для освобождения. † |

```c
static inline void lfs_free ( void * p )
```

Освободить memory, используется только в том случае, если buffer не предоставлены Littlefs.

**Нативный результат:** `void`.

**Форма вызова [`lfs_free`](../fs.lm2#L3062):**

```lm2
fs\littlefs\lfs_free(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-257)

Источник: [lfs_util.h:256](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L256) · [lfs_util.h:257](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257) · [lfs_util.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L256)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_free](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257)


<a id="method-capi_bd152e8b78fa2fcd"></a>
## `lfs_frombe32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | 32-битное значение для преобразования между порядком узла и указанным little/big-endian представлением. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_frombe32 ( uint32_t a )
```

Преобразование между 32-битным прямым порядком байтов и собственным порядком

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_frombe32`](../fs.lm2#L3143):**

```lm2
fs\littlefs\lfs_frombe32(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-210)

Источник: [lfs_util.h:209](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L209) · [lfs_util.h:210](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210) · [lfs_util.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L209)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_frombe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210)


<a id="method-capi_58291d026c5bef02"></a>
## `lfs_fromle32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | 32-битное значение для преобразования между порядком узла и указанным little/big-endian представлением. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_fromle32 ( uint32_t a )
```

Преобразование между 32-битным прямым порядком байтов и собственным порядком

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_fromle32`](../fs.lm2#L3149):**

```lm2
fs\littlefs\lfs_fromle32(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-187)

Источник: [lfs_util.h:186](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L186) · [lfs_util.h:187](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187) · [lfs_util.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L186)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fromle32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187)


<a id="method-capi_44fe64437205c7fa"></a>
## `lfs_fs_gc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_gc ( lfs_t * lfs )
```

Попробуйте любую работу по уборке

Это на данный момент:
1. Вызывает mkconsistent, если он еще не согласован с 2. Сжимает метаданные > compact_thresh
3.  Заполняет allocator блоков

Хотя в будущем могут быть добавлены дополнительные работы по уборке.

Вызов этой function не является обязательным, но может позволить перенести дорогостоящую работу по очистке на менее критичный по времени путь кода.

Возвращает отрицательный error code в случае сбоя. Ничего не достичь – это не ошибка.

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_gc`](../fs.lm2#L3073):**

```lm2
fs\littlefs\lfs_fs_gc(input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6497)

Источник: [lfs.h:749](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L749) · [lfs.h:763](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_gc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)


<a id="method-capi_a00f8b023b4041c8"></a>
## `lfs_fs_grow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `block_count` | `lfs_size_t` | Новое общее число блоков файловой системы на устройстве. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_grow ( lfs_t * lfs , lfs_size_t block_count )
```

Увеличивает файловую систему до нового размера, обновляя суперблок новым количеством блоков.

Если определен LFS_SHRINKNONRELOCATING, эта function также примет block_counts меньшего размера, чем текущая конфигурация, после проверки того, что ни один из удаляемых блоков не используется.
Обратите внимание, что псевдослучайное распределение блоков в Littlefs означает, что в общем случае это вряд ли сработает.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_grow`](../fs.lm2#L2767):**

```lm2
fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6513)

Источник: [lfs.h:767](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L767) · [lfs.h:777](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777) · [lfs.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L767)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_grow](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777)


<a id="method-capi_a1e4e1d35ef5a281"></a>
## `lfs_fs_mkconsistent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_mkconsistent ( lfs_t * lfs )
```

Попытайтесь сделать файловую систему согласованной и готовой к записи.

Вызов этой function не является обязательным, согласованность будет неявно обеспечиваться при первой операции записи в файловую систему, но эта function позволяет выполнить работу раньше и без других изменений файловой системы.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_mkconsistent`](../fs.lm2#L3079):**

```lm2
fs\littlefs\lfs_fs_mkconsistent(input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6481)

Источник: [lfs.h:737](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L737) · [lfs.h:745](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_mkconsistent](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)


<a id="method-capi_2b2c64b0a60be730"></a>
## `lfs_fs_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_fs_size ( lfs_t * lfs )
```

Находит текущий размер файловой системы

Примечание. Результат — это лучшее из возможного. Если файлы имеют общую structure COW, возвращаемый размер может быть больше, чем фактический размер файловой системы.

Возвращает количество выделенных блоков или отрицательный error code в случае сбоя.

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_fs_size`](../fs.lm2#L3095):**

```lm2
fs\littlefs\lfs_fs_size(input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6451)

Источник: [lfs.h:719](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L719) · [lfs.h:725](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)


<a id="method-capi_d3841decb195e8a7"></a>
## `lfs_fs_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `fsinfo` | `@struct_lfs_fsinfo` | Принимает сведения о формате, версии и геометрии блоков файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_fs_stat ( lfs_t * lfs , struct lfs_fsinfo * fsinfo )
```

Операции файловой системы на уровне файловой системы

Найдите на диске информацию о файловой системе

Заполняет structure fsinfo на основе файловой системы, найденной на диске.
Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_stat`](../fs.lm2#L3037):**

```lm2
fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6437)

Источник: [lfs.h:711](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L711) · [lfs.h:717](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717) · [lfs.h:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L711)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717)


<a id="method-capi_d281d61542ee7c6e"></a>
## `lfs_fs_traverse`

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

Пройти через все блоки, используемые файловой системой.

Предоставленный callback будет вызываться для каждого адреса блока, который в данный момент используется файловой системой. Это можно использовать для определения того, какие блоки используются или какой объем памяти доступен.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_fs_traverse`](../fs.lm2#L2754):**

```lm2
fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6465)

Источник: [lfs.h:727](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L727) · [lfs.h:734](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734) · [lfs.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L727)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_fs_traverse](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734)


<a id="method-capi_980354c31342d150"></a>
## `lfs_getattr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `uint8_t` | Определяемый приложением идентификатор типа атрибута файла или каталога. † |
| `buffer` | `@` | Место записи байтов, прочитанных из файла или его атрибута. † |
| `size` | `lfs_size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_getattr ( lfs_t * lfs , const char * path , uint8_t type , void * buffer , lfs_size_t size )
```

Получить пользовательский атрибут

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если при чтении сохраненный атрибут меньше buffer, он будет дополнен нулями. Если сохраненный атрибут больше, он будет автоматически усечен. Если атрибут не найден, возвращается ошибка LFS_ERR_NOATTR и buffer заполняется нулями.

Возвращает размер атрибута или отрицательный error code в случае сбоя.
Обратите внимание: возвращаемый размер — это размер атрибута на диске, независимо от размера buffer. Это можно использовать для динамического выделения buffer или проверки его существования.

**Нативный результат:** `lfs_ssize_t`.

**Форма вызова [`lfs_getattr`](../fs.lm2#L2739):**

```lm2
fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6099)

Источник: [lfs.h:529](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L529) · [lfs.h:541](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541) · [lfs.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L529)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_getattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541)


<a id="method-capi_e625f27624dd60c8"></a>
## `lfs_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `size_t` | Запрошенный размер выделения памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
static inline void * lfs_malloc ( size_t size )
```

Выделить memory, используется только в том случае, если для Littlefs не предоставлены buffer.

Littlefs current не имеет требований к alignment, поскольку он выделяет только buffer на уровне byte.

**Нативный результат:** `void *`.

**Форма вызова [`lfs_malloc`](../fs.lm2#L3106):**

```lm2
fs\littlefs\lfs_malloc(input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-245)

Источник: [lfs_util.h:241](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L241) · [lfs_util.h:245](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245) · [lfs_util.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L241)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_malloc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245)


<a id="method-capi_685b4aac2078dfa0"></a>
## `lfs_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |
| `b` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_max ( uint32_t a , uint32_t b )
```

Встроенные function могут быть заменены более эффективными реализациями, специфичными для конкретной цепочки инструментов. LFS_NO_INTRINSICS возвращается к более дорогой базовой реализации C для целей отладки.

function мин/макс для unsigned 32-битных чисел

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_max`](../fs.lm2#L3202):**

```lm2
fs\littlefs\lfs_max(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-126)

Источник: [lfs_util.h:121](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L121) · [lfs_util.h:126](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126) · [lfs_util.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L121)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_max](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126)


<a id="method-capi_be348c9b5fab59dc"></a>
## `lfs_migrate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `cfg` | `@const_struct_lfs_config` | Настройки файловой системы и блочного устройства: обработчики чтения, записи, стирания и синхронизации, геометрия и кэши. † |

**Тип результата LMX:** `int`.

```c
int lfs_migrate ( lfs_t * lfs , const struct lfs_config * cfg )
```

Попытки перенести предыдущую версию Littlefs

Работает аналогично function lfs_format. Пытается смонтировать предыдущую версию Littlefs и обновить файловую систему, чтобы ее можно было смонтировать с текущей версией Littlefs.

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_migrate`](../fs.lm2#L2780):**

```lm2
fs\littlefs\lfs_migrate(input_lfs input_cfg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6529)

Источник: [lfs.h:782](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L782) · [lfs.h:793](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793) · [lfs.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L782)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_migrate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793)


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

**Форма вызова [`lfs_min`](../fs.lm2#L3208):**

```lm2
fs\littlefs\lfs_min(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-130)

Источник: [lfs_util.h:130](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_min](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)


<a id="method-capi_6236ae4923d8b151"></a>
## `lfs_mkdir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
int lfs_mkdir ( lfs_t * lfs , const char * path )
```

Создать каталог

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_mkdir`](../fs.lm2#L2649):**

```lm2
fs\littlefs\lfs_mkdir(input_lfs input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6335)

Источник: [lfs.h:664](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L664) · [lfs.h:667](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_mkdir](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)


<a id="method-capi_aced235de146b953"></a>
## `lfs_mount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `config` | `@const_struct_lfs_config` | Настройки файловой системы и блочного устройства: обработчики чтения, записи, стирания и синхронизации, геометрия и кэши. † |

**Тип результата LMX:** `int`.

```c
int lfs_mount ( lfs_t * lfs , const struct lfs_config * config )
```

Крепится немного

Требуется object Littlefs и структура конфигурации. Несколько файловых систем могут быть смонтированы одновременно с несколькими object Littlefs. И lfs, и config должны быть выделены во время монтирования. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_mount`](../fs.lm2#L2799):**

```lm2
fs\littlefs\lfs_mount(input_lfs input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6010)

Источник: [lfs.h:487](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L487) · [lfs.h:495](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495) · [lfs.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L487)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_mount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495)


<a id="method-capi_3476f2a76bf94a23"></a>
## `lfs_npw2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_npw2 ( uint32_t a )
```

Найдите наименьшую степень 2, большую или равную

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_npw2`](../fs.lm2#L3155):**

```lm2
fs\littlefs\lfs_npw2(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-144)

Источник: [lfs_util.h:143](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L143) · [lfs_util.h:144](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144) · [lfs_util.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L143)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_npw2](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144)


<a id="method-capi_809c15c037b7bbfc"></a>
## `lfs_popc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t lfs_popc ( uint32_t a )
```

Посчитайте количество двоичных единиц в

**Нативный результат:** `uint32_t`.

**Форма вызова [`lfs_popc`](../fs.lm2#L3161):**

```lm2
fs\littlefs\lfs_popc(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-170)

Источник: [lfs_util.h:169](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L169) · [lfs_util.h:170](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170) · [lfs_util.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L169)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_popc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170)


<a id="method-capi_7e16810b5cc7fb9c"></a>
## `lfs_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
int lfs_remove ( lfs_t * lfs , const char * path )
```

Удаляет файл или каталог

При удалении каталога он должен быть пустым.
Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_remove`](../fs.lm2#L2656):**

```lm2
fs\littlefs\lfs_remove(input_lfs input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6054)

Источник: [lfs.h:506](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L506) · [lfs.h:510](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_remove](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)


<a id="method-capi_605604dc0f4d5f20"></a>
## `lfs_removeattr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `uint8_t` | Определяемый приложением идентификатор типа атрибута файла или каталога. † |

**Тип результата LMX:** `int`.

```c
int lfs_removeattr ( lfs_t * lfs , const char * path , uint8_t type )
```

Удаляет пользовательский атрибут

Если атрибут не найден, ничего не происходит.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_removeattr`](../fs.lm2#L2701):**

```lm2
fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6134)

Источник: [lfs.h:557](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L557) · [lfs.h:562](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562) · [lfs.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L557)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_removeattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562)


<a id="method-capi_165f07a9105c62e7"></a>
## `lfs_rename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `oldpath` | `const_char_ptr` | Существующий путь файловой системы для переименования. † |
| `newpath` | `const_char_ptr` | Целевой путь файловой системы после переименования. † |

**Тип результата LMX:** `int`.

```c
int lfs_rename ( lfs_t * lfs , const char * oldpath , const char * newpath )
```

Переименуйте или переместите файл или каталог

Если пункт назначения существует, он должен соответствовать type источника.
Если местом назначения является каталог, он должен быть пустым.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_rename`](../fs.lm2#L2671):**

```lm2
fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6070)

Источник: [lfs.h:514](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L514) · [lfs.h:520](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520) · [lfs.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L514)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_rename](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520)


<a id="method-capi_6e6913024e7ed885"></a>
## `lfs_scmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |
| `b` | `uint32_t` | Одно из двух сравниваемых целочисленных значений. † |

**Тип результата LMX:** `int`.

```c
static inline int lfs_scmp ( uint32_t a , uint32_t b )
```

Найдите сравнение последовательностей a и b, это расстояние между a и b, игнорируя переполнение.

**Нативный результат:** `int`.

**Форма вызова [`lfs_scmp`](../fs.lm2#L3220):**

```lm2
fs\littlefs\lfs_scmp(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-182)

Источник: [lfs_util.h:180](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L180) · [lfs_util.h:182](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182) · [lfs_util.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L180)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_scmp](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182)


<a id="method-capi_9c2b2494b2cf7a90"></a>
## `lfs_setattr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `type` | `uint8_t` | Определяемый приложением идентификатор типа атрибута файла или каталога. † |
| `buffer` | `const_void_ptr` | Исходные байты для записи либо включения в контрольную сумму. † |
| `size` | `lfs_size_t` | Число передаваемых байтов либо вместимость назначения при чтении. † |

**Тип результата LMX:** `int`.

```c
int lfs_setattr ( lfs_t * lfs , const char * path , uint8_t type , const void * buffer , lfs_size_t size )
```

Установить пользовательские атрибуты

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если атрибут не найден, он будет создан неявно.

Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_setattr`](../fs.lm2#L2720):**

```lm2
fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6116)

Источник: [lfs.h:545](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L545) · [lfs.h:552](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552) · [lfs.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L545)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_setattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552)


<a id="method-capi_627816752992aa9c"></a>
## `lfs_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `info` | `@struct_lfs_info` | Принимает метаданные файла или элемента каталога: имя, вид и размер файла. † |

**Тип результата LMX:** `int`.

```c
int lfs_stat ( lfs_t * lfs , const char * path , struct lfs_info * info )
```

Найти информацию о файле или каталоге

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_stat`](../fs.lm2#L2686):**

```lm2
fs\littlefs\lfs_stat(input_lfs input_path input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6085)

Источник: [lfs.h:523](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L523) · [lfs.h:527](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527) · [lfs.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L523)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527)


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

**Форма вызова [`lfs_tobe32`](../fs.lm2#L3166):**

```lm2
fs\littlefs\lfs_tobe32(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-228)

Источник: [lfs_util.h:228](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_tobe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)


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

**Форма вызова [`lfs_tole32`](../fs.lm2#L3171):**

```lm2
fs\littlefs\lfs_tole32(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=ru#line-205)

Источник: [lfs_util.h:205](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_tole32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)


<a id="method-capi_d2935483c91c5e03"></a>
## `lfs_unmount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lfs` | `@lfs_t` | Экземпляр LittleFS и состояние смонтированной файловой системы. † |

**Тип результата LMX:** `int`.

```c
int lfs_unmount ( lfs_t * lfs )
```

Размонтирует немногоfs

Ничего не делает, кроме освобождения выделенных ресурсов.
Возвращает отрицательный error code в случае сбоя.

**Нативный результат:** `int`.

**Форма вызова [`lfs_unmount`](../fs.lm2#L3085):**

```lm2
fs\littlefs\lfs_unmount(input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lfs.c:6039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=ru#line-6039)

Источник: [lfs.h:497](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L497) · [lfs.h:501](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Flash file system (англ.)](https://en.wikipedia.org/wiki/Flash_file_system) · [Википедия: Файловая система](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: littlefs: lfs_unmount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)
