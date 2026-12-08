# systems:miniz — справка по методам

Закреплённая версия исходников: `3.1.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_c59c05919ff2347f"></a>
## `adler32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `adler` | `mz_ulong` | Предыдущее значение Adler-32, дополняемое указанными байтами. † |
| `ptr` | `const_uchar_ptr` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
static mz_ulong adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`adler32`](../archive.lm2#L8833):**

```lm2
archive\miniz\adler32(input_adler input_ptr input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583)

Источник: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)


<a id="method-capi_bc952607fe3b0677"></a>
## `compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `int`.

```c
static int compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Нативный результат:** `int`.

**Форма вызова [`compress`](../archive.lm2#L9844):**

```lm2
archive\miniz\compress(input_pDest input_pDest_len input_pSource input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526)

Источник: [miniz.h:526](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: compress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L526)


<a id="method-capi_a4ba37a309eadc2d"></a>
## `compress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |
| `level` | `int` | Уровень усилий сжатия: ноль сохраняет данные, большие уровни выполняют более тщательный поиск, значение по умолчанию выбирает уровень 6. † |

**Тип результата LMX:** `int`.

```c
static int compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`compress2`](../archive.lm2#L9888):**

```lm2
archive\miniz\compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530)

Источник: [miniz.h:530](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L530)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: compress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L530)


<a id="method-capi_176c324ae8a006ed"></a>
## `compressBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `mz_ulong`.

```c
static mz_ulong compressBound ( mz_ulong source_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`compressBound`](../archive.lm2#L10094):**

```lm2
archive\miniz\compressBound(input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534)

Источник: [miniz.h:534](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L534)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: compressBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L534)


<a id="method-capi_d0506acf5bd86049"></a>
## `crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `mz_ulong` | Предыдущее значение CRC-32, дополняемое указанными байтами. † |
| `ptr` | `const_uchar_ptr` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
static mz_ulong crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`crc32`](../archive.lm2#L8854):**

```lm2
archive\miniz\crc32(input_crc input_ptr input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578)

Источник: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)


<a id="method-capi_c49669106104b040"></a>
## `deflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Stream для чтения и записи. Нужно инициализировать/обновлять поля next_in, avail_in, next_out и avail_out. flush может быть MZ_NO_FLUSH, MZ_PARTIAL_FLUSH/MZ_SYNC_FLUSH, MZ_FULL_FLUSH или MZ_FINISH. |
| `flush` | `int` | Управляет продолжением, выдачей накопленных данных, сбросом истории либо завершением сжатого потока. † |

**Тип результата LMX:** `int`.

```c
static int deflate ( mz_streamp pStream , int flush )
```

**Нативный результат:** `int`.

**Форма вызова [`deflate`](../archive.lm2#L8692):**

```lm2
archive\miniz\deflate(input_pStream input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514)

Источник: [miniz.h:514](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L514) · [miniz.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L514) · [miniz.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: deflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L514)


<a id="method-capi_d3d8d8ba3bad46b9"></a>
## `deflateBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `mz_ulong`.

```c
static mz_ulong deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`deflateBound`](../archive.lm2#L8811):**

```lm2
archive\miniz\deflateBound(input_pStream input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522)

Источник: [miniz.h:522](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: deflateBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L522)


<a id="method-capi_39dd0fd99208c9a9"></a>
## `deflateEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
static int deflateEnd ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`deflateEnd`](../archive.lm2#L9971):**

```lm2
archive\miniz\deflateEnd(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518)

Источник: [miniz.h:518](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L518)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: deflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L518)


<a id="method-capi_3ee4f2b0d810cc13"></a>
## `deflateInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `level` | `int` | Должно находиться в диапазоне [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. Level 1 включает специальную compression function, оптимизированную для скорости, а не степени сжатия. Сейчас она доступна только при определённых MINIZ_USE_UNALIGNED_LOADS_AND_STORES и MINIZ_LITTLE_ENDIAN. |

**Тип результата LMX:** `int`.

```c
static int deflateInit ( mz_streamp pStream , int level )
```

Совместимость с zlib API. См. вызываемые function для документации.

**Нативный результат:** `int`.

**Форма вызова [`deflateInit`](../archive.lm2#L8740):**

```lm2
archive\miniz\deflateInit(input_pStream input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502)

Источник: [miniz.h:501](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L501) · [miniz.h:502](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L502) · [miniz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L502) · [miniz.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L359)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: deflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L502)


<a id="method-capi_4e91f329c21442f9"></a>
## `deflateInit2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `level` | `int` | Уровень усилий сжатия: ноль сохраняет данные, большие уровни выполняют более тщательный поиск, значение по умолчанию выбирает уровень 6. † |
| `method` | `int` | Метод сжатия; требуется MZ_DEFLATED. † |
| `window_bits` | `int` | 15 выбирает заголовок zlib и заключительную Adler-32; -15 выбирает чистый поток DEFLATE. † |
| `mem_level` | `int` | Совместимый параметр, проверяемый на диапазон 1–9, но далее игнорируемый данной реализацией miniz. † |
| `strategy` | `int` | Стратегия сжатия: обычная, для фильтрованных данных, только Хаффман, серии повторов либо фиксированные коды Хаффмана. † |

**Тип результата LMX:** `int`.

```c
static int deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )
```

**Нативный результат:** `int`.

**Форма вызова [`deflateInit2`](../archive.lm2#L8788):**

```lm2
archive\miniz\deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506)

Источник: [miniz.h:506](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L506)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: deflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L506)


<a id="method-capi_9d26dff42507450a"></a>
## `deflateReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
static int deflateReset ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`deflateReset`](../archive.lm2#L9976):**

```lm2
archive\miniz\deflateReset(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510)

Источник: [miniz.h:510](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L510)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: deflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L510)


<a id="method-capi_cd94906b923cea9d"></a>
## `inflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Stream для чтения и записи. Нужно инициализировать/обновлять поля next_in, avail_in, next_out и avail_out. flush может быть MZ_NO_FLUSH, MZ_SYNC_FLUSH или MZ_FINISH. Если при первом вызове flush равен MZ_FINISH, предполагается, что input buffer и output buffer вмещают весь stream для распаковки за один вызов; это немного быстрее. MZ_FINISH означает, что кроме уже находящихся в input buffer source bytes больше нет, а output buffer вмещает все оставшиеся распакованные данные. |
| `flush` | `int` | Режим распаковки; MZ_FINISH означает, что передан весь оставшийся вход и достаточно выходного места. † |

**Тип результата LMX:** `int`.

```c
static int inflate ( mz_streamp pStream , int flush )
```

**Нативный результат:** `int`.

**Форма вызова [`inflate`](../archive.lm2#L8703):**

```lm2
archive\miniz\inflate(input_pStream input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557)

Источник: [miniz.h:557](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557) · [miniz.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L557) · [miniz.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L424)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557)


<a id="method-capi_623881289b95a8ec"></a>
## `inflateEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
static int inflateEnd ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateEnd`](../archive.lm2#L9981):**

```lm2
archive\miniz\inflateEnd(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-562)

Источник: [miniz.h:562](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)


<a id="method-capi_3cf9c1a34b51209b"></a>
## `inflateInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
static int inflateInit ( mz_streamp pStream )
```

Совместимость с zlib API. См. вызываемые function для документации.

**Нативный результат:** `int`.

**Форма вызова [`inflateInit`](../archive.lm2#L9987):**

```lm2
archive\miniz\inflateInit(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-542)

Источник: [miniz.h:541](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L541) · [miniz.h:542](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)


<a id="method-capi_5b4ec32cbf080efb"></a>
## `inflateInit2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `window_bits` | `int` | 15 выбирает заголовок zlib и заключительную Adler-32; -15 выбирает чистый поток DEFLATE. † |

**Тип результата LMX:** `int`.

```c
static int inflateInit2 ( mz_streamp pStream , int window_bits )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateInit2`](../archive.lm2#L8760):**

```lm2
archive\miniz\inflateInit2(input_pStream input_window_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-547)

Источник: [miniz.h:547](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)


<a id="method-capi_c59fc88027dc901d"></a>
## `inflateReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
static int inflateReset ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateReset`](../archive.lm2#L9992):**

```lm2
archive\miniz\inflateReset(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-552)

Источник: [miniz.h:552](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)


<a id="method-capi_7687a9cdfa1ee41d"></a>
## `miniz_def_alloc_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opaque` | `@` | Место контекста аллокатора; данная стандартная реализация аллокатора его не использует. † |
| `items` | `size_t` | Число элементов запрашиваемой памяти; общий размер в байтах равен items × size. † |
| `size` | `size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
extern MINIZ_EXPORT void * miniz_def_alloc_func ( void * opaque , size_t items , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`miniz_def_alloc_func`](../archive.lm2#L8921):**

```lm2
archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

Источник: [miniz_common.h:80](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L80) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_58f211be646b16de"></a>
## `miniz_def_free_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opaque` | `@` | Место контекста аллокатора; данная стандартная реализация аллокатора его не использует. † |
| `address` | `@` | Ранее выделенный блок, освобождаемый стандартной реализацией free. † |

```c
extern MINIZ_EXPORT void miniz_def_free_func ( void * opaque , void * address )
```

**Нативный результат:** `void`.

**Форма вызова [`miniz_def_free_func`](../archive.lm2#L10210):**

```lm2
archive\miniz\miniz_def_free_func(input_opaque input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-171)

Источник: [miniz_common.h:81](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L81) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_0ffb49fc8737b301"></a>
## `miniz_def_realloc_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opaque` | `@` | Место контекста аллокатора; данная стандартная реализация аллокатора его не использует. † |
| `address` | `@` | Имеющийся блок для изменения размера либо NULL для нового выделения. † |
| `items` | `size_t` | Число элементов запрашиваемой памяти; общий размер в байтах равен items × size. † |
| `size` | `size_t` | Размер каждого выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
extern MINIZ_EXPORT void * miniz_def_realloc_func ( void * opaque , void * address , size_t items , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`miniz_def_realloc_func`](../archive.lm2#L8878):**

```lm2
archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-176)

Источник: [miniz_common.h:82](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L82) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_b8b4c65c54f7017d"></a>
## `mz_adler32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `adler` | `mz_ulong` | Предыдущее значение Adler-32, дополняемое указанными байтами. † |
| `ptr` | `const_uchar_ptr` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

mz_adler32() возвращает исходное значение adler-32, которое будет использоваться при вызове с ptr==NULL.

------------------- API в стиле zlib

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_adler32`](../archive.lm2#L8841):**

```lm2
archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-40)

Источник: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249) · [miniz.h:250](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L250)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L250)


<a id="method-capi_72023918e9f80a10"></a>
## `mz_compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

Возвращает MZ_OK в случае успеха или один из error code из mz_deflate() в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`mz_compress`](../archive.lm2#L9853):**

```lm2
archive\miniz\mz_compress(input_pDest input_pDest_len input_pSource input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-348)

Источник: [miniz.h:401](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L401) · [miniz.h:402](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L402)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_compress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L402)


<a id="method-capi_555c2ee30d704c4f"></a>
## `mz_compress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |
| `level` | `int` | Уровень усилий сжатия: ноль сохраняет данные, большие уровни выполняют более тщательный поиск, значение по умолчанию выбирает уровень 6. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_compress2`](../archive.lm2#L9897):**

```lm2
archive\miniz\mz_compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-318)

Источник: [miniz.h:403](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_compress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L403)


<a id="method-capi_f3b4f0cf04ba26ce"></a>
## `mz_compressBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_compressBound ( mz_ulong source_len )
```

mz_compressBound() возвращает (очень) консервативную верхнюю границу объема данных, которые могут быть сгенерированы при вызове mz_compress().

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_compressBound`](../archive.lm2#L10101):**

```lm2
archive\miniz\mz_compressBound(input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-353)

Источник: [miniz.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L405) · [miniz.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L406)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_compressBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L406)


<a id="method-capi_21c948acc80dbbdd"></a>
## `mz_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `mz_ulong` | Предыдущее значение CRC-32, дополняемое указанными байтами. † |
| `ptr` | `const_uchar_ptr` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

mz_crc32() возвращает исходное значение CRC-32 , которое будет использоваться при вызове с ptr==NULL.

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_crc32`](../archive.lm2#L8862):**

```lm2
archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [miniz.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-70) · [miniz.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-95)

Источник: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)


<a id="method-capi_40d79121165e2875"></a>
## `mz_deflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Stream для чтения и записи. Нужно инициализировать/обновлять поля next_in, avail_in, next_out и avail_out. flush может быть MZ_NO_FLUSH, MZ_PARTIAL_FLUSH/MZ_SYNC_FLUSH, MZ_FULL_FLUSH или MZ_FINISH. |
| `flush` | `int` | Управляет продолжением, выдачей накопленных данных, сбросом истории либо завершением сжатого потока. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflate ( mz_streamp pStream , int flush )
```

MZ_BUF_ERROR, если прогресс вперед невозможен, поскольку входной и/или output buffer пусты. (Заполните input buffer или освободите немного выходного пространства и повторите попытку.)

**Нативный результат:** `int`.

**Форма вызова [`mz_deflate`](../archive.lm2#L8713):**

```lm2
archive\miniz\mz_deflate(input_pStream input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-241)

Источник: [miniz.h:388](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L388) · [miniz.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L389) · [miniz.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_deflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L389)


<a id="method-capi_05b18431bedbddd3"></a>
## `mz_deflateBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

mz_deflateBound() возвращает (очень) консервативную верхнюю границу объема данных, которые могут быть сгенерированы функцией deflate(), при условии, что для параметра flash установлено только значение MZ_NO_FLUSH или MZ_FINISH.

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_deflateBound`](../archive.lm2#L8819):**

```lm2
archive\miniz\mz_deflateBound(input_pStream input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-311)

Источник: [miniz.h:397](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L397) · [miniz.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_deflateBound](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L398)


<a id="method-capi_fd55cfad963f3f8e"></a>
## `mz_deflateEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflateEnd ( mz_streamp pStream )
```

MZ_STREAM_ERROR, если stream фиктивный.

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateEnd`](../archive.lm2#L9998):**

```lm2
archive\miniz\mz_deflateEnd(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-299)

Источник: [miniz.h:394](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L394) · [miniz.h:395](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L395)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_deflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L395)


<a id="method-capi_8b160baf0bceddbb"></a>
## `mz_deflateInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `level` | `int` | Должно находиться в диапазоне [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. Level 1 включает специальную compression function, оптимизированную для скорости, а не степени сжатия. Сейчас она доступна только при определённых MINIZ_USE_UNALIGNED_LOADS_AND_STORES и MINIZ_LITTLE_ENDIAN. |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflateInit ( mz_streamp pStream , int level )
```

MZ_MEM_ERROR Недостаточно memory.

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateInit`](../archive.lm2#L8749):**

```lm2
archive\miniz\mz_deflateInit(input_pStream input_level)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-191)

Источник: [miniz.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L366) · [miniz.h:367](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L367) · [miniz.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L359)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_deflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L367)


<a id="method-capi_09a1b5e3c4e812f4"></a>
## `mz_deflateInit2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `level` | `int` | Уровень усилий сжатия: ноль сохраняет данные, большие уровни выполняют более тщательный поиск, значение по умолчанию выбирает уровень 6. † |
| `method` | `int` | Метод сжатия; требуется MZ_DEFLATED. † |
| `window_bits` | `int` | 15 выбирает заголовок zlib и заключительную Adler-32; -15 выбирает чистый поток DEFLATE. † |
| `mem_level` | `int` | Совместимый параметр, проверяемый на диапазон 1–9, но далее игнорируемый данной реализацией miniz. † |
| `strategy` | `int` | Стратегия сжатия: обычная, для фильтрованных данных, только Хаффман, серии повторов либо фиксированные коды Хаффмана. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )
```

mem_level должен находиться между [1, 9] (it проверено, но игнорируется miniz.c)

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateInit2`](../archive.lm2#L8799):**

```lm2
archive\miniz\mz_deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-196)

Источник: [miniz.h:373](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L373) · [miniz.h:374](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L374)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_deflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L374)


<a id="method-capi_98558f4f5728cb97"></a>
## `mz_deflateReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflateReset ( mz_streamp pStream )
```

Быстро сбрасывает компрессор без необходимости ничего перераспределять. То же, что вызов mz_deflateEnd() с последующим mz_deflateInit()/mz_deflateInit2()..

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateReset`](../archive.lm2#L10005):**

```lm2
archive\miniz\mz_deflateReset(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-232)

Источник: [miniz.h:376](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L376) · [miniz.h:377](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L377)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_deflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L377)


<a id="method-capi_4b26e7e3cf4f523a"></a>
## `mz_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код состояния miniz/zlib для преобразования в строку ошибки. † |

**Тип результата LMX:** `const_char_ptr`.

```c
MINIZ_EXPORT const char * mz_error ( int err )
```

Возвращает строковое описание указанного error code или NULL, если error code недействителен.

**Нативный результат:** `const char *`.

**Форма вызова [`mz_error`](../archive.lm2#L8431):**

```lm2
archive\miniz\mz_error(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-599)

Источник: [miniz.h:447](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L447) · [miniz.h:448](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)


<a id="method-capi_0ec4fb639fcb5067"></a>
## `mz_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Блок памяти, возвращённый функцией miniz с выделением памяти и освобождаемый настроенной операцией free. † |

```c
MINIZ_EXPORT void mz_free ( void * p )
```

mz_free() внутренне использует макрос MZ_FREE() (который по умолчанию вызывает free(), если вы не изменили макрос MZ_MALLOC) для освобождения блока, выделенного из heap.

**Нативный результат:** `void`.

**Форма вызова [`mz_free`](../archive.lm2#L10220):**

```lm2
archive\miniz\mz_free(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-161)

Источник: [miniz.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L245) · [miniz.h:246](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)


<a id="method-capi_0a7f37cc739377f8"></a>
## `mz_inflate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Stream для чтения и записи. Нужно инициализировать/обновлять поля next_in, avail_in, next_out и avail_out. flush может быть MZ_NO_FLUSH, MZ_SYNC_FLUSH или MZ_FINISH. Если при первом вызове flush равен MZ_FINISH, предполагается, что input buffer и output buffer вмещают весь stream для распаковки за один вызов; это немного быстрее. MZ_FINISH означает, что кроме уже находящихся в input buffer source bytes больше нет, а output buffer вмещает все оставшиеся распакованные данные. |
| `flush` | `int` | Режим распаковки; MZ_FINISH означает, что передан весь оставшийся вход и достаточно выходного места. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflate ( mz_streamp pStream , int flush )
```

с большим количеством входных данных или с большим количеством места в output buffer (кроме случаев использования декомпрессии однократного вызова, описанной выше).

**Нативный результат:** `int`.

**Форма вызова [`mz_inflate`](../archive.lm2#L8726):**

```lm2
archive\miniz\mz_inflate(input_pStream input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-438)

Источник: [miniz.h:435](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L435) · [miniz.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436) · [miniz.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L424)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)


<a id="method-capi_9709811cc931661c"></a>
## `mz_inflateEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateEnd ( mz_streamp pStream )
```

Деинициализирует декомпрессор.

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateEnd`](../archive.lm2#L10011):**

```lm2
archive\miniz\mz_inflateEnd(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-550)

Источник: [miniz.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L438) · [miniz.h:439](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)


<a id="method-capi_213613305d65ad73"></a>
## `mz_inflateInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit ( mz_streamp pStream )
```

Инициализирует декомпрессор.

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateInit`](../archive.lm2#L10017):**

```lm2
archive\miniz\mz_inflateInit(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-407)

Источник: [miniz.h:412](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L412) · [miniz.h:413](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)


<a id="method-capi_fbbab96256893106"></a>
## `mz_inflateInit2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `window_bits` | `int` | 15 выбирает заголовок zlib и заключительную Adler-32; -15 выбирает чистый поток DEFLATE. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit2 ( mz_streamp pStream , int window_bits )
```

window_bits должен быть MZ_DEFAULT_WINDOW_BITS (для анализа верхнего и нижнего колонтитула zlib) или -MZ_DEFAULT_WINDOW_BITS (необработанное выкачивание).

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateInit2`](../archive.lm2#L8768):**

```lm2
archive\miniz\mz_inflateInit2(input_pStream input_window_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-371)

Источник: [miniz.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L416) · [miniz.h:417](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)


<a id="method-capi_6fd6c34ea861706f"></a>
## `mz_inflateReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateReset ( mz_streamp pStream )
```

Быстро сбрасывает компрессор без необходимости ничего перераспределять. То же, что вызов mz_inflateEnd() с последующим mz_inflateInit()/mz_inflateInit2()..

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateReset`](../archive.lm2#L10024):**

```lm2
archive\miniz\mz_inflateReset(input_pStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-412)

Источник: [miniz.h:419](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L419) · [miniz.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)


<a id="method-capi_a6632eacde0ce3b4"></a>
## `mz_uncompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер сжатого входа в байтах. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

Возвращает MZ_OK в случае успеха или один из error code из mz_inflate() в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`mz_uncompress`](../archive.lm2#L9862):**

```lm2
archive\miniz\mz_uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-592)

Источник: [miniz.h:442](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L442) · [miniz.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_uncompress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L443)


<a id="method-capi_7b92bb30ed781088"></a>
## `mz_uncompress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `pSource_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pSource`. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_uncompress2`](../archive.lm2#L9913):**

```lm2
archive\miniz\mz_uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-561)

Источник: [miniz.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L444)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_uncompress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L444)


<a id="method-capi_52afddc21123888e"></a>
## `mz_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
MINIZ_EXPORT const char * mz_version ( void )
```

Возвращает string версии miniz.c.

**Нативный результат:** `const char *`.

**Форма вызова [`mz_version`](../archive.lm2#L10181):**

```lm2
archive\miniz\mz_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [miniz.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-182)

Источник: [miniz.h:351](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L351) · [miniz.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_version](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)


<a id="method-capi_a41c31a5fb0745bc"></a>
## `mz_zip_add_mem_to_archive_file_in_place`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const_void_ptr` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const_void_ptr` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Compression level (0–10; см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION и др.), объединённый побитовым OR с нулём или несколькими mz_zip_flags; либо MZ_DEFAULT_COMPRESSION. |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

TODO: Возможно, добавить возможность оставить существующий центральный каталог на месте на случай, если дополнение закроется? Затем мы могли бы обрезать файл (чтобы старый центральный каталог был в конце), если что-то пойдет не так.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_add_mem_to_archive_file_in_place`](../archive.lm2#L8495):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4525)

Источник: [miniz_zip.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L436) · [miniz_zip.h:437](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437) · [miniz_zip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L435)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_add_mem_to_archive_file_in_place](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L437)


<a id="method-capi_aa4632b7dca09c00"></a>
## `mz_zip_add_mem_to_archive_file_in_place_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const_void_ptr` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const_void_ptr` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place_v2 ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_zip_error * pErr )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_add_mem_to_archive_file_in_place_v2`](../archive.lm2#L8519):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4530)

Источник: [miniz_zip.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_add_mem_to_archive_file_in_place_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L438)


<a id="method-capi_099c57af46554ca3"></a>
## `mz_zip_clear_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_clear_last_error ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_zip_error`.

**Форма вызова [`mz_zip_clear_last_error`](../archive.lm2#L10291):**

```lm2
archive\miniz\mz_zip_clear_last_error(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4704)

Источник: [miniz_zip.h:258](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_clear_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L258)


<a id="method-capi_21edc3a5dfdb25e9"></a>
## `mz_zip_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_end ( mz_zip_archive * pZip )
```

Универсальная завершающая function — вызывает либо mz_zip_reader_end(), либо mz_zip_writer_end().

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_end`](../archive.lm2#L10231):**

```lm2
archive\miniz\mz_zip_end(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4876)

Источник: [miniz_zip.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L352) · [miniz_zip.h:353](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L353)


<a id="method-capi_606d07360d716d0f"></a>
## `mz_zip_extract_archive_file_to_heap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pSize` | `@size_t` | Получает длину возвращённых извлечённых данных в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap ( const char * pZip_filename , const char * pArchive_name , size_t * pSize , mz_uint flags )
```

Возвращает NULL в случае ошибки.

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_extract_archive_file_to_heap`](../archive.lm2#L8536):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4662)

Источник: [miniz_zip.h:443](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L443) · [miniz_zip.h:444](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_extract_archive_file_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L444)


<a id="method-capi_8e41cdb6c3e1f423"></a>
## `mz_zip_extract_archive_file_to_heap_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const_char_ptr` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pComment` | `const_char_ptr` | Необязательный точный комментарий члена архива как дополнительное условие поиска. † |
| `pSize` | `@size_t` | Получает длину возвращённых извлечённых данных в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap_v2 ( const char * pZip_filename , const char * pArchive_name , const char * pComment , size_t * pSize , mz_uint flags , mz_zip_error * pErr )
```

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_extract_archive_file_to_heap_v2`](../archive.lm2#L8470):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4623)

Источник: [miniz_zip.h:445](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_extract_archive_file_to_heap_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L445)


<a id="method-capi_ac5ab639c45b18fd"></a>
## `mz_zip_get_archive_file_start_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_uint64`.

```c
MINIZ_EXPORT mz_uint64 mz_zip_get_archive_file_start_offset ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_uint64`.

**Форма вызова [`mz_zip_get_archive_file_start_offset`](../archive.lm2#L10277):**

```lm2
archive\miniz\mz_zip_get_archive_file_start_offset(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4828)

Источник: [miniz_zip.h:248](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_archive_file_start_offset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L248)


<a id="method-capi_f720f9c2ca0bc019"></a>
## `mz_zip_get_archive_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_uint64`.

```c
MINIZ_EXPORT mz_uint64 mz_zip_get_archive_size ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_uint64`.

**Форма вызова [`mz_zip_get_archive_size`](../archive.lm2#L10282):**

```lm2
archive\miniz\mz_zip_get_archive_size(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4821)

Источник: [miniz_zip.h:247](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_archive_size](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L247)


<a id="method-capi_677316e56f9910b4"></a>
## `mz_zip_get_central_dir_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_get_central_dir_size ( mz_zip_archive * pZip )
```

Текущий максимальный поддерживаемый размер: <= MZ_UINT32_MAX.

**Нативный результат:** `size_t`.

**Форма вызова [`mz_zip_get_central_dir_size`](../archive.lm2#L10339):**

```lm2
archive\miniz\mz_zip_get_central_dir_size(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4808)

Источник: [miniz_zip.h:289](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L289) · [miniz_zip.h:290](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_central_dir_size](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L290)


<a id="method-capi_3df01b7b32766438"></a>
## `mz_zip_get_cfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `@MZ_FILE`.

```c
MINIZ_EXPORT MZ_FILE * mz_zip_get_cfile ( mz_zip_archive * pZip )
```

**Нативный результат:** `MZ_FILE *`.

**Форма вызова [`mz_zip_get_cfile`](../archive.lm2#L10329):**

```lm2
archive\miniz\mz_zip_get_cfile(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4835)

Источник: [miniz_zip.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L249)


<a id="method-capi_6df54e900dd639c6"></a>
## `mz_zip_get_error_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mz_err` | `mz_zip_error` | Код ошибки ZIP для получения текстового описания. † |

**Тип результата LMX:** `const_char_ptr`.

```c
MINIZ_EXPORT const char * mz_zip_get_error_string ( mz_zip_error mz_err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mz_zip_get_error_string`](../archive.lm2#L10141):**

```lm2
archive\miniz\mz_zip_get_error_string(input_mz_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4722)

Источник: [miniz_zip.h:260](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_error_string](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L260)


<a id="method-capi_ea8d3f33599b4797"></a>
## `mz_zip_get_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_get_last_error ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_zip_error`.

**Форма вызова [`mz_zip_get_last_error`](../archive.lm2#L10296):**

```lm2
archive\miniz\mz_zip_get_last_error(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4709)

Источник: [miniz_zip.h:259](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L259)


<a id="method-capi_c95dbd979ed5591f"></a>
## `mz_zip_get_mode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_zip_mode`.

```c
MINIZ_EXPORT mz_zip_mode mz_zip_get_mode ( mz_zip_archive * pZip )
```

------------------- Разные утилиты

**Нативный результат:** `mz_zip_mode`.

**Форма вызова [`mz_zip_get_mode`](../archive.lm2#L10311):**

```lm2
archive\miniz\mz_zip_get_mode(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4673)

Источник: [miniz_zip.c:4671](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4671) · [miniz_zip.h:241](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_mode](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L241)


<a id="method-capi_6d359dfce558031b"></a>
## `mz_zip_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_zip_type`.

```c
MINIZ_EXPORT mz_zip_type mz_zip_get_type ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_zip_type`.

**Форма вызова [`mz_zip_get_type`](../archive.lm2#L10320):**

```lm2
archive\miniz\mz_zip_get_type(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4678)

Источник: [miniz_zip.h:242](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_get_type](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L242)


<a id="method-capi_fc118c6b35ce121c"></a>
## `mz_zip_is_zip64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_is_zip64 ( mz_zip_archive * pZip )
```

Файл считается zip64, если он содержит маркер конца центрального каталога zip64 или если он содержит какие-либо field расширенной информации о файле zip64 в центральном каталоге.

Примечание. Тот факт, что архив не в формате zip64, не обязательно означает, что в нем нет дополнительного field расширенной информации Zip64, ага.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_is_zip64`](../archive.lm2#L10238):**

```lm2
archive\miniz\mz_zip_is_zip64(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4800)

Источник: [miniz_zip.c:4799](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4799) · [miniz_zip.h:285](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L285) · [miniz_zip.h:286](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L286)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_is_zip64](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L286)


<a id="method-capi_e9df8140cd0e9383"></a>
## `mz_zip_peek_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_peek_last_error ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_zip_error`.

**Форма вызова [`mz_zip_peek_last_error`](../archive.lm2#L10301):**

```lm2
archive\miniz\mz_zip_peek_last_error(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4696)

Источник: [miniz_zip.h:257](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_peek_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L257)


<a id="method-capi_cfe6ba38ba6a2fd1"></a>
## `mz_zip_read_archive_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_ofs` | `mz_uint64` | Смещение читаемых байтов внутри исходного ZIP-архива. † |
| `pBuf` | `@` | Выходной буфер для исходных байтов архива без распаковки членов. † |
| `n` | `size_t` | Максимальное число читаемых исходных байтов архива. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_read_archive_data ( mz_zip_archive * pZip , mz_uint64 file_ofs , void * pBuf , size_t n )
```

Считывает n byte необработанных архивных данных, начиная со offset файла file_ofs до pBuf.

**Нативный результат:** `size_t`.

**Форма вызова [`mz_zip_read_archive_data`](../archive.lm2#L9454):**

```lm2
archive\miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4842)

Источник: [miniz_zip.h:251](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L251) · [miniz_zip.h:252](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_read_archive_data](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L252)


<a id="method-capi_df964912ef8e0cf4"></a>
## `mz_zip_reader_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_end ( mz_zip_archive * pZip )
```

Завершает чтение архива, освобождает все выделения и закрывает входной файл архива, если использовался mz_zip_reader_init_file().

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_end`](../archive.lm2#L10245):**

```lm2
archive\miniz\mz_zip_reader_end(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1012)

Источник: [miniz_zip.h:232](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L232) · [miniz_zip.h:233](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L233)


<a id="method-capi_0a7e6b12cbd734fc"></a>
## `mz_zip_reader_extract_file_iter_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Имя выбираемого элемента внутри ZIP-архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@mz_zip_reader_extract_iter_state`.

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_file_iter_new ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Нативный результат:** `mz_zip_reader_extract_iter_state *`.

**Форма вызова [`mz_zip_reader_extract_file_iter_new`](../archive.lm2#L9171):**

```lm2
archive\miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2099)

Источник: [miniz_zip.h:313](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_file_iter_new](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L313)


<a id="method-capi_3c403419bfe8ba2d"></a>
## `mz_zip_reader_extract_file_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Имя выбираемого элемента внутри ZIP-архива. † |
| `pCallback` | `mz_file_write_func` | Функция приёмника извлечённых блоков с выходным смещением и числом байтов. † |
| `pOpaque` | `@` | Контекст вызывающей стороны, без изменений передаваемый функции приёмника при извлечении. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_callback ( mz_zip_archive * pZip , const char * pFilename , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_callback`](../archive.lm2#L9144):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1962)

Источник: [miniz_zip.h:309](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_file_to_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L309)


<a id="method-capi_274a0399d14e2618"></a>
## `mz_zip_reader_extract_file_to_cfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_filename` | `const_char_ptr` | Имя извлекаемого члена в каталоге ZIP. † |
| `pFile` | `@MZ_FILE` | Уже открытый поток C FILE, принимающий извлечённые байты члена архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_cfile ( mz_zip_archive * pZip , const char * pArchive_filename , MZ_FILE * pFile , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_cfile`](../archive.lm2#L9251):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2333)

Источник: [miniz_zip.h:325](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_file_to_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L325)


<a id="method-capi_d0ba2680377fa30b"></a>
## `mz_zip_reader_extract_file_to_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_filename` | `const_char_ptr` | Имя извлекаемого члена в каталоге ZIP. † |
| `pDst_filename` | `const_char_ptr` | Путь файловой системы, куда извлекается член архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_file ( mz_zip_archive * pZip , const char * pArchive_filename , const char * pDst_filename , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_file`](../archive.lm2#L8973):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2311)

Источник: [miniz_zip.h:321](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_file_to_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L321)


<a id="method-capi_256f055ca4bbe4ac"></a>
## `mz_zip_reader_extract_file_to_heap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Имя выбираемого элемента внутри ZIP-архива. † |
| `pSize` | `@size_t` | Получает длину возвращённых извлечённых данных в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * mz_zip_reader_extract_file_to_heap ( mz_zip_archive * pZip , const char * pFilename , size_t * pSize , mz_uint flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_reader_extract_file_to_heap`](../archive.lm2#L9340):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1750)

Источник: [miniz_zip.h:305](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_file_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L305)


<a id="method-capi_d66a0a92147ec435"></a>
## `mz_zip_reader_extract_file_to_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Имя выбираемого элемента внутри ZIP-архива. † |
| `pBuf` | `@` | Память назначения для извлечённых байтов члена архива. † |
| `buf_size` | `size_t` | Вместимость памяти назначения при извлечении члена архива в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_mem`](../archive.lm2#L9302):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1709)

Источник: [miniz_zip.h:299](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_file_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L299)


<a id="method-capi_8bfd2ca7927e2929"></a>
## `mz_zip_reader_extract_file_to_mem_no_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Имя выбираемого элемента внутри ZIP-архива. † |
| `pBuf` | `@` | Память назначения для извлечённых байтов члена архива. † |
| `buf_size` | `size_t` | Вместимость памяти назначения при извлечении члена архива в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |
| `pUser_read_buf` | `@` | Рабочий буфер вызывающей стороны для чтения сжатых блоков архива при извлечении. † |
| `user_read_buf_size` | `size_t` | Вместимость пользовательского буфера чтения сжатых данных в байтах. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem_no_alloc ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_mem_no_alloc`](../archive.lm2#L9324):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1696)

Источник: [miniz_zip.h:295](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_file_to_mem_no_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L295)


<a id="method-capi_1e1886203588749f"></a>
## `mz_zip_reader_extract_iter_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pState` | `@mz_zip_reader_extract_iter_state` | Состояние пошагового извлечения с позицией в члене архива, состоянием распаковки и накопленными буферами. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_iter_free ( mz_zip_reader_extract_iter_state * pState )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_iter_free`](../archive.lm2#L10358):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_free(input_pState)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2228)

Источник: [miniz_zip.h:315](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_iter_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L315)


<a id="method-capi_787cc5e02ce1c355"></a>
## `mz_zip_reader_extract_iter_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@mz_zip_reader_extract_iter_state`.

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_iter_new ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )
```

Итерационное извлечение файла

**Нативный результат:** `mz_zip_reader_extract_iter_state *`.

**Форма вызова [`mz_zip_reader_extract_iter_new`](../archive.lm2#L9520):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1971)

Источник: [miniz_zip.h:311](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L311) · [miniz_zip.h:312](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_iter_new](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L312)


<a id="method-capi_0ea483ef97211220"></a>
## `mz_zip_reader_extract_iter_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pState` | `@mz_zip_reader_extract_iter_state` | Состояние пошагового извлечения с позицией в члене архива, состоянием распаковки и накопленными буферами. † |
| `pvBuf` | `@` | Выходной буфер следующей порции извлечённых данных члена архива. † |
| `buf_size` | `size_t` | Максимальное число извлечённых байтов, возвращаемых этим вызовом. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_reader_extract_iter_read ( mz_zip_reader_extract_iter_state * pState , void * pvBuf , size_t buf_size )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mz_zip_reader_extract_iter_read`](../archive.lm2#L9749):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2111)

Источник: [miniz_zip.h:314](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_iter_read](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L314)


<a id="method-capi_a70757ed9760c2f4"></a>
## `mz_zip_reader_extract_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pCallback` | `mz_file_write_func` | Функция приёмника извлечённых блоков с выходным смещением и числом байтов. † |
| `pOpaque` | `@` | Контекст вызывающей стороны, без изменений передаваемый функции приёмника при извлечении. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_callback ( mz_zip_archive * pZip , mz_uint file_index , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

Извлекает архивный файл, используя callback для вывода данных файла.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_callback`](../archive.lm2#L9490):**

```lm2
archive\miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1762)

Источник: [miniz_zip.h:307](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L307) · [miniz_zip.h:308](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_to_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L308)


<a id="method-capi_c50dc4a3c9cd1dc9"></a>
## `mz_zip_reader_extract_to_cfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `File` | `@MZ_FILE` | Уже открытый поток C FILE, принимающий извлечённые байты члена архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_cfile ( mz_zip_archive * pZip , mz_uint file_index , MZ_FILE * File , mz_uint flags )
```

Извлекает архивный файл, начиная с текущей позиции в целевом stream FILE.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_cfile`](../archive.lm2#L9537):**

```lm2
archive\miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2320)

Источник: [miniz_zip.h:323](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L323) · [miniz_zip.h:324](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_to_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L324)


<a id="method-capi_1ef9142980cb1ef6"></a>
## `mz_zip_reader_extract_to_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pDst_filename` | `const_char_ptr` | Путь файловой системы, куда извлекается член архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_file ( mz_zip_archive * pZip , mz_uint file_index , const char * pDst_filename , mz_uint flags )
```

Эта function извлекает только файлы, а не record каталога архива.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_file`](../archive.lm2#L9471):**

```lm2
archive\miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2277)

Источник: [miniz_zip.h:319](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L319) · [miniz_zip.h:320](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_to_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L320)


<a id="method-capi_b6d82fc62d83f0ad"></a>
## `mz_zip_reader_extract_to_heap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pSize` | `@size_t` | Получает длину возвращённых извлечённых данных в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * mz_zip_reader_extract_to_heap ( mz_zip_archive * pZip , mz_uint file_index , size_t * pSize , mz_uint flags )
```

Возвращает NULL и устанавливает последнюю ошибку в случае сбоя.

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_reader_extract_to_heap`](../archive.lm2#L9629):**

```lm2
archive\miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1714)

Источник: [miniz_zip.h:303](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L303) · [miniz_zip.h:304](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L304)


<a id="method-capi_5f7cff571d993140"></a>
## `mz_zip_reader_extract_to_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pBuf` | `@` | Память назначения для извлечённых байтов члена архива. † |
| `buf_size` | `size_t` | Вместимость памяти назначения при извлечении члена архива в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags )
```

Извлекает архивный файл в buffer memory.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_mem`](../archive.lm2#L9556):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1704)

Источник: [miniz_zip.h:297](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L297) · [miniz_zip.h:298](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L298)


<a id="method-capi_4557f8f117573eef"></a>
## `mz_zip_reader_extract_to_mem_no_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pBuf` | `@` | Память назначения для извлечённых байтов члена архива. † |
| `buf_size` | `size_t` | Вместимость памяти назначения при извлечении члена архива в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |
| `pUser_read_buf` | `@` | Рабочий буфер вызывающей стороны для чтения сжатых блоков архива при извлечении. † |
| `user_read_buf_size` | `size_t` | Вместимость пользовательского буфера чтения сжатых данных в байтах. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem_no_alloc ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )
```

В stack должно быть как минимум достаточно места для хранения состояния инфлятора (~34 КБ или около того).

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_mem_no_alloc`](../archive.lm2#L9579):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1691)

Источник: [miniz_zip.h:293](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L293) · [miniz_zip.h:294](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_extract_to_mem_no_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L294)


<a id="method-capi_4eb6730c2964e017"></a>
## `mz_zip_reader_file_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pStat` | `@mz_zip_archive_file_stat` | Выходная запись с размерами, CRC, методом, именем, временем и метаданными центрального каталога члена архива. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_file_stat ( mz_zip_archive * pZip , mz_uint file_index , mz_zip_archive_file_stat * pStat )
```

Возвращает подробную информацию о записи архивного файла.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_file_stat`](../archive.lm2#L9612):**

```lm2
archive\miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4871)

Источник: [miniz_zip.h:281](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L281) · [miniz_zip.h:282](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_file_stat](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L282)


<a id="method-capi_50d8d4d64180a519"></a>
## `mz_zip_reader_get_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pFilename` | `@char` | Место для получаемого имени элемента ZIP-архива. † |
| `filename_buf_size` | `mz_uint` | Вместимость выходного буфера имени члена архива в байтах. † |

**Тип результата LMX:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_filename ( mz_zip_archive * pZip , mz_uint file_index , char * pFilename , mz_uint filename_buf_size )
```

Возвращает количество byte, записанных в pFilename, или, если filename_buf_size равно 0, эта function возвращает количество byte, необходимое для полного сохранения имени файла.

**Нативный результат:** `mz_uint`.

**Форма вызова [`mz_zip_reader_get_filename`](../archive.lm2#L9597):**

```lm2
archive\miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4850)

Источник: [miniz_zip.h:272](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L272) · [miniz_zip.h:273](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_get_filename](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L273)


<a id="method-capi_e7b8bf4625e1259b"></a>
## `mz_zip_reader_get_num_files`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_num_files ( mz_zip_archive * pZip )
```

Возвращает общее количество файлов в архиве.

**Нативный результат:** `mz_uint`.

**Форма вызова [`mz_zip_reader_get_num_files`](../archive.lm2#L10268):**

```lm2
archive\miniz\mz_zip_reader_get_num_files(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4816)

Источник: [miniz_zip.h:244](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L244) · [miniz_zip.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_get_num_files](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L245)


<a id="method-capi_e4c7bf92a2047e04"></a>
## `mz_zip_reader_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `size` | `mz_uint64` | Общий размер читаемого или проверяемого ZIP-архива в байтах. † |
| `flags` | `mz_uint` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init ( mz_zip_archive * pZip , mz_uint64 size , mz_uint flags )
```

Эти function читают и проверяют центральный каталог архива.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init`](../archive.lm2#L9437):**

```lm2
archive\miniz\mz_zip_reader_init(input_pZip input_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1016)

Источник: [miniz_zip.h:214](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L214) · [miniz_zip.h:215](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L215)


<a id="method-capi_7636df47a151009c"></a>
## `mz_zip_reader_init_cfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFile` | `@MZ_FILE` | Уже открытый C FILE с архивом от текущей позиции; завершение чтения архива не закрывает этот FILE. † |
| `archive_size` | `mz_uint64` | Размер архива в байтах; ноль выбирает доступную длину файла. † |
| `flags` | `mz_uint` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint64 archive_size , mz_uint flags )
```

FILE не будет закрыт при вызове mz_zip_reader_end().

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_cfile`](../archive.lm2#L9673):**

```lm2
archive\miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1151)

Источник: [miniz_zip.h:228](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L228) · [miniz_zip.h:229](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_init_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L229)


<a id="method-capi_3d02419a21deb369"></a>
## `mz_zip_reader_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint32` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint32 flags )
```

actual_archive_size — это истинный общий размер архива, который может быть меньше фактического размера файла на диске. Если ноль, весь файл рассматривается как архив.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_file`](../archive.lm2#L9187):**

```lm2
archive\miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1092)

Источник: [miniz_zip.h:222](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L222) · [miniz_zip.h:223](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_init_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L223)


<a id="method-capi_0fa82d35d7c05e01"></a>
## `mz_zip_reader_init_file_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |
| `file_start_ofs` | `mz_uint64` | Смещение в байтах начала ZIP-архива в файле. † |
| `archive_size` | `mz_uint64` | Размер архива в байтах; ноль выбирает доступную длину файла. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags , mz_uint64 file_start_ofs , mz_uint64 archive_size )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_file_v2`](../archive.lm2#L9235):**

```lm2
archive\miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1097)

Источник: [miniz_zip.h:224](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_init_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L224)


<a id="method-capi_292fc6aa020da570"></a>
## `mz_zip_reader_init_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pMem` | `const_void_ptr` | Входная память с полным ZIP-архивом. † |
| `size` | `size_t` | Общий размер читаемого или проверяемого ZIP-архива в байтах. † |
| `flags` | `mz_uint` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_mem ( mz_zip_archive * pZip , const void * pMem , size_t size , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_mem`](../archive.lm2#L9356):**

```lm2
archive\miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1044)

Источник: [miniz_zip.h:217](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_init_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L217)


<a id="method-capi_32cb31bb1efc3d54"></a>
## `mz_zip_reader_is_file_a_directory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_a_directory ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE, если запись архивного файла является записью каталога.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_is_file_a_directory`](../archive.lm2#L9369):**

```lm2
archive\miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1250)

Источник: [miniz_zip.h:262](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L262) · [miniz_zip.h:263](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_is_file_a_directory](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L263)


<a id="method-capi_68da552852528ac2"></a>
## `mz_zip_reader_is_file_encrypted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_encrypted ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE, если файл зашифрован/надежно зашифрован.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_is_file_encrypted`](../archive.lm2#L9376):**

```lm2
archive\miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1200)

Источник: [miniz_zip.h:265](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L265) · [miniz_zip.h:266](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_is_file_encrypted](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L266)


<a id="method-capi_cb8be476965a67ec"></a>
## `mz_zip_reader_is_file_supported`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_supported ( mz_zip_archive * pZip , mz_uint file_index )
```

MZ_TRUE, если method сжатия поддерживается, файл не зашифрован и не является сжатым файлом исправления.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_is_file_supported`](../archive.lm2#L9384):**

```lm2
archive\miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1214)

Источник: [miniz_zip.h:268](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L268) · [miniz_zip.h:269](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_is_file_supported](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L269)


<a id="method-capi_84c7483c28731ef1"></a>
## `mz_zip_reader_locate_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pName` | `const_char_ptr` | Имя члена архива для поиска в центральном каталоге. † |
| `pComment` | `const_char_ptr` | Необязательный точный комментарий члена архива как дополнительное условие поиска. † |
| `flags` | `mz_uint` | Флаги поиска, задающие учёт регистра и игнорирование составляющих пути. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_zip_reader_locate_file ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags )
```

Возвращает -1, если файл не найден.

**Нативный результат:** `int`.

**Форма вызова [`mz_zip_reader_locate_file`](../archive.lm2#L8989):**

```lm2
archive\miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1470)

Источник: [miniz_zip.h:277](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L277) · [miniz_zip.h:278](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_locate_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L278)


<a id="method-capi_f4f78a04726e62a3"></a>
## `mz_zip_reader_locate_file_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pName` | `const_char_ptr` | Имя члена архива для поиска в центральном каталоге. † |
| `pComment` | `const_char_ptr` | Необязательный точный комментарий члена архива как дополнительное условие поиска. † |
| `flags` | `mz_uint` | Флаги поиска, задающие учёт регистра и игнорирование составляющих пути. † |
| `file_index` | `@mz_uint32` | Получает индекс найденного члена архива в центральном каталоге. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_locate_file_v2 ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags , mz_uint32 * file_index )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_locate_file_v2`](../archive.lm2#L9007):**

```lm2
archive\miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1479)

Источник: [miniz_zip.h:279](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_reader_locate_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L279)


<a id="method-capi_77f6932b6bb735b5"></a>
## `mz_zip_set_last_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `err_num` | `mz_zip_error` | Код ошибки, записываемый как последнее состояние ошибки архива. † |

**Тип результата LMX:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_set_last_error ( mz_zip_archive * pZip , mz_zip_error err_num )
```

Обратите внимание, что функция m_last_error не является thread-safe.

**Нативный результат:** `mz_zip_error`.

**Форма вызова [`mz_zip_set_last_error`](../archive.lm2#L9642):**

```lm2
archive\miniz\mz_zip_set_last_error(input_pZip input_err_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4683)

Источник: [miniz_zip.h:255](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L255) · [miniz_zip.h:256](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_set_last_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L256)


<a id="method-capi_f8fbc6c1d3c1e544"></a>
## `mz_zip_validate_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `flags` | `mz_uint` | Настройки проверки, включая проверку только заголовков и согласованности поиска членов архива. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_archive ( mz_zip_archive * pZip , mz_uint flags )
```

Проверяет весь архив, вызывая mz_zip_validate_file() для каждого файла.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_archive`](../archive.lm2#L9396):**

```lm2
archive\miniz\mz_zip_validate_archive(input_pZip input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2566)

Источник: [miniz_zip.h:343](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L343) · [miniz_zip.h:344](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_validate_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L344)


<a id="method-capi_40fd7c8600304036"></a>
## `mz_zip_validate_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `flags` | `mz_uint` | Настройки проверки, включая проверку только заголовков и согласованности поиска членов архива. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )
```

Он также проверяет, что каждый файл может быть успешно распакован, если не указан MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_file`](../archive.lm2#L9506):**

```lm2
archive\miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2351)

Источник: [miniz_zip.h:340](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L340) · [miniz_zip.h:341](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_validate_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L341)


<a id="method-capi_2b04a0b726419578"></a>
## `mz_zip_validate_file_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFilename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint` | Настройки проверки, включая проверку только заголовков и согласованности поиска членов архива. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file_archive ( const char * pFilename , mz_uint flags , mz_zip_error * pErr )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_file_archive`](../archive.lm2#L8550):**

```lm2
archive\miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2658)

Источник: [miniz_zip.h:349](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_validate_file_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L349)


<a id="method-capi_6149d9992cf253b7"></a>
## `mz_zip_validate_mem_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMem` | `const_void_ptr` | Входная память с полным ZIP-архивом. † |
| `size` | `size_t` | Общий размер читаемого или проверяемого ZIP-архива в байтах. † |
| `flags` | `mz_uint` | Настройки проверки, включая проверку только заголовков и согласованности поиска членов архива. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_mem_archive ( const void * pMem , size_t size , mz_uint flags , mz_zip_error * pErr )
```

Разные утилиты/помощники, действительны для чтения или записи ZIP.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_mem_archive`](../archive.lm2#L8627):**

```lm2
archive\miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2616)

Источник: [miniz_zip.h:346](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L346) · [miniz_zip.h:347](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_validate_mem_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L347)


<a id="method-capi_4b395dcb01a81447"></a>
## `mz_zip_writer_add_cfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pSrc_file` | `@MZ_FILE` | Открытый поток C FILE, поставляющий входные байты члена архива от текущей позиции. † |
| `max_size` | `mz_uint64` | Верхний предел числа байтов данных члена архива, читаемых из источника. † |
| `pFile_time` | `@const_MZ_TIME_T` | Необязательное время изменения, записываемое для нового члена архива. † |
| `pComment` | `const_void_ptr` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `user_extra_data_local` | `const_char_ptr` | Дополнительные байты вызывающей стороны для локального заголовка члена архива. † |
| `user_extra_data_local_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_local`. † |
| `user_extra_data_central` | `const_char_ptr` | Дополнительные байты вызывающей стороны для заголовка члена архива в центральном каталоге. † |
| `user_extra_data_central_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_central`. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_cfile ( mz_zip_archive * pZip , const char * pArchive_name , MZ_FILE * pSrc_file , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

Аналогично mz_zip_writer_add_file(), за исключением того, что данные файла считываются из указанного stream FILE.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_cfile`](../archive.lm2#L9284):**

```lm2
archive\miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:3925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3925)

Источник: [miniz_zip.h:408](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L408) · [miniz_zip.h:409](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_add_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L409)


<a id="method-capi_9c7988bc4af24edd"></a>
## `mz_zip_writer_add_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pSrc_filename` | `const_char_ptr` | Путь исходного файла файловой системы, содержимое которого добавляется как член архива. † |
| `pComment` | `const_void_ptr` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Compression level (0–10; см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION и др.), объединённый побитовым OR с нулём или несколькими mz_zip_flags; либо MZ_DEFAULT_COMPRESSION. |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_file ( mz_zip_archive * pZip , const char * pArchive_name , const char * pSrc_filename , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_file`](../archive.lm2#L8957):**

```lm2
archive\miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3932)

Источник: [miniz_zip.h:405](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L405) · [miniz_zip.h:406](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406) · [miniz_zip.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L405)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_add_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L406)


<a id="method-capi_f8f87816cfd0bfa6"></a>
## `mz_zip_writer_add_from_zip_reader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pSource_zip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `src_file_index` | `mz_uint` | Индекс члена исходного архива, копируемого вместе со сжатыми данными и метаданными. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_from_zip_reader ( mz_zip_archive * pZip , mz_zip_archive * pSource_zip , mz_uint src_file_index )
```

Эта function полностью клонирует сжатые данные исходного файла (без повторного сжатия), а также его полное имя файла, дополнительные данные (она может добавлять или изменять field дополнительных данных локального заголовка zip64) и необязательный descriptor, следующий за сжатыми данными.

TODO: Эта функция теперь чертовски сложна из-за zip64, разделить ее?

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_from_zip_reader`](../archive.lm2#L9690):**

```lm2
archive\miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4044)

Источник: [miniz_zip.c:4043](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L4043) · [miniz_zip.h:415](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L415) · [miniz_zip.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L416)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_add_from_zip_reader](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L416)


<a id="method-capi_ad54bcfb5a8e1925"></a>
## `mz_zip_writer_add_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const_void_ptr` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `level_and_flags` | `mz_uint` | Compression level (0–10; см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION и др.), объединённый побитовым OR с нулём или несколькими mz_zip_flags; либо MZ_DEFAULT_COMPRESSION. |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , mz_uint level_and_flags )
```

level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

TODO: pArchive_name  — это ужасное имя!

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_mem`](../archive.lm2#L9091):**

```lm2
archive\miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:3081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3081)

Источник: [miniz_zip.c:3080](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.c#L3080) · [miniz_zip.h:385](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L385) · [miniz_zip.h:386](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L386) · [miniz_zip.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L385)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_add_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L386)


<a id="method-capi_ef1b429c0f61b7f1"></a>
## `mz_zip_writer_add_mem_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const_void_ptr` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const_void_ptr` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `uncomp_size` | `mz_uint64` | Исходная несжатая длина в байтах, используемая при передаче уже сжатого входа. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 исходных несжатых байтов при передаче уже сжатого входа. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 )
```

uncomp_size/uncomp_crc32 ar используется только в том случае, если указан flag MZ_ZIP_FLAG_COMPRESSED_DATA.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_mem_ex`](../archive.lm2#L9034):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:3260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3260)

Источник: [miniz_zip.h:389](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L389) · [miniz_zip.h:390](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_add_mem_ex](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L390)


<a id="method-capi_c56c3269c554a3e3"></a>
## `mz_zip_writer_add_mem_ex_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const_void_ptr` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const_void_ptr` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `uncomp_size` | `mz_uint64` | Исходная несжатая длина в байтах, используемая при передаче уже сжатого входа. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 исходных несжатых байтов при передаче уже сжатого входа. † |
| `last_modified` | `@MZ_TIME_T` | Необязательное время изменения члена архива, создаваемого из памяти. † |
| `user_extra_data_local` | `const_char_ptr` | Дополнительные байты вызывающей стороны для локального заголовка члена архива. † |
| `user_extra_data_local_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_local`. † |
| `user_extra_data_central` | `const_char_ptr` | Дополнительные байты вызывающей стороны для заголовка члена архива в центральном каталоге. † |
| `user_extra_data_central_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_central`. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex_v2 ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 , MZ_TIME_T * last_modified , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_mem_ex_v2`](../archive.lm2#L9070):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3266)

Источник: [miniz_zip.h:393](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_add_mem_ex_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L393)


<a id="method-capi_dc9aa06dd54011f6"></a>
## `mz_zip_writer_add_read_buf_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const_char_ptr` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `read_callback` | `mz_file_read_func` | Функция источника, читающая байты члена архива с запрошенного смещения в указанный буфер. † |
| `callback_opaque` | `@` | Контекст вызывающей стороны для функции чтения члена архива. † |
| `max_size` | `mz_uint64` | Верхний предел числа байтов данных члена архива, читаемых из источника. † |
| `pFile_time` | `@const_MZ_TIME_T` | Необязательное время изменения, записываемое для нового члена архива. † |
| `pComment` | `const_void_ptr` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `user_extra_data_local` | `const_char_ptr` | Дополнительные байты вызывающей стороны для локального заголовка члена архива. † |
| `user_extra_data_local_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_local`. † |
| `user_extra_data_central` | `const_char_ptr` | Дополнительные байты вызывающей стороны для заголовка члена архива в центральном каталоге. † |
| `user_extra_data_central_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_central`. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_read_buf_callback ( mz_zip_archive * pZip , const char * pArchive_name , mz_file_read_func read_callback , void * callback_opaque , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

Данные файла передаются через callback чтения. Пользователь mz_zip_writer_add_(c)file для непосредственного добавления файла.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_read_buf_callback`](../archive.lm2#L9126):**

```lm2
archive\miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3552)

Источник: [miniz_zip.h:398](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L398) · [miniz_zip.h:399](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_add_read_buf_callback](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L399)


<a id="method-capi_20b479f72a9b9e72"></a>
## `mz_zip_writer_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_end ( mz_zip_archive * pZip )
```

Обратите внимание, что для того, чтобы архив был действительным, он *должен* быть финализирован перед завершением (эта function не сделает это за вас).

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_end`](../archive.lm2#L10252):**

```lm2
archive\miniz\mz_zip_writer_end(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4519)

Источник: [miniz_zip.h:428](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L428) · [miniz_zip.h:429](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_end](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L429)


<a id="method-capi_70e24b1555acbb44"></a>
## `mz_zip_writer_finalize_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_archive ( mz_zip_archive * pZip )
```

Архив должен быть финализирован вручную путем вызова этой function, чтобы он был действительным.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_finalize_archive`](../archive.lm2#L10258):**

```lm2
archive\miniz\mz_zip_writer_finalize_archive(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4406)

Источник: [miniz_zip.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L420) · [miniz_zip.h:421](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_finalize_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L421)


<a id="method-capi_9aa063607a9573ca"></a>
## `mz_zip_writer_finalize_heap_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `ppBuf` | `@@` | Получает выделенный блок памяти с завершённым ZIP-архивом. † |
| `pSize` | `@size_t` | Получает размер завершённого архива в байтах. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_heap_archive ( mz_zip_archive * pZip , void * * ppBuf , size_t * pSize )
```

Блок heap будет выделен с использованием callback alloc/realloc mz_zip_archive.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_finalize_heap_archive`](../archive.lm2#L9705):**

```lm2
archive\miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4494)

Источник: [miniz_zip.h:424](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L424) · [miniz_zip.h:425](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_finalize_heap_archive](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L425)


<a id="method-capi_5d3c30f1d34ec896"></a>
## `mz_zip_writer_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `existing_size` | `mz_uint64` | Начальная длина в байтах, уже существующая перед записью новых записей ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init ( mz_zip_archive * pZip , mz_uint64 existing_size )
```

Вывод является потоковым, т. е. file_ofs в mz_file_write_func всегда увеличивается только на n.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init`](../archive.lm2#L9409):**

```lm2
archive\miniz\mz_zip_writer_init(input_pZip input_existing_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2859)

Источник: [miniz_zip.h:361](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L361) · [miniz_zip.h:362](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L362)


<a id="method-capi_d3f3879afaa98d9e"></a>
## `mz_zip_writer_init_cfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFile` | `@MZ_FILE` | Уже открытый C FILE для выходного потока архива. † |
| `flags` | `mz_uint` | Настройки инициализации записи, включая принудительный ZIP64 и разрешение чтения результата. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_cfile`](../archive.lm2#L9656):**

```lm2
archive\miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2966)

Источник: [miniz_zip.h:371](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_cfile](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L371)


<a id="method-capi_67c431d4531c4df0"></a>
## `mz_zip_writer_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Число байтов, резервируемых в начале перед записями членов ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_file`](../archive.lm2#L9201):**

```lm2
archive\miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2914)

Источник: [miniz_zip.h:369](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_file](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L369)


<a id="method-capi_99d878f08204a54f"></a>
## `mz_zip_writer_init_file_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Число байтов, резервируемых в начале перед записями членов ZIP. † |
| `flags` | `mz_uint` | Настройки инициализации записи, включая принудительный ZIP64 и разрешение чтения результата. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_file_v2`](../archive.lm2#L9217):**

```lm2
archive\miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2919)

Источник: [miniz_zip.h:370](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_file_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L370)


<a id="method-capi_d5809562365996a8"></a>
## `mz_zip_writer_init_from_reader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader ( mz_zip_archive * pZip , const char * pFilename )
```

архив завершен, центральный каталог файла будет удален.

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_from_reader`](../archive.lm2#L8934):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:3075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3075)

Источник: [miniz_zip.h:379](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L379) · [miniz_zip.h:380](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_from_reader](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L380)


<a id="method-capi_f3820213b9243617"></a>
## `mz_zip_writer_init_from_reader_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint` | Настройки инициализации записи, включая принудительный ZIP64 и разрешение чтения результата. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_from_reader_v2`](../archive.lm2#L9158):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2987)

Источник: [miniz_zip.h:381](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_from_reader_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L381)


<a id="method-capi_ea7a21b05a1a8db5"></a>
## `mz_zip_writer_init_heap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `size_to_reserve_at_beginning` | `size_t` | Число байтов, резервируемых в начале перед записями членов ZIP. † |
| `initial_allocation_size` | `size_t` | Начальная вместимость растущего буфера архива в куче в байтах. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_heap ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_heap`](../archive.lm2#L9719):**

```lm2
archive\miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2892)

Источник: [miniz_zip.h:365](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L365)


<a id="method-capi_d44c78959e5cd605"></a>
## `mz_zip_writer_init_heap_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `size_to_reserve_at_beginning` | `size_t` | Число байтов, резервируемых в начале перед записями членов ZIP. † |
| `initial_allocation_size` | `size_t` | Начальная вместимость растущего буфера архива в куче в байтах. † |
| `flags` | `mz_uint` | Настройки инициализации записи, включая принудительный ZIP64 и разрешение чтения результата. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_heap_v2 ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_heap_v2`](../archive.lm2#L9735):**

```lm2
archive\miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2864)

Источник: [miniz_zip.h:366](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_heap_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L366)


<a id="method-capi_db91236935cc660b"></a>
## `mz_zip_writer_init_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `existing_size` | `mz_uint64` | Начальная длина в байтах, уже существующая перед записью новых записей ZIP. † |
| `flags` | `mz_uint` | Настройки инициализации записи, включая принудительный ZIP64 и разрешение чтения результата. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_v2 ( mz_zip_archive * pZip , mz_uint64 existing_size , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_v2`](../archive.lm2#L9423):**

```lm2
archive\miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:2810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2810)

Источник: [miniz_zip.h:363](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_writer_init_v2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L363)


<a id="method-capi_0719b95f14a76238"></a>
## `mz_zip_zero_struct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

```c
MINIZ_EXPORT void mz_zip_zero_struct ( mz_zip_archive * pZip )
```

Важно: это необходимо сделать перед передачей структуры в любую function mz_zip.

**Нативный результат:** `void`.

**Форма вызова [`mz_zip_zero_struct`](../archive.lm2#L10348):**

```lm2
archive\miniz\mz_zip_zero_struct(input_pZip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_zip.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-959)

Источник: [miniz_zip.h:238](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L238) · [miniz_zip.h:239](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_zip_zero_struct](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_zip.h#L239)


<a id="method-capi_0b5571d1266fa001"></a>
## `tdefl_compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |
| `pIn_buf` | `const_void_ptr` | Несжатые входные байты, обрабатываемые компрессором DEFLATE. † |
| `pIn_buf_size` | `@size_t` | Длина или размер данных, на которые ссылается `pIn_buf`. † |
| `pOut_buf` | `@` | Буфер назначения сжатых байтов, когда выходная функция не настроена. † |
| `pOut_buf_size` | `@size_t` | Длина или размер данных, на которые ссылается `pOut_buf`. † |
| `flush` | `tdefl_flush` | Режим TDEFL: продолжение входа, синхронизация, сброс истории либо завершение потока. † |

**Тип результата LMX:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress ( tdefl_compressor * d , const void * pIn_buf , size_t * pIn_buf_size , void * pOut_buf , size_t * pOut_buf_size , tdefl_flush flush )
```

Сжимает блок данных, используя как можно большую часть указанного input buffer и записывая как можно больше сжатых данных в указанный output buffer.

**Нативный результат:** `tdefl_status`.

**Форма вызова [`tdefl_compress`](../archive.lm2#L9771):**

```lm2
archive\miniz\tdefl_compress(input_d input_pIn_buf input_pIn_buf_size input_pOut_buf input_pOut_buf_size input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1266)

Источник: [miniz_tdef.h:171](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L171) · [miniz_tdef.h:172](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L172)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_compress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L172)


<a id="method-capi_d0fc3ca227724ffa"></a>
## `tdefl_compress_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |
| `pIn_buf` | `const_void_ptr` | Несжатые входные байты, обрабатываемые компрессором DEFLATE. † |
| `in_buf_size` | `size_t` | Число несжатых входных байтов; функция с выходным обработчиком потребляет их полностью. † |
| `flush` | `tdefl_flush` | Режим TDEFL: продолжение входа, синхронизация, сброс истории либо завершение потока. † |

**Тип результата LMX:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress_buffer ( tdefl_compressor * d , const void * pIn_buf , size_t in_buf_size , tdefl_flush flush )
```

tdefl_compress_buffer() всегда использует весь input buffer.

**Нативный результат:** `tdefl_status`.

**Форма вызова [`tdefl_compress_buffer`](../archive.lm2#L9788):**

```lm2
archive\miniz\tdefl_compress_buffer(input_d input_pIn_buf input_in_buf_size input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1334)

Источник: [miniz_tdef.h:175](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L175) · [miniz_tdef.h:176](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L176)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_compress_buffer](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L176)


<a id="method-capi_62a1477e58e0e8d6"></a>
## `tdefl_compress_mem_to_heap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrc_buf` | `const_void_ptr` | Указатель на исходный блок для сжатия; 1-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `src_buf_len` | `size_t` | Размер исходного блока для сжатия; 2-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `pOut_len` | `@size_t` | Получает размер выделенного сжатого результата в байтах. † |
| `flags` | `int` | Максимальное число probes match finder (по умолчанию 128), объединённое побитовым OR с перечисленными flags. Большее число probes замедляет работу, но повышает степень сжатия. |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * tdefl_compress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

Вызывающий должен free() заблокировать возвращенный блок, когда он больше не нужен.

**Нативный результат:** `void *`.

**Форма вызова [`tdefl_compress_mem_to_heap`](../archive.lm2#L8647):**

```lm2
archive\miniz\tdefl_compress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1433)

Источник: [miniz_tdef.h:55](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L55) · [miniz_tdef.h:56](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L56) · [miniz_tdef.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L51) · [miniz_tdef.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L50)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_compress_mem_to_heap](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L56)


<a id="method-capi_ac070b74ea31a6c0"></a>
## `tdefl_compress_mem_to_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut_buf` | `@` | Буфер назначения для сжатого потока DEFLATE или zlib. † |
| `out_buf_len` | `size_t` | Вместимость буфера сжатого результата в байтах. † |
| `pSrc_buf` | `const_void_ptr` | Исходные несжатые байты для кодирования. † |
| `src_buf_len` | `size_t` | Число исходных несжатых байтов. † |
| `flags` | `int` | Настройки TDEFL, объединяющие интенсивность поиска по словарю с обрамлением zlib, контрольной суммой и выбором разбора или кодов Хаффмана. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t tdefl_compress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

Возвращает 0 в случае ошибки.

**Нативный результат:** `size_t`.

**Форма вызова [`tdefl_compress_mem_to_mem`](../archive.lm2#L8897):**

```lm2
archive\miniz\tdefl_compress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1448)

Источник: [miniz_tdef.h:59](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L59) · [miniz_tdef.h:60](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_compress_mem_to_mem](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L60)


<a id="method-capi_f3be2dd189ecc18e"></a>
## `tdefl_compress_mem_to_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pBuf` | `const_void_ptr` | Исходные несжатые байты для кодирования. † |
| `buf_len` | `size_t` | Число исходных несжатых байтов. † |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Функция приёмника сжатых блоков, возвращающая признак успешного приёма байтов. † |
| `pPut_buf_user` | `@` | Контекст вызывающей стороны, передаваемый без изменений функции приёма сжатых данных. † |
| `flags` | `int` | Настройки TDEFL, объединяющие интенсивность поиска по словарю с обрамлением zlib, контрольной суммой и выбором разбора или кодов Хаффмана. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool tdefl_compress_mem_to_output ( const void * pBuf , size_t buf_len , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

tdefl_compress_mem_to_output() сжимает блок в output stream. Вышеупомянутые помощники используют эту function внутренне.

**Нативный результат:** `mz_bool`.

**Форма вызова [`tdefl_compress_mem_to_output`](../archive.lm2#L8678):**

```lm2
archive\miniz\tdefl_compress_mem_to_output(input_pBuf input_buf_len input_pPut_buf_func input_pPut_buf_user input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1386)

Источник: [miniz_tdef.h:78](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L78) · [miniz_tdef.h:79](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L79)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_compress_mem_to_output](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L79)


<a id="method-capi_3322e95e25579dd6"></a>
## `tdefl_compressor_alloc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@tdefl_compressor`.

```c
MINIZ_EXPORT tdefl_compressor * tdefl_compressor_alloc ( void )
```

размер structure и механизм распределения.

**Нативный результат:** `tdefl_compressor *`.

**Форма вызова [`tdefl_compressor_alloc`](../archive.lm2#L10190):**

```lm2
archive\miniz\tdefl_compressor_alloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [miniz_tdef.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1583)

Источник: [miniz_tdef.h:190](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L190) · [miniz_tdef.h:191](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L191)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_compressor_alloc](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L191)


<a id="method-capi_ee4ddda6c61f487b"></a>
## `tdefl_compressor_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pComp` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |

```c
MINIZ_EXPORT void tdefl_compressor_free ( tdefl_compressor * pComp )
```

**Нативный результат:** `void`.

**Форма вызова [`tdefl_compressor_free`](../archive.lm2#L10385):**

```lm2
archive\miniz\tdefl_compressor_free(input_pComp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1588)

Источник: [miniz_tdef.h:192](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L192)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_compressor_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L192)


<a id="method-capi_fe101b284fd175d5"></a>
## `tdefl_create_comp_flags_from_zip_params`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `level` | `int` | Уровень усилий сжатия: ноль сохраняет данные, большие уровни выполняют более тщательный поиск, значение по умолчанию выбирает уровень 6. † |
| `window_bits` | `int` | 15 выбирает заголовок zlib и заключительную Adler-32; -15 выбирает чистый поток DEFLATE. † |
| `strategy` | `int` | Стратегия сжатия: обычная, для фильтрованных данных, только Хаффман, серии повторов либо фиксированные коды Хаффмана. † |

**Тип результата LMX:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint tdefl_create_comp_flags_from_zip_params ( int level , int window_bits , int strategy )
```

стратегия может быть либо MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, , либо MZ_FIXED.

уровень на самом деле может варьироваться от [0,10] (10  — это максимальный уровень "hidden", где нам нужно немного больше сжатия, и это нормально, если пропускная способность для некоторых файлов резко упадет).

**Нативный результат:** `mz_uint`.

**Форма вызова [`tdefl_create_comp_flags_from_zip_params`](../archive.lm2#L8450):**

```lm2
archive\miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1462)

Источник: [miniz_tdef.c:1461](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1461) · [miniz_tdef.h:184](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L184) · [miniz_tdef.h:185](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L185)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_create_comp_flags_from_zip_params](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L185)


<a id="method-capi_f35053ed03415d0f"></a>
## `tdefl_get_adler32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |

**Тип результата LMX:** `mz_uint32`.

```c
MINIZ_EXPORT mz_uint32 tdefl_get_adler32 ( tdefl_compressor * d )
```

**Нативный результат:** `mz_uint32`.

**Форма вызова [`tdefl_get_adler32`](../archive.lm2#L10368):**

```lm2
archive\miniz\tdefl_get_adler32(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1381)

Источник: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_get_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)


<a id="method-capi_cb94c40d311a2973"></a>
## `tdefl_get_prev_return_status`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |

**Тип результата LMX:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_get_prev_return_status ( tdefl_compressor * d )
```

**Нативный результат:** `tdefl_status`.

**Форма вызова [`tdefl_get_prev_return_status`](../archive.lm2#L10377):**

```lm2
archive\miniz\tdefl_get_prev_return_status(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1376)

Источник: [miniz_tdef.h:178](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L178)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_get_prev_return_status](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L178)


<a id="method-capi_50d50212ecf3a801"></a>
## `tdefl_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Функция приёмника сжатых блоков, возвращающая признак успешного приёма байтов. † |
| `pPut_buf_user` | `@` | Контекст вызывающей стороны, передаваемый без изменений функции приёма сжатых данных. † |
| `flags` | `int` | См. приведенные выше перечисления (TDEFL_HUFFMAN_ONLY, TDEFL_WRITE_ZLIB_HEADER, etc.) |

**Тип результата LMX:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_init ( tdefl_compressor * d , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Нативный результат:** `tdefl_status`.

**Форма вызова [`tdefl_init`](../archive.lm2#L9804):**

```lm2
archive\miniz\tdefl_init(input_d input_pPut_buf_func input_pPut_buf_user input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1340)

Источник: [miniz_tdef.h:168](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L168) · [miniz_tdef.h:169](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_init](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L169)


<a id="method-capi_8874763e3c9bfeae"></a>
## `tdefl_write_image_to_png_file_in_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pImage` | `const_void_ptr` | Входные пиксели с плотно упакованными 8-битными каналами: w × num_chans байтов на строку. † |
| `w` | `int` | Ширина изображения в пикселях. † |
| `h` | `int` | Высота изображения в пикселях. † |
| `num_chans` | `int` | Число каналов пикселя: 1 — серый, 2 — серый с альфа-каналом, 3 — RGB, 4 — RGBA. † |
| `pLen_out` | `@size_t` | Получает длину закодированного PNG-файла в байтах. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out )
```

**Нативный результат:** `void *`.

**Форма вызова [`tdefl_write_image_to_png_file_in_memory`](../archive.lm2#L8568):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1573)

Источник: [miniz_tdef.h:73](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_write_image_to_png_file_in_memory](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L73)


<a id="method-capi_cb266e447308f882"></a>
## `tdefl_write_image_to_png_file_in_memory_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pImage` | `const_void_ptr` | Входные пиксели с плотно упакованными 8-битными каналами: w × num_chans байтов на строку. † |
| `w` | `int` | Ширина изображения в пикселях. † |
| `h` | `int` | Высота изображения в пикселях. † |
| `num_chans` | `int` | Число каналов пикселя: 1 — серый, 2 — серый с альфа-каналом, 3 — RGB, 4 — RGBA. † |
| `pLen_out` | `@size_t` | Получает длину закодированного PNG-файла в байтах. † |
| `level` | `mz_uint` | Уровень сжатия DEFLATE для данных изображения PNG. † |
| `flip` | `mz_bool` | Истина включает чтение строк изображения в обратном порядке для вертикального переворота PNG. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory_ex ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out , mz_uint level , mz_bool flip )
```

Вызывающий должен mz_free() вернуть блок heap (который обычно больше *pLen_out), когда он больше не нужен.

Простая function записи PNG от Алекса Эванса, 2011. Выпущено в общественное достояние: https://gist.github.com/908299,. Дополнительный context: http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.. На самом деле это модификация исходного кода Алекса, поэтому файлы PNG, сгенерированные этой function, проходят проверку pngcheck.

**Нативный результат:** `void *`.

**Форма вызова [`tdefl_write_image_to_png_file_in_memory_ex`](../archive.lm2#L8592):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tdef.c:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1490)

Источник: [miniz_tdef.c:1487](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.c#L1487) · [miniz_tdef.h:71](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L71) · [miniz_tdef.h:72](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L72)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_write_image_to_png_file_in_memory_ex](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L72)


<a id="method-capi_226335b40e2a1184"></a>
## `tinfl_decompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@tinfl_decompressor` | Состояние распаковки с позицией битового буфера, таблицами декодирования Хаффмана, расстояниями словаря и контрольной суммой. † |
| `pIn_buf_next` | `@const_mz_uint8` | Следующие сжатые входные байты потока DEFLATE или zlib. † |
| `pIn_buf_size` | `@size_t` | Число доступных входных байтов на входе; получает число потреблённых байтов. † |
| `pOut_buf_start` | `@mz_uint8` | Начало выходной памяти и словаря для разрешения обратных ссылок DEFLATE. † |
| `pOut_buf_next` | `@mz_uint8` | Следующая позиция записи в выходном буфере и словаре. † |
| `pOut_buf_size` | `@size_t` | Число доступных для записи выходных байтов на входе; получает число произведённых байтов. † |
| `decomp_flags` | `const_mz_uint32` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `tinfl_status`.

```c
MINIZ_EXPORT tinfl_status tinfl_decompress ( tinfl_decompressor * r , const mz_uint8 * pIn_buf_next , size_t * pIn_buf_size , mz_uint8 * pOut_buf_start , mz_uint8 * pOut_buf_next , size_t * pOut_buf_size , const mz_uint32 decomp_flags )
```

Это универсальный API, т. е. его можно использовать в качестве строительного блока для создания любого желаемого более высокого уровня декомпрессии API. В предельном случае его можно вызывать один раз для каждого ввода или вывода byte.

**Нативный результат:** `tinfl_status`.

**Форма вызова [`tinfl_decompress`](../archive.lm2#L9828):**

```lm2
archive\miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tinfl.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-187)

Источник: [miniz_tinfl.h:103](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L103) · [miniz_tinfl.h:104](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L104)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_b0f0f190f13e9c21"></a>
## `tinfl_decompress_mem_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIn_buf` | `const_void_ptr` | Следующие сжатые входные байты потока DEFLATE или zlib. † |
| `pIn_buf_size` | `@size_t` | Длина или размер данных, на которые ссылается `pIn_buf`. † |
| `pPut_buf_func` | `tinfl_put_buf_func_ptr` | Функция приёмника распакованных блоков из внутреннего выходного буфера. † |
| `pPut_buf_user` | `@` | Контекст вызывающей стороны, без изменений передаваемый функции приёма распакованных данных. † |
| `flags` | `int` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int tinfl_decompress_mem_to_callback ( const void * pIn_buf , size_t * pIn_buf_size , tinfl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`tinfl_decompress_mem_to_callback`](../archive.lm2#L8610):**

```lm2
archive\miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tinfl.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-729)

Источник: [miniz_tinfl.h:42](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L42)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_09ce39c7fe43d743"></a>
## `tinfl_decompress_mem_to_heap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrc_buf` | `const_void_ptr` | Указатель на исходные данные Deflate или zlib для распаковки; 1-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `src_buf_len` | `size_t` | Размер исходных данных Deflate или zlib для распаковки; 2-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `pOut_len` | `@size_t` | Получает длину распакованного результата в байтах. † |
| `flags` | `int` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * tinfl_decompress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

Вызывающий должен вызвать mz_free() для возвращенного блока, когда он больше не нужен.

Вспомогательные function более высокого уровня.

**Нативный результат:** `void *`.

**Форма вызова [`tinfl_decompress_mem_to_heap`](../archive.lm2#L8658):**

```lm2
archive\miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tinfl.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-682)

Источник: [miniz_tinfl.c:681](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.c#L681) · [miniz_tinfl.h:31](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L31) · [miniz_tinfl.h:32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L32) · [miniz_tinfl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L27)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_5dc36e2519671f9d"></a>
## `tinfl_decompress_mem_to_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut_buf` | `@` | Буфер назначения распакованных байтов. † |
| `out_buf_len` | `size_t` | Вместимость буфера распакованного результата в байтах. † |
| `pSrc_buf` | `const_void_ptr` | Входные байты сжатого потока DEFLATE или zlib. † |
| `src_buf_len` | `size_t` | Размер сжатого входа в байтах. † |
| `flags` | `int` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t tinfl_decompress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

Возвращает TINFL_DECOMPRESS_MEM_TO_MEM_FAILED в случае неудачи или количество byte, записанных в случае успеха.

**Нативный результат:** `size_t`.

**Форма вызова [`tinfl_decompress_mem_to_mem`](../archive.lm2#L8907):**

```lm2
archive\miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tinfl.c:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-720)

Источник: [miniz_tinfl.h:35](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L35) · [miniz_tinfl.h:37](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L37)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_1e8a58f36d12c21b"></a>
## `tinfl_decompressor_alloc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@tinfl_decompressor`.

```c
MINIZ_EXPORT tinfl_decompressor * tinfl_decompressor_alloc ( void )
```

размер structure и механизм распределения.

**Нативный результат:** `tinfl_decompressor *`.

**Форма вызова [`tinfl_decompressor_alloc`](../archive.lm2#L10199):**

```lm2
archive\miniz\tinfl_decompressor_alloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [miniz_tinfl.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-760)

Источник: [miniz_tinfl.h:50](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L50) · [miniz_tinfl.h:51](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L51)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_c8dfb5b4d6412cfc"></a>
## `tinfl_decompressor_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDecomp` | `@tinfl_decompressor` | Состояние распаковки с позицией битового буфера, таблицами декодирования Хаффмана, расстояниями словаря и контрольной суммой. † |

```c
MINIZ_EXPORT void tinfl_decompressor_free ( tinfl_decompressor * pDecomp )
```

**Нативный результат:** `void`.

**Форма вызова [`tinfl_decompressor_free`](../archive.lm2#L10394):**

```lm2
archive\miniz\tinfl_decompressor_free(input_pDecomp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [miniz_tinfl.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-768)

Источник: [miniz_tinfl.h:52](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L52)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


<a id="method-capi_604230d50754f693"></a>
## `uncompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер сжатого входа в байтах. † |

**Тип результата LMX:** `int`.

```c
static int uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Нативный результат:** `int`.

**Форма вызова [`uncompress`](../archive.lm2#L9870):**

```lm2
archive\miniz\uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567)

Источник: [miniz.h:567](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L567)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: uncompress](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L567)


<a id="method-capi_33dafdf976016d37"></a>
## `uncompress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const_uchar_ptr` | Исходные данные операции. † |
| `pSource_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pSource`. † |

**Тип результата LMX:** `int`.

```c
static int uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Нативный результат:** `int`.

**Форма вызова [`uncompress2`](../archive.lm2#L9921):**

```lm2
archive\miniz\uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572)

Источник: [miniz.h:572](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L572)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: uncompress2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L572)


<a id="method-capi_60cab15d4f2f811e"></a>
## `zError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код состояния miniz/zlib для преобразования в строку ошибки. † |

**Тип результата LMX:** `const_char_ptr`.

```c
static const char * zError ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`zError`](../archive.lm2#L8436):**

```lm2
archive\miniz\zError(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591)

Источник: [miniz.h:591](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: zError](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)
