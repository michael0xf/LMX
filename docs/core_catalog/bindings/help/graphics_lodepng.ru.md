# graphics:lodepng — справка по методам

Закреплённая версия исходников: `7b2893e35891`. Лицензия: zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_26d5e7736706b048"></a>
## `lodepng_add_itext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `key` | `const_char_ptr` | Ключевое слово текстовой записи метаданных. † |
| `langtag` | `const_char_ptr` | Языковая метка международной текстовой записи. † |
| `transkey` | `const_char_ptr` | Переведённое ключевое слово международной текстовой записи. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_add_itext ( LodePNGInfo * info , const char * key , const char * langtag , const char * transkey , const char * str )
```

отодвинуть тексты 4 чанка 1 сразу

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_add_itext`](../image.lm2#L72197):**

```lm2
image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3293)

Источник: [lodepng.h:783](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783) · [lodepng.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L783)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_add_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783)


<a id="method-capi_8bb31ea405765036"></a>
## `lodepng_add_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `key` | `const_char_ptr` | Ключевое слово текстовой записи метаданных. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_add_text ( LodePNGInfo * info , const char * key , const char * str )
```

отодвинуть оба текста одновременно

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_add_text`](../image.lm2#L72178):**

```lm2
image\lodepng\lodepng_add_text(input_info input_key input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3215)

Источник: [lodepng.h:780](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780) · [lodepng.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L780)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_add_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780)


<a id="method-capi_c16e3d5f567de123"></a>
## `lodepng_can_have_alpha`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_can_have_alpha ( const LodePNGColorMode * info )
```

Проверьте, указывает ли данная информация о цвете на возможность наличия непрозрачных пикселей в изображении PNG. Возвращает true, если изображение может иметь полупрозрачные или невидимые пиксели (оно все равно будет непрозрачным, если такие пиксели не используются). Возвращает false, если изображение может иметь только непрозрачные пиксели. Более подробно, он возвращает true только в том случае, если это type цвета с альфа-каналом или палитра с непрозрачными значениями, или если "key_defined" имеет значение true.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_can_have_alpha`](../image.lm2#L72819):**

```lm2
image\lodepng\lodepng_can_have_alpha(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3079)

Источник: [lodepng.h:453](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L453) · [lodepng.h:460](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460) · [lodepng.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L460)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_can_have_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460)


<a id="method-capi_20d0bd0545563b5b"></a>
## `lodepng_chunk_ancillary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_ancillary ( const unsigned char * chunk )
```

0: это один из критических type блоков, 1: это вспомогательный блок (см. стандарт PNG).

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_ancillary`](../image.lm2#L71952):**

```lm2
image\lodepng\lodepng_chunk_ancillary(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2755)

Источник: [lodepng.h:1057](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1057) · [lodepng.h:1058](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058) · [lodepng.h:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1058)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_ancillary](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058)


<a id="method-capi_95c30cd6def3ade7"></a>
## `lodepng_chunk_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной буфер PNG, дополняемый новым блоком. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_append ( unsigned char * * out , size_t * outsize , const unsigned char * chunk )
```

Добавляет фрагмент к данным на выходе. Данный чанк уже должен иметь заголовок чанка. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_append`](../image.lm2#L72307):**

```lm2
image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2842)

Источник: [lodepng.h:1094](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1094) · [lodepng.h:1099](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099) · [lodepng.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1099)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_append](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099)


<a id="method-capi_857fc7f65c859625"></a>
## `lodepng_chunk_check_crc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_check_crc ( const unsigned char * chunk )
```

возвращает 0, если crc правильный, 1, если он неправильный (0 для OK, как обычно!)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_check_crc`](../image.lm2#L71974):**

```lm2
image\lodepng\lodepng_chunk_check_crc(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2781)

Источник: [lodepng.h:1070](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1070) · [lodepng.h:1071](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071) · [lodepng.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1071)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_check_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071)


<a id="method-capi_4e58c8b740030ae3"></a>
## `lodepng_chunk_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной буфер PNG, дополняемый новым блоком. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `length` | `size_t` | Количество байтов данных блока. † |
| `type` | `const_char_ptr` | Четырёхсимвольный идентификатор типа блока PNG. † |
| `data` | `const_uchar_ptr` | Байты данных создаваемого блока. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_create ( unsigned char * * out , size_t * outsize , size_t length , const char * type , const unsigned char * data )
```

Добавляет новый фрагмент в out. Добавляемый фрагмент задается путем отдельного указания его длины, type и данных. type представляет собой буквенную string 4. Переменная out и outsize обновляются, чтобы отразить новый перераспределенный buffer. Возвращает error code (0, если все прошло нормально)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_create`](../image.lm2#L72466):**

```lm2
image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2905)

Источник: [lodepng.h:1101](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1101) · [lodepng.h:1107](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107) · [lodepng.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_create](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107)


<a id="method-capi_19309b1e0b661c57"></a>
## `lodepng_chunk_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `@uchar`.

```c
unsigned char * lodepng_chunk_data ( unsigned char * chunk )
```

получить pointer на данные фрагмента, где входные данные указывают на заголовок фрагмента

**Нативный результат:** `unsigned char *`.

**Форма вызова [`lodepng_chunk_data`](../image.lm2#L72868):**

```lm2
image\lodepng\lodepng_chunk_data(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2773)

Источник: [lodepng.h:1066](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1066) · [lodepng.h:1067](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067) · [lodepng.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1067)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_data](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067)


<a id="method-capi_3a4f49f323c571e5"></a>
## `lodepng_chunk_data_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `const_uchar_ptr`.

```c
const unsigned char * lodepng_chunk_data_const ( const unsigned char * chunk )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`lodepng_chunk_data_const`](../image.lm2#L71931):**

```lm2
image\lodepng\lodepng_chunk_data_const(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2777)

Источник: [lodepng.h:1068](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068) · [lodepng.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1068)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_data_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068)


<a id="method-capi_856195355132512f"></a>
## `lodepng_chunk_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |
| `end` | `@uchar` | Конец буфера PNG, ограничивающий просмотр блоков. † |
| `type` | `const_char_array_5_parameter` | Четырёхсимвольный идентификатор типа блока PNG. † |

**Тип результата LMX:** `@uchar`.

```c
unsigned char * lodepng_chunk_find ( unsigned char * chunk , unsigned char * end , const char type [ 5 ] )
```

Находит первый чанк заданного type в диапазоне [chunk, end) или возвращает NULL, если не найден.

**Нативный результат:** `unsigned char *`.

**Форма вызова [`lodepng_chunk_find`](../image.lm2#L72631):**

```lm2
image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2826)

Источник: [lodepng.h:1090](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1090) · [lodepng.h:1091](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091) · [lodepng.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1091)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_find](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091)


<a id="method-capi_837546cb5e998ca2"></a>
## `lodepng_chunk_find_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |
| `end` | `const_uchar_ptr` | Конец буфера PNG, ограничивающий просмотр блоков. † |
| `type` | `const_char_array_5_parameter` | Четырёхсимвольный идентификатор типа блока PNG. † |

**Тип результата LMX:** `const_uchar_ptr`.

```c
const unsigned char * lodepng_chunk_find_const ( const unsigned char * chunk , const unsigned char * end , const char type [ 5 ] )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`lodepng_chunk_find_const`](../image.lm2#L72081):**

```lm2
image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2834)

Источник: [lodepng.h:1092](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092) · [lodepng.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1092)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_find_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092)


<a id="method-capi_b62d3d83e03e107f"></a>
## `lodepng_chunk_generate_crc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |

```c
void lodepng_chunk_generate_crc ( unsigned char * chunk )
```

генерирует правильный CRC из данных и помещает его в последние byte 4 чанка

**Нативный результат:** `void`.

**Форма вызова [`lodepng_chunk_generate_crc`](../image.lm2#L72892):**

```lm2
image\lodepng\lodepng_chunk_generate_crc(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2790)

Источник: [lodepng.h:1073](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1073) · [lodepng.h:1074](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074) · [lodepng.h:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1074)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_generate_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074)


<a id="method-capi_e2c04f972e478c6c"></a>
## `lodepng_chunk_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_chunk_length ( const unsigned char * chunk )
```

Получает длину данных фрагмента. Общая длина чанка на 12 byte больше. Для чтения должно быть не менее 4 byte. Если значение результата слишком велико, возможно, это поврежденные данные.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_chunk_length`](../image.lm2#L71981):**

```lm2
image\lodepng\lodepng_chunk_length(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2728)

Источник: [lodepng.h:1044](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1044) · [lodepng.h:1049](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049) · [lodepng.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1049)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_length](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049)


<a id="method-capi_96866e22aa5c2733"></a>
## `lodepng_chunk_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `@uchar` | Блок PNG, начинающийся с поля длины. † |
| `end` | `@uchar` | Конец буфера PNG, ограничивающий просмотр блоков. † |

**Тип результата LMX:** `@uchar`.

```c
unsigned char * lodepng_chunk_next ( unsigned char * chunk , unsigned char * end )
```

Итерация к следующим фрагментам: позволяет перебирать все фрагменты файла PNG. Ввод должен находиться в начале фрагмента (результат предыдущего вызова lodepng_chunk_next или 8-го byte файла PNG, в котором всегда есть первый фрагмент) или, альтернативно, может указывать на первый byte файла PNG (который является не фрагментом, а магическим заголовком, function затем пропустит его и вернет первый реальный фрагмент). Выводит pointer на начало следующего фрагмента или на конец файла или за его пределами, если после этого фрагмента больше нет или, возможно, если фрагмент поврежден. Запустите этот процесс с 8-го byte файла PNG. В неповрежденном файле PNG последний фрагмент должен иметь имя "IEND".

**Нативный результат:** `unsigned char *`.

**Форма вызова [`lodepng_chunk_next`](../image.lm2#L72883):**

```lm2
image\lodepng\lodepng_chunk_next(input_chunk input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2796)

Источник: [lodepng.h:1076](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1076) · [lodepng.h:1087](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087) · [lodepng.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1087)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_next](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087)


<a id="method-capi_e0aa9647e31e651e"></a>
## `lodepng_chunk_next_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |
| `end` | `const_uchar_ptr` | Конец буфера PNG, ограничивающий просмотр блоков. † |

**Тип результата LMX:** `const_uchar_ptr`.

```c
const unsigned char * lodepng_chunk_next_const ( const unsigned char * chunk , const unsigned char * end )
```

**Нативный результат:** `const unsigned char *`.

**Форма вызова [`lodepng_chunk_next_const`](../image.lm2#L71942):**

```lm2
image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2811)

Источник: [lodepng.h:1088](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088) · [lodepng.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1088)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_next_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088)


<a id="method-capi_76cbdbdd9beda4de"></a>
## `lodepng_chunk_private`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_private ( const unsigned char * chunk )
```

0: общедоступный, 1: частный (см. стандарт PNG)

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_private`](../image.lm2#L71958):**

```lm2
image\lodepng\lodepng_chunk_private(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2759)

Источник: [lodepng.h:1060](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1060) · [lodepng.h:1061](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061) · [lodepng.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1061)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_private](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061)


<a id="method-capi_2ea9e4e2560964af"></a>
## `lodepng_chunk_safetocopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_safetocopy ( const unsigned char * chunk )
```

0: копировать чанк небезопасно, 1: копировать чанк безопасно (см. стандарт PNG).

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_safetocopy`](../image.lm2#L71964):**

```lm2
image\lodepng\lodepng_chunk_safetocopy(input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2769)

Источник: [lodepng.h:1063](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1063) · [lodepng.h:1064](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064) · [lodepng.h:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1064)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_safetocopy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064)


<a id="method-capi_c2c4ffb24c61c247"></a>
## `lodepng_chunk_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `char_array_5_parameter` | Память результата для четырёхсимвольного типа блока PNG и завершающего нуля. † |
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |

```c
void lodepng_chunk_type ( char type [ 5 ] , const unsigned char * chunk )
```

помещает type byte 4 в string, завершающуюся нулем

**Нативный результат:** `void`.

**Форма вызова [`lodepng_chunk_type`](../image.lm2#L72006):**

```lm2
image\lodepng\lodepng_chunk_type(input_type input_chunk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2732)

Источник: [lodepng.h:1051](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1051) · [lodepng.h:1052](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052) · [lodepng.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1052)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052)


<a id="method-capi_ebfc725fa75d230c"></a>
## `lodepng_chunk_type_equals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `chunk` | `const_uchar_ptr` | Блок PNG, начинающийся с поля длины. † |
| `type` | `const_char_ptr` | Четырёхсимвольный идентификатор типа блока PNG. † |

**Тип результата LMX:** `uchar`.

```c
unsigned char lodepng_chunk_type_equals ( const unsigned char * chunk , const char * type )
```

проверьте, является ли type заданным type

**Нативный результат:** `unsigned char`.

**Форма вызова [`lodepng_chunk_type_equals`](../image.lm2#L72067):**

```lm2
image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2738)

Источник: [lodepng.h:1054](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1054) · [lodepng.h:1055](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055) · [lodepng.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1055)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_chunk_type_equals](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055)


<a id="method-capi_8e2df04a927711c7"></a>
## `lodepng_clear_exif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_exif ( LodePNGInfo * info )
```

используйте это, чтобы снова очистить метаданные exif после того, как вы их заполнили

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_exif`](../image.lm2#L72759):**

```lm2
image\lodepng\lodepng_clear_exif(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3351)

Источник: [lodepng.h:793](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793) · [lodepng.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793)


<a id="method-capi_d39ce62e93cd2cf2"></a>
## `lodepng_clear_icc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_icc ( LodePNGInfo * info )
```

используйте это, чтобы снова очистить профиль после его заполнения

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_icc`](../image.lm2#L72765):**

```lm2
image\lodepng\lodepng_clear_icc(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3326)

Источник: [lodepng.h:789](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789) · [lodepng.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L789)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789)


<a id="method-capi_750251b9d3ca687d"></a>
## `lodepng_clear_itext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_itext ( LodePNGInfo * info )
```

используйте это, чтобы снова очистить itexts после того, как вы их заполнили

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_itext`](../image.lm2#L72771):**

```lm2
image\lodepng\lodepng_clear_itext(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3263)

Источник: [lodepng.h:785](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785) · [lodepng.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L785)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785)


<a id="method-capi_a4bb3a5e32ae5d04"></a>
## `lodepng_clear_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_clear_text ( LodePNGInfo * info )
```

используйте это, чтобы снова очистить тексты после их заполнения

**Нативный результат:** `void`.

**Форма вызова [`lodepng_clear_text`](../image.lm2#L72777):**

```lm2
image\lodepng\lodepng_clear_text(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3219)

Источник: [lodepng.h:781](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781) · [lodepng.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L781)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781)


<a id="method-capi_fc57ef08b0f98dba"></a>
## `lodepng_color_mode_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

```c
void lodepng_color_mode_cleanup ( LodePNGColorMode * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_color_mode_cleanup`](../image.lm2#L72693):**

```lm2
image\lodepng\lodepng_color_mode_cleanup(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2979)

Источник: [lodepng.h:428](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428) · [lodepng.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L428)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428)


<a id="method-capi_18d4416629671d8e"></a>
## `lodepng_color_mode_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@LodePNGColorMode` | Целевое хранилище результата операции. † |
| `source` | `@const_LodePNGColorMode` | Исходные данные операции. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_color_mode_copy ( LodePNGColorMode * dest , const LodePNGColorMode * source )
```

return value — это error code (0 означает отсутствие ошибки)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_color_mode_copy`](../image.lm2#L72124):**

```lm2
image\lodepng\lodepng_color_mode_copy(input_dest input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2983)

Источник: [lodepng.h:429](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L429) · [lodepng.h:430](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)


<a id="method-capi_55414170957336cc"></a>
## `lodepng_color_mode_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

```c
void lodepng_color_mode_init ( LodePNGColorMode * info )
```

function инициализации, очистки и копирования для использования с этой структурой

**Нативный результат:** `void`.

**Форма вызова [`lodepng_color_mode_init`](../image.lm2#L72699):**

```lm2
image\lodepng\lodepng_color_mode_init(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2952)

Источник: [lodepng.h:426](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L426) · [lodepng.h:427](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427) · [lodepng.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L427)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427)


<a id="method-capi_e327dbdff60bc235"></a>
## `lodepng_color_mode_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `colortype` | `LodePNGColorType` | Цветовая модель PNG: например, оттенки серого, RGB, палитра или RGBA. † |
| `bitdepth` | `uint` | Число битов на цветовой отсчёт выбранной цветовой модели. † |

**Тип результата LMX:** `LodePNGColorMode`.

```c
LodePNGColorMode lodepng_color_mode_make ( LodePNGColorType colortype , unsigned bitdepth )
```

Создает временный LodePNGColorMode, который не требует очистки (без палитры).

**Нативный результат:** `LodePNGColorMode`.

**Форма вызова [`lodepng_color_mode_make`](../image.lm2#L71994):**

```lm2
image\lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2994)

Источник: [lodepng.h:431](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L431) · [lodepng.h:432](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432) · [lodepng.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_mode_make](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432)


<a id="method-capi_9d4781193cb53721"></a>
## `lodepng_color_stats_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stats` | `@LodePNGColorStats` | Статистика цветов изображения, инициализируемая или накапливаемая этой операцией. † |

```c
void lodepng_color_stats_init ( LodePNGColorStats * stats )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_color_stats_init`](../image.lm2#L72713):**

```lm2
image\lodepng\lodepng_color_stats_init(input_stats)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:4015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4015)

Источник: [lodepng.h:897](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897) · [lodepng.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L897)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_color_stats_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897)


<a id="method-capi_58558a2265a70e46"></a>
## `lodepng_compress_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGCompressSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_compress_settings_init ( LodePNGCompressSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_compress_settings_init`](../image.lm2#L72722):**

```lm2
image\lodepng\lodepng_compress_settings_init(input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2319)

Источник: [lodepng.h:375](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L375) · [lodepng.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L375)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_compress_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L375)


<a id="method-capi_e1ee1c6a5ff07ba3"></a>
## `lodepng_compute_color_stats`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stats` | `@LodePNGColorStats` | Статистика цветов изображения, инициализируемая или накапливаемая этой операцией. † |
| `image` | `const_uchar_ptr` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `mode_in` | `@const_LodePNGColorMode` | Цветовой режим исходных пикселей. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_compute_color_stats ( LodePNGColorStats * stats , const unsigned char * image , unsigned w , unsigned h , const LodePNGColorMode * mode_in )
```

Получите LodePNGColorStats изображения. Статистика уже должна быть запущена. Возвращает error code (например, сбой выделения) или 0, если все в порядке.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_compute_color_stats`](../image.lm2#L72163):**

```lm2
image\lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:4050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4050)

Источник: [lodepng.h:899](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L899) · [lodepng.h:901](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901) · [lodepng.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L901)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_compute_color_stats](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901)


<a id="method-capi_332d60c1ae3fab47"></a>
## `lodepng_convert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@uchar` | Место для результата операции. † |
| `in` | `const_uchar_ptr` | Исходные пиксели в режиме mode_in для преобразования в mode_out. † |
| `mode_out` | `@const_LodePNGColorMode` | Требуемый цветовой режим преобразованных пикселей. † |
| `mode_in` | `@const_LodePNGColorMode` | Цветовой режим исходных пикселей. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_convert ( unsigned char * out , const unsigned char * in , const LodePNGColorMode * mode_out , const LodePNGColorMode * mode_in , unsigned w , unsigned h )
```

Преобразует необработанный buffer из одного type цвета в другой type цвета на основе структур LodePNGColorMode для описания type входного и выходного цвета. См. справочное руководство в конце этого заголовочного файла, чтобы узнать, какие преобразования цветов поддерживаются. return value = error code LodePNG (0, если все прошло нормально, ошибка, если преобразование не поддерживается). Выходной buffer должен иметь размер (w * h * bpp + 7) / 8, , где bpp — это количество bit на пиксель выходного цветового type (lodepng_get_bpp). Для изображений < 8 bpp в конце не должно быть bit заполнения. Для 16-bit на цвет канала используется format с прямым порядком байтов, как это делает PNG. return value — это error code LodePNG.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_convert`](../image.lm2#L72616):**

```lm2
image\lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3882)

Источник: [lodepng.h:796](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L796) · [lodepng.h:807](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807) · [lodepng.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L807)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_convert](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807)


<a id="method-capi_4cc25f757019495a"></a>
## `lodepng_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_uchar_ptr` | Исходные байты для вычисления CRC-32. † |
| `len` | `size_t` | Количество исходных байтов для вычисления CRC-32. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_crc32 ( const unsigned char * buf , size_t len )
```

Вычислить CRC32 buffer

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_crc32`](../image.lm2#L72094):**

```lm2
image\lodepng\lodepng_crc32(input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2650)

Источник: [lodepng.h:1111](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1111) · [lodepng.h:1112](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112) · [lodepng.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1112)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_crc32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112)


<a id="method-capi_35d8146afdd8698b"></a>
## `lodepng_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `in` | `const_uchar_ptr` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode ( unsigned char * * out , unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

То же, что lodepng_decode_memory, но использует LodePNGState, чтобы разрешить пользовательские настройки и получить гораздо больше информации об изображении PNG и цветовом режиме.

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c

lodepng_state_init(&state);
/*optionally customize the state*/

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);

/*use image here*/
/*state contains extra information about the PNG such as text chunks, ...*/

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_decode`](../image.lm2#L72592):**

```lm2
image\lodepng\lodepng_decode(input_out input_w input_h input_state input_in input_insize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5532)

Источник: [lodepng.h:980](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L980) · [lodepng.h:984](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L984) · [example_decode.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L90) · [lodepng.h:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L984)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decode](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L984)


<a id="method-capi_a3f6bf3e99e19775"></a>
## `lodepng_decode24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `in` | `const_uchar_ptr` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode24 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

То же, что lodepng_decode_memory, но всегда декодирует в 24-битное необработанное изображение RGB.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_decode24`](../image.lm2#L72533):**

```lm2
image\lodepng\lodepng_decode24(input_out input_w input_h input_in input_insize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5598)

Источник: [lodepng.h:159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L159) · [lodepng.h:160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L160) · [lodepng.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decode24](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L160)


<a id="method-capi_4ef60fb082640e25"></a>
## `lodepng_decode24_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode24_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

То же, что lodepng_decode_file, но всегда декодирует в 24-битное необработанное изображение RGB.

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_decode24_file`](../image.lm2#L72483):**

```lm2
image\lodepng\lodepng_decode24_file(input_out input_w input_h input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5621)

Источник: [lodepng.h:181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L181) · [lodepng.h:185](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L185) · [lodepng.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L185)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decode24_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L185)


<a id="method-capi_caf3978dd36bb36a"></a>
## `lodepng_decode32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `in` | `const_uchar_ptr` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode32 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

То же, что lodepng_decode_memory, но всегда декодирует в 32-битное необработанное изображение RGBA.

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
unsigned width, height;
unsigned char* png = 0;
size_t pngsize;

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);

/*use image here*/

free(image);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_decode32`](../image.lm2#L72543):**

```lm2
image\lodepng\lodepng_decode32(input_out input_w input_h input_in input_insize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5594)

Источник: [lodepng.h:155](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L155) · [lodepng.h:156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L156) · [example_decode.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L64) · [lodepng.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L156)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decode32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L156)


<a id="method-capi_a957778a973168d6"></a>
## `lodepng_decode32_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode32_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

То же, что lodepng_decode_file, но всегда декодирует в 32-битное необработанное изображение RGBA.

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
void decodeOneStep(const char* filename) {
  unsigned error;
  unsigned char* image = 0;
  unsigned width, height;

  error = lodepng_decode32_file(&image, &width, &height, filename);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  /*use image here*/

  free(image);
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_decode32_file`](../image.lm2#L72492):**

```lm2
image\lodepng\lodepng_decode32_file(input_out input_w input_h input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5617)

Источник: [lodepng.h:174](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L174) · [lodepng.h:178](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L178) · [example_decode.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L44) · [lodepng.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L178)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decode32_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L178)


<a id="method-capi_0727a498dc88b698"></a>
## `lodepng_decode_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `colortype` | `LodePNGColorType` | Цветовая модель PNG: например, оттенки серого, RGB, палитра или RGBA. † |
| `bitdepth` | `uint` | Число битов на цветовой отсчёт выбранной цветовой модели. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename , LodePNGColorType colortype , unsigned bitdepth )
```

Загрузите PNG с диска из файла с заданным именем. То же, что и другие function декодирования, но вместо этого принимает на вход имя файла.

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_decode_file`](../image.lm2#L72514):**

```lm2
image\lodepng\lodepng_decode_file(input_out input_w input_h input_filename input_colortype input_bitdepth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5603)

Источник: [lodepng.h:164](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L164) · [lodepng.h:170](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L170) · [lodepng.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L170)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decode_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L170)


<a id="method-capi_61b08626f94e1fb0"></a>
## `lodepng_decode_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной parameter. pointer на buffer, который будет содержать необработанные данные пикселей. |
| `w` | `@uint` | Выходной parameter. pointer ширины пиксельных данных. |
| `h` | `@uint` | Выходной parameter. pointer высоты пиксельных данных. |
| `in` | `const_uchar_ptr` | buffer memory с файлом PNG. |
| `insize` | `size_t` | размер входного buffer. |
| `colortype` | `LodePNGColorType` | желаемый type цвета для выходного необработанного изображения. См. объяснение цветовых type PNG. |
| `bitdepth` | `uint` | желаемую разрядность выходного необработанного изображения. См. объяснение цветовых type PNG. |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_decode_memory ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize , LodePNGColorType colortype , unsigned bitdepth )
```

Преобразует данные PNG в memory в необработанные данные пикселей. После декодирования его размер на w*h*(byte на пиксель) byte больше, чем изначально. Количество byte на пиксель зависит от типа цвета и разрядности. Должен быть освобожден после использования с free(*out). Примечание. Для цветов 16 (bit на канал) используется format с прямым порядком byte, как в PNG.

**Результат:** error code LodePNG (0 означает отсутствие ошибки).

**Форма вызова [`lodepng_decode_memory`](../image.lm2#L72570):**

```lm2
image\lodepng\lodepng_decode_memory(input_out input_w input_h input_in input_insize input_colortype input_bitdepth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5577)

Источник: [lodepng.h:136](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L136) · [lodepng.h:151](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decode_memory](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L151)


<a id="method-capi_55d09ab62f1b7a04"></a>
## `lodepng_decoder_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGDecoderSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_decoder_settings_init ( LodePNGDecoderSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_decoder_settings_init`](../image.lm2#L72731):**

```lm2
image\lodepng\lodepng_decoder_settings_init(input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5626)

Источник: [lodepng.h:848](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L848) · [lodepng.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L848)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decoder_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L848)


<a id="method-capi_a68ef3d835bd314a"></a>
## `lodepng_decompress_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGDecompressSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_decompress_settings_init ( LodePNGDecompressSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_decompress_settings_init`](../image.lm2#L72740):**

```lm2
image\lodepng\lodepng_decompress_settings_init(input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2340)

Источник: [lodepng.h:342](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L342) · [lodepng.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L342)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_decompress_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L342)


<a id="method-capi_b7e11434f67873aa"></a>
## `lodepng_deflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const_uchar_ptr` | Исходные байты для сжатия. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `@const_LodePNGCompressSettings` | Параметры сжатия и необязательные пользовательские функции компрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_deflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

Сжать buffer алгоритмом deflate. См. RFC 1951. Выходной buffer необходимо освободить после использования.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_deflate`](../image.lm2#L72326):**

```lm2
image\lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2101)

Источник: [lodepng.h:1159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1159) · [lodepng.h:1160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1160) · [lodepng.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_deflate](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1160)


<a id="method-capi_ed4873d25120d1e5"></a>
## `lodepng_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `image` | `const_uchar_ptr` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGState * state )
```

Эта function выделяет выходной buffer с помощью стандартного malloc и сохраняет размер в *outsize.

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
LodePNGState state;

lodepng_state_init(&state);
/*optionally customize the state*/

error = lodepng_encode(&png, &pngsize, image, width, height, &state);
if(!error) lodepng_save_file(png, pngsize, filename);

/*if there's an error, display it*/
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

lodepng_state_cleanup(&state);
free(png);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_encode`](../image.lm2#L72445):**

```lm2
image\lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6510)

Источник: [lodepng.h:1014](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1014) · [lodepng.h:1015](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1015) · [example_encode.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L81) · [lodepng.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1015)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encode](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1015)


<a id="method-capi_0c064af48e4e2820"></a>
## `lodepng_encode24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `image` | `const_uchar_ptr` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode24 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

То же, что lodepng_encode_memory, но всегда кодирует необработанное изображение 24-bit RGB.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_encode24`](../image.lm2#L72388):**

```lm2
image\lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6881)

Источник: [lodepng.h:216](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L216) · [lodepng.h:217](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L217) · [lodepng.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encode24](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L217)


<a id="method-capi_408cd4b16bc67690"></a>
## `lodepng_encode24_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `image` | `const_uchar_ptr` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode24_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

То же, что lodepng_encode_file, но всегда кодирует необработанное изображение 24-bit RGB.

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_encode24_file`](../image.lm2#L72023):**

```lm2
image\lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6900)

Источник: [lodepng.h:240](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L240) · [lodepng.h:244](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L244) · [lodepng.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L244)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encode24_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L244)


<a id="method-capi_15df76dd4fba9072"></a>
## `lodepng_encode32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `image` | `const_uchar_ptr` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode32 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

То же, что lodepng_encode_memory, но всегда кодирует необработанное изображение 32-bit RGBA.

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
*/
void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
  unsigned char* png;
  size_t pngsize;

  unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
  if(!error) lodepng_save_file(png, pngsize, filename);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_encode32`](../image.lm2#L72398):**

```lm2
image\lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6877)

Источник: [lodepng.h:212](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L212) · [lodepng.h:213](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L213) · [example_encode.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L58) · [lodepng.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L213)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encode32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L213)


<a id="method-capi_83cc33ae18519da7"></a>
## `lodepng_encode32_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `image` | `const_uchar_ptr` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode32_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

То же, что lodepng_encode_file, но всегда кодирует необработанное изображение 32-bit RGBA.

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

**Нативный результат:** `unsigned`.

**Фрагмент исходного примера:**

```c
Encode from raw pixels to disk with a single function call
The image argument has width * height RGBA pixels or width * height * 4 bytes
*/
void encodeOneStep(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
  /*Encode the image*/
  unsigned error = lodepng_encode32_file(filename, image, width, height);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));
}

/*
Example 2
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_encode32_file`](../image.lm2#L72032):**

```lm2
image\lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6896)

Источник: [lodepng.h:233](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L233) · [lodepng.h:237](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L237) · [example_encode.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L43) · [lodepng.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L237)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encode32_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L237)


<a id="method-capi_da57b44af1e26f1d"></a>
## `lodepng_encode_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `image` | `const_uchar_ptr` | Исходные пиксели, описываемые размерами изображения и цветовым режимом. † |
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `colortype` | `LodePNGColorType` | Цветовая модель PNG: например, оттенки серого, RGB, палитра или RGBA. † |
| `bitdepth` | `uint` | Число битов на цветовой отсчёт выбранной цветовой модели. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

Преобразует необработанные данные пикселей в файл PNG на диске. То же, что и другие function кодирования, но вместо этого в качестве вывода принимает имя файла.

Примечание. При этом существующие файлы перезаписываются без предупреждения!

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_encode_file`](../image.lm2#L72054):**

```lm2
image\lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6886)

Источник: [lodepng.h:221](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L221) · [lodepng.h:229](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L229) · [lodepng.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L229)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encode_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L229)


<a id="method-capi_91bd9cc5e98c4bfb"></a>
## `lodepng_encode_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Выходной parameter. pointer на buffer, который будет содержать данные изображения PNG. |
| `outsize` | `@size_t` | Выходной parameter. pointer на размер выходного buffer в byte. |
| `image` | `const_uchar_ptr` | Необработанные данные пикселей для кодирования. Размер этого buffer должен быть |
| `w` | `uint` | ширина необработанных пиксельных данных в пикселях. |
| `h` | `uint` | высота необработанных данных пикселей в пикселях. |
| `colortype` | `LodePNGColorType` | type цвета исходного входного изображения. См. объяснение цветовых type PNG. |
| `bitdepth` | `uint` | разрядность исходного входного изображения. См. объяснение цветовых type PNG. |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_encode_memory ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

Преобразует необработанные данные пикселей в изображение PNG в memory. Тип цвета и разрядность выходного изображения PNG выбрать нельзя, они автоматически определяются типом цвета, разрядностью и содержанием входных пиксельных данных. Примечание. Для 16-bit на цвет канала необходим format с прямым порядком byte, как это делает PNG. Должен быть освобожден после использования с free(*out). w * h * (byte на пиксель), количество byte на пиксель зависит от типа цвета и битовой глубины.

**Результат:** error code LodePNG (0 означает отсутствие ошибки).

**Форма вызова [`lodepng_encode_memory`](../image.lm2#L72424):**

```lm2
image\lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6863)

Источник: [lodepng.h:192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L192) · [lodepng.h:208](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L208)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encode_memory](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L208)


<a id="method-capi_088c0b6c09bb3563"></a>
## `lodepng_encoder_settings_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `settings` | `@LodePNGEncoderSettings` | Структура настроек, инициализируемая значениями библиотеки по умолчанию. † |

```c
void lodepng_encoder_settings_init ( LodePNGEncoderSettings * settings )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_encoder_settings_init`](../image.lm2#L72749):**

```lm2
image\lodepng\lodepng_encoder_settings_init(input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6905)

Источник: [lodepng.h:943](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L943) · [lodepng.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_encoder_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L943)


<a id="method-capi_239ae9440e2ecd14"></a>
## `lodepng_error_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `uint` | Код ошибки LodePNG, для которого нужно описание. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * lodepng_error_text ( unsigned code )
```

Возвращает английское описание числового error code.

**Нативный результат:** `const char *`.

**Фрагмент исходного примера:**

```c
  unsigned error;
  unsigned char* image = 0;
  unsigned width, height;

  error = lodepng_decode32_file(&image, &width, &height, filename);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  /*use image here*/

  free(image);
}

/*
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_error_text`](../image.lm2#L72903):**

```lm2
image\lodepng\lodepng_error_text(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:6926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6926)

Источник: [lodepng.h:307](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L307) · [lodepng.h:308](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308) · [example_decode.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L45) · [lodepng.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L308)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_error_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308)


<a id="method-capi_40c443e47b01356f"></a>
## `lodepng_get_bpp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_get_bpp ( const LodePNGColorMode * info )
```

получить общее количество bit на пиксель на основе типа цвета и глубины цвета в структуре

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_get_bpp`](../image.lm2#L72825):**

```lm2
image\lodepng\lodepng_get_bpp(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3051)

Источник: [lodepng.h:439](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L439) · [lodepng.h:440](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440) · [lodepng.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L440)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_get_bpp](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440)


<a id="method-capi_37cb345e892fbf98"></a>
## `lodepng_get_channels`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_get_channels ( const LodePNGColorMode * info )
```

получить количество используемых цветовых каналов на основе типа цвета в структуре. Если используется палитра, она считается каналом 1.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_get_channels`](../image.lm2#L72832):**

```lm2
image\lodepng\lodepng_get_channels(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3055)

Источник: [lodepng.h:441](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L441) · [lodepng.h:443](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443) · [lodepng.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_get_channels](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443)


<a id="method-capi_0038fb10a1c85897"></a>
## `lodepng_get_raw_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `uint` | Ширина исходного изображения. † |
| `h` | `uint` | Высота исходного изображения. † |
| `color` | `@const_LodePNGColorMode` | Цветовой режим для расчёта размера памяти исходных пикселей. † |

**Тип результата LMX:** `size_t`.

```c
size_t lodepng_get_raw_size ( unsigned w , unsigned h , const LodePNGColorMode * color )
```

Возвращает размер в byte buffer необработанного изображения с заданной шириной, высотой и цветовым режимом.

**Нативный результат:** `size_t`.

**Форма вызова [`lodepng_get_raw_size`](../image.lm2#L72684):**

```lm2
image\lodepng\lodepng_get_raw_size(input_w input_h input_color)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3091)

Источник: [lodepng.h:461](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L461) · [lodepng.h:462](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462) · [lodepng.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L462)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_get_raw_size](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462)


<a id="method-capi_6e0d2b2b7b32df77"></a>
## `lodepng_has_palette_alpha`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_has_palette_alpha ( const LodePNGColorMode * info )
```

возвращает true только в том случае, если существует палитра и в палитре есть значение с альфа < 255. Просматривает палитру, чтобы проверить это.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_has_palette_alpha`](../image.lm2#L72839):**

```lm2
image\lodepng\lodepng_has_palette_alpha(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3071)

Источник: [lodepng.h:450](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L450) · [lodepng.h:452](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452) · [lodepng.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L452)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_has_palette_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452)


<a id="method-capi_2b3eeeea8f4cc6d0"></a>
## `lodepng_huffman_code_lengths`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lengths` | `@uint` | Выходной массив длин кодов Хаффмана для каждого символа. † |
| `frequencies` | `const_uint_ptr` | Частоты появления входных символов. † |
| `numcodes` | `size_t` | Количество символов и элементов массивов частот и длин. † |
| `maxbitlen` | `uint` | Максимально допустимая длина кода Хаффмана в битах. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_huffman_code_lengths ( unsigned * lengths , const unsigned * frequencies , size_t numcodes , unsigned maxbitlen )
```

Найдите ограниченный по длине код Хаффмана для заданных частот. Эта function присутствует в общедоступном интерфейсе только для тестов, она используется внутри lodepng_deflate.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_huffman_code_lengths`](../image.lm2#L72649):**

```lm2
image\lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-934)

Источник: [lodepng.h:1152](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1152) · [lodepng.h:1156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1156) · [lodepng.h:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1156)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_huffman_code_lengths](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1156)


<a id="method-capi_68eb03b9f9913253"></a>
## `lodepng_inflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const_uchar_ptr` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `@const_LodePNGDecompressSettings` | Параметры распаковки и необязательные пользовательские функции декомпрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_inflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

Раздуть buffer. Накачивание — это этап декомпрессии сдувания. После использования buffer должен быть освобожден.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_inflate`](../image.lm2#L72357):**

```lm2
image\lodepng\lodepng_inflate(input_out input_outsize input_in input_insize input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-1399)

Источник: [lodepng.h:1124](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1124) · [lodepng.h:1125](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1125) · [lodepng.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1125)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_inflate](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1125)


<a id="method-capi_ca76d96009c1d12e"></a>
## `lodepng_info_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_info_cleanup ( LodePNGInfo * info )
```

разрушает LodePNGInfo и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

**Нативный результат:** `void`.

**Форма вызова [`lodepng_info_cleanup`](../image.lm2#L72783):**

```lm2
image\lodepng\lodepng_info_cleanup(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3404)

Источник: [lodepng.h:774](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L774) · [lodepng.h:775](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775) · [lodepng.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L775)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_info_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775)


<a id="method-capi_bac932605d2c4710"></a>
## `lodepng_info_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@LodePNGInfo` | Целевое хранилище результата операции. † |
| `source` | `@const_LodePNGInfo` | Исходные данные операции. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_info_copy ( LodePNGInfo * dest , const LodePNGInfo * source )
```

return value — это error code (0 означает отсутствие ошибки)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_info_copy`](../image.lm2#L72242):**

```lm2
image\lodepng\lodepng_info_copy(input_dest input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3417)

Источник: [lodepng.h:776](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L776) · [lodepng.h:777](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_info_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)


<a id="method-capi_ba40e23a73f71ee1"></a>
## `lodepng_info_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |

```c
void lodepng_info_init ( LodePNGInfo * info )
```

function инициализации, очистки и копирования для использования с этой структурой

**Нативный результат:** `void`.

**Форма вызова [`lodepng_info_init`](../image.lm2#L72789):**

```lm2
image\lodepng\lodepng_info_init(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3357)

Источник: [lodepng.h:772](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L772) · [lodepng.h:773](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773) · [lodepng.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L773)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_info_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773)


<a id="method-capi_3b6e607ec23b22e4"></a>
## `lodepng_inspect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `w` | `@uint` | Ширина декодированного изображения. † |
| `h` | `@uint` | Высота декодированного изображения. † |
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `in` | `const_uchar_ptr` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_inspect ( unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

Прочтите заголовок PNG, но не сами данные. Это возвращает только ту информацию, которая находится в фрагменте IHDR PNG, например ширину, высоту и type цвета. Информация помещается в field info_png LodePNGState.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_inspect`](../image.lm2#L72669):**

```lm2
image\lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:4403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4403)

Источник: [lodepng.h:988](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L988) · [lodepng.h:993](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993) · [lodepng.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L993)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_inspect](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993)


<a id="method-capi_948828f91e37bfec"></a>
## `lodepng_inspect_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `pos` | `size_t` | Смещение в байтах до проверяемого блока во входных данных PNG. † |
| `in` | `const_uchar_ptr` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_inspect_chunk ( LodePNGState * state , size_t pos , const unsigned char * in , size_t insize )
```

Считывает один фрагмент метаданных (кроме IHDR, который обрабатывается lodepng_inspect) файла PNG и выводит прочитанное в состоянии. Возвращает error code в случае сбоя. Сначала используйте lodepng_inspect с новым состоянием, а затем, например. lodepng_chunk_find_const, чтобы найти нужный type фрагмента, и, если он не равен нулю, используйте lodepng_inspect_chunk (с chunk_pointer - start_of_file as pos). Поддерживает большинство фрагментов метаданных из стандарта PNG (gAMA, bKGD, tEXt, ...).  игнорирует неподдерживаемые, неизвестные, неметаданные или фрагменты IHDR (без ошибок). Требования: &in[pos] должен указывать на начало фрагмента, сначала необходимо использовать обычный lodepng_inspect, поскольку format большинства других фрагментов зависит от IHDR, и если есть чанк PLTE, его необходимо проверить перед tRNS или bKGD.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_inspect_chunk`](../image.lm2#L72274):**

```lm2
image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5252)

Источник: [lodepng.h:998](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L998) · [lodepng.h:1010](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010) · [lodepng.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1010)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_inspect_chunk](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010)


<a id="method-capi_30f6ba5737c95875"></a>
## `lodepng_is_alpha_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_is_alpha_type ( const LodePNGColorMode * info )
```

у него есть альфа-канал? (только цветотип 2 или 6)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_is_alpha_type`](../image.lm2#L72845):**

```lm2
image\lodepng\lodepng_is_alpha_type(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3063)

Источник: [lodepng.h:446](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L446) · [lodepng.h:447](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447) · [lodepng.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L447)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_is_alpha_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447)


<a id="method-capi_d1be6f62220fd214"></a>
## `lodepng_is_greyscale_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_is_greyscale_type ( const LodePNGColorMode * info )
```

это type оттенков серого? (только цветотип 0 или 4)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_is_greyscale_type`](../image.lm2#L72851):**

```lm2
image\lodepng\lodepng_is_greyscale_type(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3059)

Источник: [lodepng.h:444](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L444) · [lodepng.h:445](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445) · [lodepng.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L445)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_is_greyscale_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445)


<a id="method-capi_e83b982bac299758"></a>
## `lodepng_is_palette_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_is_palette_type ( const LodePNGColorMode * info )
```

у него есть палитра? (только цветотип 3)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_is_palette_type`](../image.lm2#L72857):**

```lm2
image\lodepng\lodepng_is_palette_type(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3067)

Источник: [lodepng.h:448](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L448) · [lodepng.h:449](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449) · [lodepng.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L449)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_is_palette_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449)


<a id="method-capi_849b11263f6983ce"></a>
## `lodepng_load_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | выходной parameter, содержит pointer на загруженный buffer. |
| `outsize` | `@size_t` | выходной parameter, размер выделенного выходного buffer |
| `filename` | `const_char_ptr` | путь к файлу для загрузки |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_load_file ( unsigned char * * out , size_t * outsize , const char * filename )
```

Загрузите файл с диска в buffer. function выделяет выходной buffer, и после использования его следует освободить.

**Результат:** error code (0 означает «ОК»)

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

**Фрагмент исходного примера:**

```c
unsigned char* image = 0;
unsigned width, height;
unsigned char* png = 0;
size_t pngsize;

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode32(&image, &width, &height, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);

/*use image here*/

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_load_file`](../image.lm2#L72291):**

```lm2
image\lodepng\lodepng_load_file(input_out input_outsize input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-377)

Источник: [lodepng.h:1168](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1168) · [lodepng.h:1179](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1179) · [example_decode.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L63)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_load_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1179)


<a id="method-capi_88412c455afefd04"></a>
## `lodepng_palette_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |
| `r` | `uchar` | Красная компонента записи палитры. † |
| `g` | `uchar` | Зелёная компонента записи палитры. † |
| `b` | `uchar` | Синяя компонента записи палитры. † |
| `a` | `uchar` | Альфа- компонента записи палитры. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_palette_add ( LodePNGColorMode * info , unsigned char r , unsigned char g , unsigned char b , unsigned char a )
```

добавить цвет 1 в палитру

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_palette_add`](../image.lm2#L72143):**

```lm2
image\lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3033)

Источник: [lodepng.h:435](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L435) · [lodepng.h:436](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436) · [lodepng.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L436)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_palette_add](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436)


<a id="method-capi_ac0d0dc6a5142870"></a>
## `lodepng_palette_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGColorMode` | Описание цветового режима, включая разрядность отсчётов и необязательную палитру. † |

```c
void lodepng_palette_clear ( LodePNGColorMode * info )
```

**Нативный результат:** `void`.

**Форма вызова [`lodepng_palette_clear`](../image.lm2#L72704):**

```lm2
image\lodepng\lodepng_palette_clear(input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3027)

Источник: [lodepng.h:434](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434) · [lodepng.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L434)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_palette_clear](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434)


<a id="method-capi_cb9fea4228524dbd"></a>
## `lodepng_save_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_uchar_ptr` | buffer для записи |
| `buffersize` | `size_t` | размер buffer для записи |
| `filename` | `const_char_ptr` | путь к файлу для сохранения |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_save_file ( const unsigned char * buffer , size_t buffersize , const char * filename )
```

Сохраните файл из buffer на диск. Внимание, если он существует, эта function перезаписывает файл без предупреждения!

**Результат:** error code (0 означает «ОК»)

Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

**Фрагмент исходного примера:**

```c
void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
  unsigned char* png;
  size_t pngsize;

  unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
  if(!error) lodepng_save_file(png, pngsize, filename);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_save_file`](../image.lm2#L72111):**

```lm2
image\lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-387)

Источник: [lodepng.h:1181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1181) · [lodepng.h:1192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1192) · [example_encode.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L59)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_save_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1192)


<a id="method-capi_a0534406bb2d535b"></a>
## `lodepng_set_exif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `exif` | `const_uchar_ptr` | Байты метаданных Exif для сохранения в информационной структуре PNG. † |
| `exif_size` | `uint` | Длина или размер данных, на которые ссылается `exif`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_set_exif ( LodePNGInfo * info , const unsigned char * exif , unsigned exif_size )
```

заменяет, если существует

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_set_exif`](../image.lm2#L72229):**

```lm2
image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3332)

Источник: [lodepng.h:791](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L791) · [lodepng.h:792](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792) · [lodepng.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L792)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_set_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792)


<a id="method-capi_a2bd5d6cc416f4a3"></a>
## `lodepng_set_icc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `info` | `@LodePNGInfo` | Структура метаданных PNG, дополнительные сведения которой считываются или изменяются. † |
| `name` | `const_char_ptr` | Имя встроенного цветового профиля ICC. † |
| `profile` | `const_uchar_ptr` | Байты сохраняемого цветового профиля ICC. † |
| `profile_size` | `uint` | Длина или размер данных, на которые ссылается `profile`. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_set_icc ( LodePNGInfo * info , const char * name , const unsigned char * profile , unsigned profile_size )
```

заменяет, если существует

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_set_icc`](../image.lm2#L72214):**

```lm2
image\lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3298)

Источник: [lodepng.h:787](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L787) · [lodepng.h:788](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788) · [lodepng.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L788)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_set_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788)


<a id="method-capi_6d79e94d0697cc07"></a>
## `lodepng_state_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

```c
void lodepng_state_cleanup ( LodePNGState * state )
```

разрушает LodePNGState и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
  free(png);

  /*use image here*/
  /*state contains extra information about the PNG such as text chunks, ...*/

  lodepng_state_cleanup(&state);
  free(image);
}

int main(int argc, char *argv[]) {
  const char* filename = argc > 1 ? argv[1] : "test.png";

  decodeOneStep(filename);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_state_cleanup`](../image.lm2#L72799):**

```lm2
image\lodepng\lodepng_state_cleanup(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5656)

Источник: [lodepng.h:973](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L973) · [lodepng.h:974](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974) · [example_decode.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L98)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_state_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974)


<a id="method-capi_75c730d77e3b3d6b"></a>
## `lodepng_state_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |
| `source` | `@const_LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_state_copy ( LodePNGState * dest , const LodePNGState * source )
```

return value — это error code (0 означает отсутствие ошибки)

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_state_copy`](../image.lm2#L72255):**

```lm2
image\lodepng\lodepng_state_copy(input_dest input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5661)

Источник: [lodepng.h:975](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L975) · [lodepng.h:976](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_state_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)


<a id="method-capi_30e20f4112017807"></a>
## `lodepng_state_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@LodePNGState` | Состояние кодека PNG с настройками и метаданными изображения. † |

```c
void lodepng_state_init ( LodePNGState * state )
```

function инициализации, очистки и копирования для использования с этой структурой

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
unsigned width, height;
unsigned char* png = 0;
size_t pngsize;
LodePNGState state;

lodepng_state_init(&state);
/*optionally customize the state*/

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

**Форма вызова [`lodepng_state_init`](../image.lm2#L72805):**

```lm2
image\lodepng\lodepng_state_init(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:5644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5644)

Источник: [lodepng.h:971](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L971) · [lodepng.h:972](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972) · [example_decode.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L86)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_state_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972)


<a id="method-capi_1deed667362136f4"></a>
## `lodepng_zlib_compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const_uchar_ptr` | Исходные байты для сжатия. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `@const_LodePNGCompressSettings` | Параметры сжатия и необязательные пользовательские функции компрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_zlib_compress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

Сжимает данные с помощью Zlib. Перераспределяет выходной buffer и добавляет данные. Zlib добавляет небольшой заголовок и трейлер вокруг данных выкачивания. Данные выводятся в format спецификации zlib. Либо *out должен быть NULL, а *outsize должен быть 0, либо *out должен быть допустимым buffer и *outsize его размера в byte. out должен быть освобожден пользователем после использования.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_zlib_compress`](../image.lm2#L72338):**

```lm2
image\lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2241)

Источник: [lodepng.h:1141](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1141) · [lodepng.h:1148](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1148) · [lodepng.h:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1148)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_zlib_compress](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1148)


<a id="method-capi_f23d619238289cc6"></a>
## `lodepng_zlib_decompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Место для результата операции. † |
| `outsize` | `@size_t` | Длина или размер данных, на которые ссылается `out`. † |
| `in` | `const_uchar_ptr` | Закодированные байты PNG, zlib или DEFLATE, обрабатываемые этой операцией декодирования. † |
| `insize` | `size_t` | Длина или размер данных, на которые ссылается `in`. † |
| `settings` | `@const_LodePNGDecompressSettings` | Параметры распаковки и необязательные пользовательские функции декомпрессии. † |

**Тип результата LMX:** `uint`.

```c
unsigned lodepng_zlib_decompress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

Распаковывает данные Zlib. Перераспределяет выходной buffer и добавляет данные. Данные должны соответствовать спецификации zlib. Либо *out должен быть NULL, а *outsize должен быть 0, либо *out должен быть допустимым buffer и *outsize его размера в byte. out должен быть освобожден пользователем после использования.

**Нативный результат:** `unsigned`.

**Форма вызова [`lodepng_zlib_decompress`](../image.lm2#L72369):**

```lm2
image\lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C в исходном .cpp:** [lodepng.cpp:2202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2202)

Источник: [lodepng.h:1129](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1129) · [lodepng.h:1135](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1135) · [lodepng.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_zlib_decompress](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1135)
