# systems:miniz — справка по методам

Закреплённая версия исходников: `3.1.2`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `mz_crc32`

Проверим CRC-32 перед упаковкой девяти байтов ASCII `123456789`. Начальное значение для новой последовательности равно нулю.

```lm2
ZipChecksum:
    const: bytes :@uchar
    return: archive.miniz\mz_ulong
    run:
        initial :archive.miniz\mz_ulong 0
        count :size_t 9
        return: archive.miniz\mz_crc32(initial bytes count)
```

Контрольная сумма равна 3421780262. Включение завершающего нуля изменило бы объём входных данных.

[`mz_crc32`](#method-capi_21c948acc80dbbdd)

## Практические примеры

- [Записать и прочитать именованную запись ZIP в памяти](#scenario-miniz-memory-zip)
- [Сжать поток DEFLATE без контейнера](#scenario-miniz-raw-deflate)

## Примеры вызовов

[`mz_deflateEnd`](#worked-capi_fd55cfad963f3f8e) · [`mz_inflateEnd`](#worked-capi_9709811cc931661c) · [`mz_zip_get_central_dir_size`](#worked-capi_677316e56f9910b4) · [`tdefl_get_adler32`](#worked-capi_f35053ed03415d0f)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_c59c05919ff2347f"></a>
## `adler32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `adler` | `mz_ulong` | Предыдущее значение Adler-32, дополняемое указанными байтами. † |
| `ptr` | `const: @uchar` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
static mz_ulong adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`adler32`](../archive.lm2#L8700):**

```lm2
archive.miniz\adler32(input_adler input_ptr input_buf_len)
```

**Реализация в заголовке:** [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583) · [LMX adapter: archive.lm2:8690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8690)

Источник: [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583) · [LMX adapter: archive.lm2:8690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8690)

[По теме: Как checksum и CRC замечают повреждения данных](../../../../html/read.html?doc=html/reading/checksums.ru.md&lang=ru)


<a id="method-capi_bc952607fe3b0677"></a>
## `compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `int`.

```c
static int compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Нативный результат:** `int`.

**Форма вызова [`compress`](../archive.lm2#L9756):**

```lm2
archive.miniz\compress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация в заголовке:** [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745)

Источник: [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_a4ba37a309eadc2d"></a>
## `compress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |
| `level` | `int` | Уровень усилий сжатия: ноль сохраняет данные, большие уровни выполняют более тщательный поиск, значение по умолчанию выбирает уровень 6. † |

**Тип результата LMX:** `int`.

```c
static int compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`compress2`](../archive.lm2#L9801):**

```lm2
archive.miniz\compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

**Реализация в заголовке:** [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [LMX adapter: archive.lm2:9787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9787)

Источник: [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [LMX adapter: archive.lm2:9787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9787)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`compressBound`](../archive.lm2#L9908):**

```lm2
archive.miniz\compressBound(input_source_len)
```

**Реализация в заголовке:** [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [LMX adapter: archive.lm2:9903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9903)

Источник: [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [LMX adapter: archive.lm2:9903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9903)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_d0506acf5bd86049"></a>
## `crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `mz_ulong` | Предыдущее значение CRC-32, дополняемое указанными байтами. † |
| `ptr` | `const: @uchar` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
static mz_ulong crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`crc32`](../archive.lm2#L8723):**

```lm2
archive.miniz\crc32(input_crc input_ptr input_buf_len)
```

**Реализация в заголовке:** [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578) · [LMX adapter: archive.lm2:8713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713)

Источник: [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578) · [LMX adapter: archive.lm2:8713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713)

[По теме: Как checksum и CRC замечают повреждения данных](../../../../html/read.html?doc=html/reading/checksums.ru.md&lang=ru)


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

**Форма вызова [`deflate`](../archive.lm2#L8554):**

```lm2
archive.miniz\deflate(input_pStream input_flush)
```

**Реализация в заголовке:** [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545)

Источник: [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-381) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`deflateBound`](../archive.lm2#L8677):**

```lm2
archive.miniz\deflateBound(input_pStream input_source_len)
```

**Реализация в заголовке:** [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [LMX adapter: archive.lm2:8670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8670)

Источник: [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [LMX adapter: archive.lm2:8670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8670)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`deflateEnd`](../archive.lm2#L9845):**

```lm2
archive.miniz\deflateEnd(input_pStream)
```

**Реализация в заголовке:** [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

Источник: [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_3ee4f2b0d810cc13"></a>
## `deflateInit`

Совместимость с zlib API. См. вызываемые function для документации.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `level` | `int` | Должно находиться в диапазоне [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. Level 1 включает специальную compression function, оптимизированную для скорости, а не степени сжатия. Сейчас она доступна только при определённых MINIZ_USE_UNALIGNED_LOADS_AND_STORES и MINIZ_LITTLE_ENDIAN. |

**Тип результата LMX:** `int`.

```c
static int deflateInit ( mz_streamp pStream , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`deflateInit`](../archive.lm2#L8604):**

```lm2
archive.miniz\deflateInit(input_pStream input_level)
```

**Реализация в заголовке:** [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594)

Источник: [miniz.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-501) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594) · [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594) · [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594) · [miniz.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-359) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`deflateInit2`](../archive.lm2#L8651):**

```lm2
archive.miniz\deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

**Реализация в заголовке:** [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [LMX adapter: archive.lm2:8637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8637)

Источник: [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [LMX adapter: archive.lm2:8637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8637)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`deflateReset`](../archive.lm2#L9850):**

```lm2
archive.miniz\deflateReset(input_pStream)
```

**Реализация в заголовке:** [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

Источник: [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`inflate`](../archive.lm2#L8566):**

```lm2
archive.miniz\inflate(input_pStream input_flush)
```

**Реализация в заголовке:** [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545)

Источник: [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-424) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`inflateEnd`](../archive.lm2#L9855):**

```lm2
archive.miniz\inflateEnd(input_pStream)
```

**Реализация в заголовке:** [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-562) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

Источник: [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-562) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_3cf9c1a34b51209b"></a>
## `inflateInit`

Совместимость с zlib API. См. вызываемые function для документации.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
static int inflateInit ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`inflateInit`](../archive.lm2#L9861):**

```lm2
archive.miniz\inflateInit(input_pStream)
```

**Реализация в заголовке:** [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-542) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

Источник: [miniz.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-541) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840) · [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-542) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`inflateInit2`](../archive.lm2#L8624):**

```lm2
archive.miniz\inflateInit2(input_pStream input_window_bits)
```

**Реализация в заголовке:** [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-547) · [LMX adapter: archive.lm2:8617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8617)

Источник: [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-547) · [LMX adapter: archive.lm2:8617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8617)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`inflateReset`](../archive.lm2#L9866):**

```lm2
archive.miniz\inflateReset(input_pStream)
```

**Реализация в заголовке:** [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-552) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

Источник: [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-552) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`miniz_def_alloc_func`](../archive.lm2#L8790):**

```lm2
archive.miniz\miniz_def_alloc_func(input_opaque input_items input_size)
```

**Реализация C:** [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

Источник: [miniz_common.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-80) · [LMX adapter: archive.lm2:8782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8782) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`miniz_def_free_func`](../archive.lm2#L9963):**

```lm2
archive.miniz\miniz_def_free_func(input_opaque input_address)
```

**Реализация C:** [miniz.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-171)

Источник: [miniz_common.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-81) · [LMX adapter: archive.lm2:9958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9958) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`miniz_def_realloc_func`](../archive.lm2#L8746):**

```lm2
archive.miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
```

**Реализация C:** [miniz.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-176)

Источник: [miniz_common.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-82) · [LMX adapter: archive.lm2:8737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8737) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_b8b4c65c54f7017d"></a>
## `mz_adler32`

mz_adler32() возвращает исходное значение adler-32, которое будет использоваться при вызове с ptr==NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `adler` | `mz_ulong` | Предыдущее значение Adler-32, дополняемое указанными байтами. † |
| `ptr` | `const: @uchar` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_adler32`](../archive.lm2#L8709):**

```lm2
archive.miniz\mz_adler32(input_adler input_ptr input_buf_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------- API в стиле zlib

</details>

**Реализация C:** [miniz.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-40)

Источник: [miniz.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-38) · [miniz.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-249) · [LMX adapter: archive.lm2:8690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8690) · [miniz.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-250) · [LMX adapter: archive.lm2:8690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8690)

[По теме: Как checksum и CRC замечают повреждения данных](../../../../html/read.html?doc=html/reading/checksums.ru.md&lang=ru)


<a id="method-capi_72023918e9f80a10"></a>
## `mz_compress`

Возвращает MZ_OK в случае успеха или один из error code из mz_deflate() в случае неудачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_compress`](../archive.lm2#L9765):**

```lm2
archive.miniz\mz_compress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация C:** [miniz.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-348)

Источник: [miniz.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-401) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745) · [miniz.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-402) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_555c2ee30d704c4f"></a>
## `mz_compress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |
| `level` | `int` | Уровень усилий сжатия: ноль сохраняет данные, большие уровни выполняют более тщательный поиск, значение по умолчанию выбирает уровень 6. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_compress2`](../archive.lm2#L9811):**

```lm2
archive.miniz\mz_compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

**Реализация C:** [miniz.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-318)

Источник: [miniz.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-403) · [LMX adapter: archive.lm2:9787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9787)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_f3b4f0cf04ba26ce"></a>
## `mz_compressBound`

mz_compressBound() возвращает (очень) консервативную верхнюю границу объема данных, которые могут быть сгенерированы при вызове mz_compress().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_compressBound ( mz_ulong source_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_compressBound`](../archive.lm2#L9915):**

```lm2
archive.miniz\mz_compressBound(input_source_len)
```

**Реализация C:** [miniz.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-353)

Источник: [miniz.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-405) · [LMX adapter: archive.lm2:9903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9903) · [miniz.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-406) · [LMX adapter: archive.lm2:9903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9903)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_21c948acc80dbbdd"></a>
## `mz_crc32`

mz_crc32() возвращает исходное значение CRC-32 , которое будет использоваться при вызове с ptr==NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `mz_ulong` | Предыдущее значение CRC-32, дополняемое указанными байтами. † |
| `ptr` | `const: @uchar` | Входные байты для контрольной суммы; NULL запрашивает её начальное значение. † |
| `buf_len` | `size_t` | Число входных байтов для контрольной суммы. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_crc32`](../archive.lm2#L8732):**

```lm2
archive.miniz\mz_crc32(input_crc input_ptr input_buf_len)
```

**Реализация C — варианты исходников:** [miniz.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-70) · [miniz.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-95)

Источник: [miniz.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-253) · [LMX adapter: archive.lm2:8713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713) · [miniz.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-254) · [LMX adapter: archive.lm2:8713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713)

[По теме: Как checksum и CRC замечают повреждения данных](../../../../html/read.html?doc=html/reading/checksums.ru.md&lang=ru)


<a id="method-capi_40d79121165e2875"></a>
## `mz_deflate`

MZ_BUF_ERROR, если прогресс вперед невозможен, поскольку входной и/или output buffer пусты. (Заполните input buffer или освободите немного выходного пространства и повторите попытку.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Stream для чтения и записи. Нужно инициализировать/обновлять поля next_in, avail_in, next_out и avail_out. flush может быть MZ_NO_FLUSH, MZ_PARTIAL_FLUSH/MZ_SYNC_FLUSH, MZ_FULL_FLUSH или MZ_FINISH. |
| `flush` | `int` | Управляет продолжением, выдачей накопленных данных, сбросом истории либо завершением сжатого потока. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflate ( mz_streamp pStream , int flush )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_deflate`](../archive.lm2#L8576):**

```lm2
archive.miniz\mz_deflate(input_pStream input_flush)
```

**Реализация C:** [miniz.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-241)

Источник: [miniz.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-388) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-389) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-381) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_05b18431bedbddd3"></a>
## `mz_deflateBound`

mz_deflateBound() возвращает (очень) консервативную верхнюю границу объема данных, которые могут быть сгенерированы функцией deflate(), при условии, что для параметра flash установлено только значение MZ_NO_FLUSH или MZ_FINISH.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `source_len` | `mz_ulong` | Размер несжатого входа в байтах для сжатия либо оценки размера результата. † |

**Тип результата LMX:** `mz_ulong`.

```c
MINIZ_EXPORT mz_ulong mz_deflateBound ( mz_streamp pStream , mz_ulong source_len )
```

**Нативный результат:** `mz_ulong`.

**Форма вызова [`mz_deflateBound`](../archive.lm2#L8685):**

```lm2
archive.miniz\mz_deflateBound(input_pStream input_source_len)
```

**Реализация C:** [miniz.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-311)

Источник: [miniz.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-397) · [LMX adapter: archive.lm2:8670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8670) · [miniz.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-398) · [LMX adapter: archive.lm2:8670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8670)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_fd55cfad963f3f8e"></a>
## `mz_deflateEnd`

MZ_STREAM_ERROR, если stream фиктивный.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflateEnd ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateEnd`](../archive.lm2#L9872):**

```lm2
archive.miniz\mz_deflateEnd(input_pStream)
```

<a id="worked-capi_fd55cfad963f3f8e"></a>
**Пример на LMX · `mz_deflateEnd`**

Сверим ответ `mz_deflateEnd` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := archive.miniz\mz_deflateEnd(pStream), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [miniz.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-299)

Источник: [miniz.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-394) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840) · [miniz.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-395) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_8b160baf0bceddbb"></a>
## `mz_deflateInit`

MZ_MEM_ERROR Недостаточно memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `level` | `int` | Должно находиться в диапазоне [MZ_NO_COMPRESSION, MZ_BEST_COMPRESSION]. Level 1 включает специальную compression function, оптимизированную для скорости, а не степени сжатия. Сейчас она доступна только при определённых MINIZ_USE_UNALIGNED_LOADS_AND_STORES и MINIZ_LITTLE_ENDIAN. |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflateInit ( mz_streamp pStream , int level )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateInit`](../archive.lm2#L8613):**

```lm2
archive.miniz\mz_deflateInit(input_pStream input_level)
```

**Реализация C:** [miniz.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-191)

Источник: [miniz.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-366) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594) · [miniz.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-367) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594) · [miniz.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-359) · [LMX adapter: archive.lm2:8594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8594)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_09a1b5e3c4e812f4"></a>
## `mz_deflateInit2`

mem_level должен находиться между [1, 9] (it проверено, но игнорируется miniz.c)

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

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateInit2`](../archive.lm2#L8665):**

```lm2
archive.miniz\mz_deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

**Реализация C:** [miniz.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-196)

Источник: [miniz.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-373) · [LMX adapter: archive.lm2:8637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8637) · [miniz.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-374) · [LMX adapter: archive.lm2:8637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8637)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_98558f4f5728cb97"></a>
## `mz_deflateReset`

Быстро сбрасывает компрессор без необходимости ничего перераспределять. То же, что вызов mz_deflateEnd() с последующим mz_deflateInit()/mz_deflateInit2()..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_deflateReset ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_deflateReset`](../archive.lm2#L9879):**

```lm2
archive.miniz\mz_deflateReset(input_pStream)
```

**Реализация C:** [miniz.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-232)

Источник: [miniz.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-376) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840) · [miniz.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-377) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_4b26e7e3cf4f523a"></a>
## `mz_error`

Возвращает строковое описание указанного error code или NULL, если error code недействителен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код состояния miniz/zlib для преобразования в строку ошибки. † |

**Тип результата LMX:** `const: @char`.

```c
MINIZ_EXPORT const char * mz_error ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mz_error`](../archive.lm2#L8288):**

```lm2
archive.miniz\mz_error(input_err)
```

**Реализация C:** [miniz.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-599)

Источник: [miniz.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-447) · [LMX adapter: archive.lm2:8282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8282) · [miniz.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-448) · [LMX adapter: archive.lm2:8282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8282)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_0ec4fb639fcb5067"></a>
## `mz_free`

mz_free() внутренне использует макрос MZ_FREE() (который по умолчанию вызывает free(), если вы не изменили макрос MZ_MALLOC) для освобождения блока, выделенного из heap.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Блок памяти, возвращённый функцией miniz с выделением памяти и освобождаемый настроенной операцией free. † |

```c
MINIZ_EXPORT void mz_free ( void * p )
```

**Нативный результат:** `void`.

**Форма вызова [`mz_free`](../archive.lm2#L9974):**

```lm2
archive.miniz\mz_free(input_p)
```

**Реализация C:** [miniz.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-161)

Источник: [miniz.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-245) · [LMX adapter: archive.lm2:9967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9967) · [miniz.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-246) · [LMX adapter: archive.lm2:9967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9967)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_0a7f37cc739377f8"></a>
## `mz_inflate`

с большим количеством входных данных или с большим количеством места в output buffer (кроме случаев использования декомпрессии однократного вызова, описанной выше).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Stream для чтения и записи. Нужно инициализировать/обновлять поля next_in, avail_in, next_out и avail_out. flush может быть MZ_NO_FLUSH, MZ_SYNC_FLUSH или MZ_FINISH. Если при первом вызове flush равен MZ_FINISH, предполагается, что input buffer и output buffer вмещают весь stream для распаковки за один вызов; это немного быстрее. MZ_FINISH означает, что кроме уже находящихся в input buffer source bytes больше нет, а output buffer вмещает все оставшиеся распакованные данные. |
| `flush` | `int` | Режим распаковки; MZ_FINISH означает, что передан весь оставшийся вход и достаточно выходного места. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflate ( mz_streamp pStream , int flush )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_inflate`](../archive.lm2#L8590):**

```lm2
archive.miniz\mz_inflate(input_pStream input_flush)
```

**Реализация C:** [miniz.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-438)

Источник: [miniz.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-435) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-436) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545) · [miniz.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-424) · [LMX adapter: archive.lm2:8545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8545)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_9709811cc931661c"></a>
## `mz_inflateEnd`

Деинициализирует декомпрессор.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateEnd ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateEnd`](../archive.lm2#L9885):**

```lm2
archive.miniz\mz_inflateEnd(input_pStream)
```

<a id="worked-capi_9709811cc931661c"></a>
**Пример на LMX · `mz_inflateEnd`**

Сверим ответ `mz_inflateEnd` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := archive.miniz\mz_inflateEnd(pStream), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [miniz.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-550)

Источник: [miniz.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-438) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840) · [miniz.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-439) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_213613305d65ad73"></a>
## `mz_inflateInit`

Инициализирует декомпрессор.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateInit`](../archive.lm2#L9891):**

```lm2
archive.miniz\mz_inflateInit(input_pStream)
```

**Реализация C:** [miniz.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-407)

Источник: [miniz.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-412) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840) · [miniz.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-413) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_fbbab96256893106"></a>
## `mz_inflateInit2`

window_bits должен быть MZ_DEFAULT_WINDOW_BITS (для анализа верхнего и нижнего колонтитула zlib) или -MZ_DEFAULT_WINDOW_BITS (необработанное выкачивание).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |
| `window_bits` | `int` | 15 выбирает заголовок zlib и заключительную Adler-32; -15 выбирает чистый поток DEFLATE. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateInit2 ( mz_streamp pStream , int window_bits )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateInit2`](../archive.lm2#L8632):**

```lm2
archive.miniz\mz_inflateInit2(input_pStream input_window_bits)
```

**Реализация C:** [miniz.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-371)

Источник: [miniz.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-416) · [LMX adapter: archive.lm2:8617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8617) · [miniz.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-417) · [LMX adapter: archive.lm2:8617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8617)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_6fd6c34ea861706f"></a>
## `mz_inflateReset`

Быстро сбрасывает компрессор без необходимости ничего перераспределять. То же, что вызов mz_inflateEnd() с последующим mz_inflateInit()/mz_inflateInit2()..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pStream` | `mz_streamp` | Поток сжатия или распаковки: входные и выходные данные и внутреннее состояние. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_inflateReset ( mz_streamp pStream )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_inflateReset`](../archive.lm2#L9898):**

```lm2
archive.miniz\mz_inflateReset(input_pStream)
```

**Реализация C:** [miniz.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-412)

Источник: [miniz.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-419) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840) · [miniz.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-420) · [LMX adapter: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_a6632eacde0ce3b4"></a>
## `mz_uncompress`

Возвращает MZ_OK в случае успеха или один из error code из mz_inflate() в случае неудачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер сжатого входа в байтах. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_uncompress`](../archive.lm2#L9774):**

```lm2
archive.miniz\mz_uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация C:** [miniz.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-592)

Источник: [miniz.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-442) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745) · [miniz.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-443) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_7b92bb30ed781088"></a>
## `mz_uncompress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `pSource_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pSource`. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_uncompress2`](../archive.lm2#L9827):**

```lm2
archive.miniz\mz_uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

**Реализация C:** [miniz.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-561)

Источник: [miniz.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-444) · [LMX adapter: archive.lm2:9816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9816)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_52afddc21123888e"></a>
## `mz_version`

Возвращает string версии miniz.c.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
MINIZ_EXPORT const char * mz_version ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mz_version`](../archive.lm2#L9935):**

```lm2
archive.miniz\mz_version()
```

**Реализация C:** [miniz.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-182)

Источник: [miniz.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-351) · [LMX adapter: archive.lm2:9929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9929) · [miniz.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-352) · [LMX adapter: archive.lm2:9929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9929)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_a41c31a5fb0745bc"></a>
## `mz_zip_add_mem_to_archive_file_in_place`

TODO: Возможно, добавить возможность оставить существующий центральный каталог на месте на случай, если дополнение закроется? Затем мы могли бы обрезать файл (чтобы старый центральный каталог был в конце), если что-то пойдет не так.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const: @char` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const: @` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const: @` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Compression level (0–10; см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION и др.), объединённый побитовым OR с нулём или несколькими mz_zip_flags; либо MZ_DEFAULT_COMPRESSION. |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_add_mem_to_archive_file_in_place`](../archive.lm2#L8352):**

```lm2
archive.miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
```

**Реализация C:** [miniz_zip.c:4525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4525)

Источник: [miniz_zip.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-436) · [LMX adapter: archive.lm2:8332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8332) · [miniz_zip.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-437) · [LMX adapter: archive.lm2:8332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8332) · [miniz_zip.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-435) · [LMX adapter: archive.lm2:8332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8332)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_aa4632b7dca09c00"></a>
## `mz_zip_add_mem_to_archive_file_in_place_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const: @char` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const: @` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const: @` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place_v2 ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_zip_error * pErr )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_add_mem_to_archive_file_in_place_v2`](../archive.lm2#L8377):**

```lm2
archive.miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4530)

Источник: [miniz_zip.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-438) · [LMX adapter: archive.lm2:8357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8357)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_clear_last_error`](../archive.lm2#L10045):**

```lm2
archive.miniz\mz_zip_clear_last_error(input_pZip)
```

**Реализация C:** [miniz_zip.c:4704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4704)

Источник: [miniz_zip.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-258) · [LMX adapter: archive.lm2:10040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10040)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_21edc3a5dfdb25e9"></a>
## `mz_zip_end`

Универсальная завершающая function — вызывает либо mz_zip_reader_end(), либо mz_zip_writer_end().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_end ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_end`](../archive.lm2#L9985):**

```lm2
archive.miniz\mz_zip_end(input_pZip)
```

**Реализация C:** [miniz_zip.c:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4876)

Источник: [miniz_zip.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-352) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-353) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_606d07360d716d0f"></a>
## `mz_zip_extract_archive_file_to_heap`

Возвращает NULL в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const: @char` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pSize` | `@size_t` | Получает длину возвращённых извлечённых данных в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap ( const char * pZip_filename , const char * pArchive_name , size_t * pSize , mz_uint flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_extract_archive_file_to_heap`](../archive.lm2#L8395):**

```lm2
archive.miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
```

**Реализация C:** [miniz_zip.c:4662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4662)

Источник: [miniz_zip.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-443) · [LMX adapter: archive.lm2:8382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8382) · [miniz_zip.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-444) · [LMX adapter: archive.lm2:8382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8382)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_8e41cdb6c3e1f423"></a>
## `mz_zip_extract_archive_file_to_heap_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip_filename` | `const: @char` | Путь файловой системы к ZIP-архиву, открываемому функцией. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pComment` | `const: @char` | Необязательный точный комментарий члена архива как дополнительное условие поиска. † |
| `pSize` | `@size_t` | Получает длину возвращённых извлечённых данных в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap_v2 ( const char * pZip_filename , const char * pArchive_name , const char * pComment , size_t * pSize , mz_uint flags , mz_zip_error * pErr )
```

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_extract_archive_file_to_heap_v2`](../archive.lm2#L8327):**

```lm2
archive.miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:4623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4623)

Источник: [miniz_zip.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-445) · [LMX adapter: archive.lm2:8312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8312)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_get_archive_file_start_offset`](../archive.lm2#L10031):**

```lm2
archive.miniz\mz_zip_get_archive_file_start_offset(input_pZip)
```

**Реализация C:** [miniz_zip.c:4828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4828)

Источник: [miniz_zip.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-248) · [LMX adapter: archive.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10026)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_get_archive_size`](../archive.lm2#L10036):**

```lm2
archive.miniz\mz_zip_get_archive_size(input_pZip)
```

**Реализация C:** [miniz_zip.c:4821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4821)

Источник: [miniz_zip.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-247) · [LMX adapter: archive.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10026)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_677316e56f9910b4"></a>
## `mz_zip_get_central_dir_size`

Текущий максимальный поддерживаемый размер: <= MZ_UINT32_MAX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t mz_zip_get_central_dir_size ( mz_zip_archive * pZip )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mz_zip_get_central_dir_size`](../archive.lm2#L10093):**

```lm2
archive.miniz\mz_zip_get_central_dir_size(input_pZip)
```

<a id="worked-capi_677316e56f9910b4"></a>
**Пример на LMX · `mz_zip_get_central_dir_size`**

Сравним результат `mz_zip_get_central_dir_size` с порогом 16, включая саму границу.

```lm2
measured :size_t archive.miniz\mz_zip_get_central_dir_size(pZip)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [miniz_zip.c:4808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4808)

Источник: [miniz_zip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-289) · [LMX adapter: archive.lm2:10087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10087) · [miniz_zip.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-290) · [LMX adapter: archive.lm2:10087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10087)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_get_cfile`](../archive.lm2#L10083):**

```lm2
archive.miniz\mz_zip_get_cfile(input_pZip)
```

**Реализация C:** [miniz_zip.c:4835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4835)

Источник: [miniz_zip.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-249) · [LMX adapter: archive.lm2:10078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10078)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_6df54e900dd639c6"></a>
## `mz_zip_get_error_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mz_err` | `mz_zip_error` | Код ошибки ZIP для получения текстового описания. † |

**Тип результата LMX:** `const: @char`.

```c
MINIZ_EXPORT const char * mz_zip_get_error_string ( mz_zip_error mz_err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mz_zip_get_error_string`](../archive.lm2#L9925):**

```lm2
archive.miniz\mz_zip_get_error_string(input_mz_err)
```

**Реализация C:** [miniz_zip.c:4722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4722)

Источник: [miniz_zip.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-260) · [LMX adapter: archive.lm2:9920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9920)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_get_last_error`](../archive.lm2#L10050):**

```lm2
archive.miniz\mz_zip_get_last_error(input_pZip)
```

**Реализация C:** [miniz_zip.c:4709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4709)

Источник: [miniz_zip.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-259) · [LMX adapter: archive.lm2:10040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10040)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_c95dbd979ed5591f"></a>
## `mz_zip_get_mode`

------------------- Разные утилиты

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_zip_mode`.

```c
MINIZ_EXPORT mz_zip_mode mz_zip_get_mode ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_zip_mode`.

**Форма вызова [`mz_zip_get_mode`](../archive.lm2#L10065):**

```lm2
archive.miniz\mz_zip_get_mode(input_pZip)
```

**Реализация C:** [miniz_zip.c:4673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4673)

Источник: [miniz_zip.c:4671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4671) · [miniz_zip.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-241) · [LMX adapter: archive.lm2:10059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10059)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_get_type`](../archive.lm2#L10074):**

```lm2
archive.miniz\mz_zip_get_type(input_pZip)
```

**Реализация C:** [miniz_zip.c:4678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4678)

Источник: [miniz_zip.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-242) · [LMX adapter: archive.lm2:10069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10069)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_fc118c6b35ce121c"></a>
## `mz_zip_is_zip64`

Файл считается zip64, если он содержит маркер конца центрального каталога zip64 или если он содержит какие-либо field расширенной информации о файле zip64 в центральном каталоге.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_is_zip64 ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_is_zip64`](../archive.lm2#L9992):**

```lm2
archive.miniz\mz_zip_is_zip64(input_pZip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Тот факт, что архив не в формате zip64, не обязательно означает, что в нем нет дополнительного field расширенной информации Zip64, ага.

</details>

**Реализация C:** [miniz_zip.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4800)

Источник: [miniz_zip.c:4799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4799) · [miniz_zip.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-285) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-286) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_peek_last_error`](../archive.lm2#L10055):**

```lm2
archive.miniz\mz_zip_peek_last_error(input_pZip)
```

**Реализация C:** [miniz_zip.c:4696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4696)

Источник: [miniz_zip.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-257) · [LMX adapter: archive.lm2:10040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10040)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_cfe6ba38ba6a2fd1"></a>
## `mz_zip_read_archive_data`

Считывает n byte необработанных архивных данных, начиная со offset файла file_ofs до pBuf.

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

**Нативный результат:** `size_t`.

**Форма вызова [`mz_zip_read_archive_data`](../archive.lm2#L9349):**

```lm2
archive.miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
```

**Реализация C:** [miniz_zip.c:4842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4842)

Источник: [miniz_zip.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-251) · [LMX adapter: archive.lm2:9337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9337) · [miniz_zip.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-252) · [LMX adapter: archive.lm2:9337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9337)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_df964912ef8e0cf4"></a>
## `mz_zip_reader_end`

Завершает чтение архива, освобождает все выделения и закрывает входной файл архива, если использовался mz_zip_reader_init_file().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_end ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_end`](../archive.lm2#L9999):**

```lm2
archive.miniz\mz_zip_reader_end(input_pZip)
```

**Реализация C:** [miniz_zip.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1012)

Источник: [miniz_zip.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-232) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-233) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_0a7e6b12cbd734fc"></a>
## `mz_zip_reader_extract_file_iter_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Имя выбираемого элемента внутри ZIP-архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@mz_zip_reader_extract_iter_state`.

```c
MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_file_iter_new ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Нативный результат:** `mz_zip_reader_extract_iter_state *`.

**Форма вызова [`mz_zip_reader_extract_file_iter_new`](../archive.lm2#L9054):**

```lm2
archive.miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
```

**Реализация C:** [miniz_zip.c:2099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2099)

Источник: [miniz_zip.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-313) · [LMX adapter: archive.lm2:9044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9044)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_3c403419bfe8ba2d"></a>
## `mz_zip_reader_extract_file_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Имя выбираемого элемента внутри ZIP-архива. † |
| `pCallback` | `mz_file_write_func` | Функция приёмника извлечённых блоков с выходным смещением и числом байтов. † |
| `pOpaque` | `@` | Контекст вызывающей стороны, без изменений передаваемый функции приёмника при извлечении. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_callback ( mz_zip_archive * pZip , const char * pFilename , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_callback`](../archive.lm2#L9026):**

```lm2
archive.miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
```

**Реализация C:** [miniz_zip.c:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1962)

Источник: [miniz_zip.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-309) · [LMX adapter: archive.lm2:9011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9011)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_274a0399d14e2618"></a>
## `mz_zip_reader_extract_file_to_cfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_filename` | `const: @char` | Имя извлекаемого члена в каталоге ZIP. † |
| `pFile` | `@MZ_FILE` | Уже открытый поток C FILE, принимающий извлечённые байты члена архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_cfile ( mz_zip_archive * pZip , const char * pArchive_filename , MZ_FILE * pFile , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_cfile`](../archive.lm2#L9136):**

```lm2
archive.miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
```

**Реализация C:** [miniz_zip.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2333)

Источник: [miniz_zip.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-325) · [LMX adapter: archive.lm2:9124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9124)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_d0ba2680377fa30b"></a>
## `mz_zip_reader_extract_file_to_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_filename` | `const: @char` | Имя извлекаемого члена в каталоге ZIP. † |
| `pDst_filename` | `const: @char` | Путь файловой системы, куда извлекается член архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_file ( mz_zip_archive * pZip , const char * pArchive_filename , const char * pDst_filename , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_file`](../archive.lm2#L8843):**

```lm2
archive.miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
```

**Реализация C:** [miniz_zip.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2311)

Источник: [miniz_zip.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-321) · [LMX adapter: archive.lm2:8832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8832)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_256f055ca4bbe4ac"></a>
## `mz_zip_reader_extract_file_to_heap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Имя выбираемого элемента внутри ZIP-архива. † |
| `pSize` | `@size_t` | Получает длину возвращённых извлечённых данных в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * mz_zip_reader_extract_file_to_heap ( mz_zip_archive * pZip , const char * pFilename , size_t * pSize , mz_uint flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_reader_extract_file_to_heap`](../archive.lm2#L9232):**

```lm2
archive.miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
```

**Реализация C:** [miniz_zip.c:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1750)

Источник: [miniz_zip.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-305) · [LMX adapter: archive.lm2:9220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9220)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_d66a0a92147ec435"></a>
## `mz_zip_reader_extract_file_to_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Имя выбираемого элемента внутри ZIP-архива. † |
| `pBuf` | `@` | Память назначения для извлечённых байтов члена архива. † |
| `buf_size` | `size_t` | Вместимость памяти назначения при извлечении члена архива в байтах. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_file_to_mem`](../archive.lm2#L9191):**

```lm2
archive.miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
```

**Реализация C:** [miniz_zip.c:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1709)

Источник: [miniz_zip.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-299) · [LMX adapter: archive.lm2:9177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9177)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_8bfd2ca7927e2929"></a>
## `mz_zip_reader_extract_file_to_mem_no_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Имя выбираемого элемента внутри ZIP-архива. † |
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

**Форма вызова [`mz_zip_reader_extract_file_to_mem_no_alloc`](../archive.lm2#L9215):**

```lm2
archive.miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

**Реализация C:** [miniz_zip.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1696)

Источник: [miniz_zip.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-295) · [LMX adapter: archive.lm2:9196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9196)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_reader_extract_iter_free`](../archive.lm2#L10113):**

```lm2
archive.miniz\mz_zip_reader_extract_iter_free(input_pState)
```

**Реализация C:** [miniz_zip.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2228)

Источник: [miniz_zip.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-315) · [LMX adapter: archive.lm2:10107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10107)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_787cc5e02ce1c355"></a>
## `mz_zip_reader_extract_iter_new`

Итерационное извлечение файла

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

**Нативный результат:** `mz_zip_reader_extract_iter_state *`.

**Форма вызова [`mz_zip_reader_extract_iter_new`](../archive.lm2#L9418):**

```lm2
archive.miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
```

**Реализация C:** [miniz_zip.c:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1971)

Источник: [miniz_zip.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-311) · [LMX adapter: archive.lm2:9408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9408) · [miniz_zip.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-312) · [LMX adapter: archive.lm2:9408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9408)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_reader_extract_iter_read`](../archive.lm2#L9653):**

```lm2
archive.miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
```

**Реализация C:** [miniz_zip.c:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2111)

Источник: [miniz_zip.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-314) · [LMX adapter: archive.lm2:9643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9643)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_a70757ed9760c2f4"></a>
## `mz_zip_reader_extract_to_callback`

Извлекает архивный файл, используя callback для вывода данных файла.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_callback`](../archive.lm2#L9388):**

```lm2
archive.miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
```

**Реализация C:** [miniz_zip.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1762)

Источник: [miniz_zip.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-307) · [LMX adapter: archive.lm2:9372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9372) · [miniz_zip.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-308) · [LMX adapter: archive.lm2:9372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9372)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_c50dc4a3c9cd1dc9"></a>
## `mz_zip_reader_extract_to_cfile`

Извлекает архивный файл, начиная с текущей позиции в целевом stream FILE.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_cfile`](../archive.lm2#L9436):**

```lm2
archive.miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
```

**Реализация C:** [miniz_zip.c:2320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2320)

Источник: [miniz_zip.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-323) · [LMX adapter: archive.lm2:9423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9423) · [miniz_zip.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-324) · [LMX adapter: archive.lm2:9423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9423)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_1ef9142980cb1ef6"></a>
## `mz_zip_reader_extract_to_file`

Эта function извлекает только файлы, а не record каталога архива.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |
| `pDst_filename` | `const: @char` | Путь файловой системы, куда извлекается член архива. † |
| `flags` | `mz_uint` | Флаги извлечения, включая выдачу сжатых данных без распаковки и применимые настройки поиска по имени. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_file ( mz_zip_archive * pZip , mz_uint file_index , const char * pDst_filename , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_file`](../archive.lm2#L9367):**

```lm2
archive.miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
```

**Реализация C:** [miniz_zip.c:2277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2277)

Источник: [miniz_zip.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-319) · [LMX adapter: archive.lm2:9354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9354) · [miniz_zip.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-320) · [LMX adapter: archive.lm2:9354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9354)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_b6d82fc62d83f0ad"></a>
## `mz_zip_reader_extract_to_heap`

Возвращает NULL и устанавливает последнюю ошибку в случае сбоя.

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

**Нативный результат:** `void *`.

**Форма вызова [`mz_zip_reader_extract_to_heap`](../archive.lm2#L9533):**

```lm2
archive.miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
```

**Реализация C:** [miniz_zip.c:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1714)

Источник: [miniz_zip.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-303) · [LMX adapter: archive.lm2:9520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9520) · [miniz_zip.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-304) · [LMX adapter: archive.lm2:9520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9520)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_5f7cff571d993140"></a>
## `mz_zip_reader_extract_to_mem`

Извлекает архивный файл в buffer memory.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_mem`](../archive.lm2#L9456):**

```lm2
archive.miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
```

**Реализация C:** [miniz_zip.c:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1704)

Источник: [miniz_zip.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-297) · [LMX adapter: archive.lm2:9441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9441) · [miniz_zip.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-298) · [LMX adapter: archive.lm2:9441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9441)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_4557f8f117573eef"></a>
## `mz_zip_reader_extract_to_mem_no_alloc`

В stack должно быть как минимум достаточно места для хранения состояния инфлятора (~34 КБ или около того).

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_extract_to_mem_no_alloc`](../archive.lm2#L9481):**

```lm2
archive.miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

**Реализация C:** [miniz_zip.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1691)

Источник: [miniz_zip.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-293) · [LMX adapter: archive.lm2:9461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9461) · [miniz_zip.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-294) · [LMX adapter: archive.lm2:9461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9461)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_4eb6730c2964e017"></a>
## `mz_zip_reader_file_stat`

Возвращает подробную информацию о записи архивного файла.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_file_stat`](../archive.lm2#L9515):**

```lm2
archive.miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
```

**Реализация C:** [miniz_zip.c:4871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4871)

Источник: [miniz_zip.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-281) · [LMX adapter: archive.lm2:9504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9504) · [miniz_zip.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-282) · [LMX adapter: archive.lm2:9504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9504)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_50d8d4d64180a519"></a>
## `mz_zip_reader_get_filename`

Возвращает количество byte, записанных в pFilename, или, если filename_buf_size равно 0, эта function возвращает количество byte, необходимое для полного сохранения имени файла.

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

**Нативный результат:** `mz_uint`.

**Форма вызова [`mz_zip_reader_get_filename`](../archive.lm2#L9499):**

```lm2
archive.miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
```

**Реализация C:** [miniz_zip.c:4850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4850)

Источник: [miniz_zip.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-272) · [LMX adapter: archive.lm2:9486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9486) · [miniz_zip.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-273) · [LMX adapter: archive.lm2:9486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9486)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_e7b8bf4625e1259b"></a>
## `mz_zip_reader_get_num_files`

Возвращает общее количество файлов в архиве.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_uint`.

```c
MINIZ_EXPORT mz_uint mz_zip_reader_get_num_files ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_uint`.

**Форма вызова [`mz_zip_reader_get_num_files`](../archive.lm2#L10022):**

```lm2
archive.miniz\mz_zip_reader_get_num_files(input_pZip)
```

**Реализация C:** [miniz_zip.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4816)

Источник: [miniz_zip.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-244) · [LMX adapter: archive.lm2:10016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10016) · [miniz_zip.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-245) · [LMX adapter: archive.lm2:10016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10016)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_e4c7bf92a2047e04"></a>
## `mz_zip_reader_init`

Эти function читают и проверяют центральный каталог архива.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init`](../archive.lm2#L9332):**

```lm2
archive.miniz\mz_zip_reader_init(input_pZip input_size input_flags)
```

**Реализация C:** [miniz_zip.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1016)

Источник: [miniz_zip.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-214) · [LMX adapter: archive.lm2:9321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9321) · [miniz_zip.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-215) · [LMX adapter: archive.lm2:9321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9321)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_7636df47a151009c"></a>
## `mz_zip_reader_init_cfile`

FILE не будет закрыт при вызове mz_zip_reader_end().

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_cfile`](../archive.lm2#L9579):**

```lm2
archive.miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
```

**Реализация C:** [miniz_zip.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1151)

Источник: [miniz_zip.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-228) · [LMX adapter: archive.lm2:9565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9565) · [miniz_zip.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-229) · [LMX adapter: archive.lm2:9565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9565)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_3d02419a21deb369"></a>
## `mz_zip_reader_init_file`

actual_archive_size — это истинный общий размер архива, который может быть меньше фактического размера файла на диске. Если ноль, весь файл рассматривается как архив.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint32` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint32 flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_file`](../archive.lm2#L9071):**

```lm2
archive.miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
```

**Реализация C:** [miniz_zip.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1092)

Источник: [miniz_zip.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-222) · [LMX adapter: archive.lm2:9059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9059) · [miniz_zip.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-223) · [LMX adapter: archive.lm2:9059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9059)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_0fa82d35d7c05e01"></a>
## `mz_zip_reader_init_file_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |
| `file_start_ofs` | `mz_uint64` | Смещение в байтах начала ZIP-архива в файле. † |
| `archive_size` | `mz_uint64` | Размер архива в байтах; ноль выбирает доступную длину файла. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags , mz_uint64 file_start_ofs , mz_uint64 archive_size )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_file_v2`](../archive.lm2#L9119):**

```lm2
archive.miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
```

**Реализация C:** [miniz_zip.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1097)

Источник: [miniz_zip.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-224) · [LMX adapter: archive.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9106)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_292fc6aa020da570"></a>
## `mz_zip_reader_init_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pMem` | `const: @` | Входная память с полным ZIP-архивом. † |
| `size` | `size_t` | Общий размер читаемого или проверяемого ZIP-архива в байтах. † |
| `flags` | `mz_uint` | Настройки инициализации чтения, например сохранение несортированного центрального каталога и разрешение записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_init_mem ( mz_zip_archive * pZip , const void * pMem , size_t size , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_init_mem`](../archive.lm2#L9249):**

```lm2
archive.miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
```

**Реализация C:** [miniz_zip.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1044)

Источник: [miniz_zip.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-217) · [LMX adapter: archive.lm2:9237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9237)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_32cb31bb1efc3d54"></a>
## `mz_zip_reader_is_file_a_directory`

MZ_TRUE, если запись архивного файла является записью каталога.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_a_directory ( mz_zip_archive * pZip , mz_uint file_index )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_is_file_a_directory`](../archive.lm2#L9262):**

```lm2
archive.miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
```

**Реализация C:** [miniz_zip.c:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1250)

Источник: [miniz_zip.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-262) · [LMX adapter: archive.lm2:9254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254) · [miniz_zip.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-263) · [LMX adapter: archive.lm2:9254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_68da552852528ac2"></a>
## `mz_zip_reader_is_file_encrypted`

MZ_TRUE, если файл зашифрован/надежно зашифрован.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_encrypted ( mz_zip_archive * pZip , mz_uint file_index )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_is_file_encrypted`](../archive.lm2#L9269):**

```lm2
archive.miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
```

**Реализация C:** [miniz_zip.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1200)

Источник: [miniz_zip.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-265) · [LMX adapter: archive.lm2:9254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254) · [miniz_zip.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-266) · [LMX adapter: archive.lm2:9254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_cb8be476965a67ec"></a>
## `mz_zip_reader_is_file_supported`

MZ_TRUE, если method сжатия поддерживается, файл не зашифрован и не является сжатым файлом исправления.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `file_index` | `mz_uint` | Индекс члена архива в центральном каталоге ZIP, начиная с нуля. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_is_file_supported ( mz_zip_archive * pZip , mz_uint file_index )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_is_file_supported`](../archive.lm2#L9277):**

```lm2
archive.miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
```

**Реализация C:** [miniz_zip.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1214)

Источник: [miniz_zip.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-268) · [LMX adapter: archive.lm2:9254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254) · [miniz_zip.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-269) · [LMX adapter: archive.lm2:9254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9254)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_84c7483c28731ef1"></a>
## `mz_zip_reader_locate_file`

Возвращает -1, если файл не найден.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pName` | `const: @char` | Имя члена архива для поиска в центральном каталоге. † |
| `pComment` | `const: @char` | Необязательный точный комментарий члена архива как дополнительное условие поиска. † |
| `flags` | `mz_uint` | Флаги поиска, задающие учёт регистра и игнорирование составляющих пути. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int mz_zip_reader_locate_file ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags )
```

**Нативный результат:** `int`.

**Форма вызова [`mz_zip_reader_locate_file`](../archive.lm2#L8858):**

```lm2
archive.miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
```

**Реализация C:** [miniz_zip.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1470)

Источник: [miniz_zip.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-277) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz_zip.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-278) · [LMX adapter: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_f4f78a04726e62a3"></a>
## `mz_zip_reader_locate_file_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pName` | `const: @char` | Имя члена архива для поиска в центральном каталоге. † |
| `pComment` | `const: @char` | Необязательный точный комментарий члена архива как дополнительное условие поиска. † |
| `flags` | `mz_uint` | Флаги поиска, задающие учёт регистра и игнорирование составляющих пути. † |
| `file_index` | `@mz_uint32` | Получает индекс найденного члена архива в центральном каталоге. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_reader_locate_file_v2 ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags , mz_uint32 * file_index )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_reader_locate_file_v2`](../archive.lm2#L8875):**

```lm2
archive.miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
```

**Реализация C:** [miniz_zip.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1479)

Источник: [miniz_zip.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-279) · [LMX adapter: archive.lm2:8863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8863)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_77f6932b6bb735b5"></a>
## `mz_zip_set_last_error`

Обратите внимание, что функция m_last_error не является thread-safe.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `err_num` | `mz_zip_error` | Код ошибки, записываемый как последнее состояние ошибки архива. † |

**Тип результата LMX:** `mz_zip_error`.

```c
MINIZ_EXPORT mz_zip_error mz_zip_set_last_error ( mz_zip_archive * pZip , mz_zip_error err_num )
```

**Нативный результат:** `mz_zip_error`.

**Форма вызова [`mz_zip_set_last_error`](../archive.lm2#L9546):**

```lm2
archive.miniz\mz_zip_set_last_error(input_pZip input_err_num)
```

**Реализация C:** [miniz_zip.c:4683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4683)

Источник: [miniz_zip.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-255) · [LMX adapter: archive.lm2:9538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9538) · [miniz_zip.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-256) · [LMX adapter: archive.lm2:9538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9538)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_f8fbc6c1d3c1e544"></a>
## `mz_zip_validate_archive`

Проверяет весь архив, вызывая mz_zip_validate_file() для каждого файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `flags` | `mz_uint` | Настройки проверки, включая проверку только заголовков и согласованности поиска членов архива. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_archive ( mz_zip_archive * pZip , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_archive`](../archive.lm2#L9290):**

```lm2
archive.miniz\mz_zip_validate_archive(input_pZip input_flags)
```

**Реализация C:** [miniz_zip.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2566)

Источник: [miniz_zip.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-343) · [LMX adapter: archive.lm2:9281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9281) · [miniz_zip.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-344) · [LMX adapter: archive.lm2:9281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9281)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_40fd7c8600304036"></a>
## `mz_zip_validate_file`

Он также проверяет, что каждый файл может быть успешно распакован, если не указан MZ_ZIP_FLAG_VALIDATE_HEADERS_ONLY.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_file`](../archive.lm2#L9404):**

```lm2
archive.miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
```

**Реализация C:** [miniz_zip.c:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2351)

Источник: [miniz_zip.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-340) · [LMX adapter: archive.lm2:9393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9393) · [miniz_zip.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-341) · [LMX adapter: archive.lm2:9393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9393)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_2b04a0b726419578"></a>
## `mz_zip_validate_file_archive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pFilename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint` | Настройки проверки, включая проверку только заголовков и согласованности поиска членов архива. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_file_archive ( const char * pFilename , mz_uint flags , mz_zip_error * pErr )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_file_archive`](../archive.lm2#L8410):**

```lm2
archive.miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2658)

Источник: [miniz_zip.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-349) · [LMX adapter: archive.lm2:8400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8400)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_6149d9992cf253b7"></a>
## `mz_zip_validate_mem_archive`

Разные утилиты/помощники, действительны для чтения или записи ZIP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMem` | `const: @` | Входная память с полным ZIP-архивом. † |
| `size` | `size_t` | Общий размер читаемого или проверяемого ZIP-архива в байтах. † |
| `flags` | `mz_uint` | Настройки проверки, включая проверку только заголовков и согласованности поиска членов архива. † |
| `pErr` | `@mz_zip_error` | Необязательный выходной параметр для кода ошибки операции ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_validate_mem_archive ( const void * pMem , size_t size , mz_uint flags , mz_zip_error * pErr )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_validate_mem_archive`](../archive.lm2#L8486):**

```lm2
archive.miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2616)

Источник: [miniz_zip.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-346) · [LMX adapter: archive.lm2:8473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8473) · [miniz_zip.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-347) · [LMX adapter: archive.lm2:8473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8473)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_4b395dcb01a81447"></a>
## `mz_zip_writer_add_cfile`

Аналогично mz_zip_writer_add_file(), за исключением того, что данные файла считываются из указанного stream FILE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pSrc_file` | `@MZ_FILE` | Открытый поток C FILE, поставляющий входные байты члена архива от текущей позиции. † |
| `max_size` | `mz_uint64` | Верхний предел числа байтов данных члена архива, читаемых из источника. † |
| `pFile_time` | `const: @MZ_TIME_T` | Необязательное время изменения, записываемое для нового члена архива. † |
| `pComment` | `const: @` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `user_extra_data_local` | `const: @char` | Дополнительные байты вызывающей стороны для локального заголовка члена архива. † |
| `user_extra_data_local_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_local`. † |
| `user_extra_data_central` | `const: @char` | Дополнительные байты вызывающей стороны для заголовка члена архива в центральном каталоге. † |
| `user_extra_data_central_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_central`. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_cfile ( mz_zip_archive * pZip , const char * pArchive_name , MZ_FILE * pSrc_file , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_cfile`](../archive.lm2#L9172):**

```lm2
archive.miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**Реализация C:** [miniz_zip.c:3925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3925)

Источник: [miniz_zip.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-408) · [LMX adapter: archive.lm2:9141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9141) · [miniz_zip.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-409) · [LMX adapter: archive.lm2:9141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9141)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_9c7988bc4af24edd"></a>
## `mz_zip_writer_add_file`

level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pSrc_filename` | `const: @char` | Путь исходного файла файловой системы, содержимое которого добавляется как член архива. † |
| `pComment` | `const: @` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Compression level (0–10; см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION и др.), объединённый побитовым OR с нулём или несколькими mz_zip_flags; либо MZ_DEFAULT_COMPRESSION. |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_file ( mz_zip_archive * pZip , const char * pArchive_name , const char * pSrc_filename , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_file`](../archive.lm2#L8827):**

```lm2
archive.miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
```

**Реализация C:** [miniz_zip.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3932)

Источник: [miniz_zip.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-405) · [LMX adapter: archive.lm2:8808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8808) · [miniz_zip.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-406) · [LMX adapter: archive.lm2:8808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8808) · [miniz_zip.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-405) · [LMX adapter: archive.lm2:8808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8808)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_f8f87816cfd0bfa6"></a>
## `mz_zip_writer_add_from_zip_reader`

Эта function полностью клонирует сжатые данные исходного файла (без повторного сжатия), а также его полное имя файла, дополнительные данные (она может добавлять или изменять field дополнительных данных локального заголовка zip64) и необязательный descriptor, следующий за сжатыми данными.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_from_zip_reader`](../archive.lm2#L9595):**

```lm2
archive.miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TODO: Эта функция теперь чертовски сложна из-за zip64, разделить ее?

</details>

**Реализация C:** [miniz_zip.c:4044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4044)

Источник: [miniz_zip.c:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4043) · [miniz_zip.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-415) · [LMX adapter: archive.lm2:9584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9584) · [miniz_zip.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-416) · [LMX adapter: archive.lm2:9584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9584)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_ad54bcfb5a8e1925"></a>
## `mz_zip_writer_add_mem`

level_and_flags — уровень сжатия (0-10, см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION, etc.) логически OR с нулевым или более mz_zip_flags или просто установленным на MZ_DEFAULT_COMPRESSION.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const: @` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `level_and_flags` | `mz_uint` | Compression level (0–10; см. MZ_BEST_SPEED, MZ_BEST_COMPRESSION и др.), объединённый побитовым OR с нулём или несколькими mz_zip_flags; либо MZ_DEFAULT_COMPRESSION. |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , mz_uint level_and_flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_mem`](../archive.lm2#L8967):**

```lm2
archive.miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TODO: pArchive_name  — это ужасное имя!

</details>

**Реализация C:** [miniz_zip.c:3081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3081)

Источник: [miniz_zip.c:3080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3080) · [miniz_zip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-385) · [LMX adapter: archive.lm2:8950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8950) · [miniz_zip.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-386) · [LMX adapter: archive.lm2:8950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8950) · [miniz_zip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-385) · [LMX adapter: archive.lm2:8950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8950)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)

<a id="scenario-miniz-memory-zip"></a>
**Записать и прочитать именованную запись ZIP в памяти**

Создадим ZIP без файлов на диске и положим в него запись config.txt с текстом «mode=offline». Затем откроем готовый архив как читатель и найдём запись по имени.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"

MinizMemoryZip:
    return: int
    run:
        []char:
            payload := "mode=offline"
            entryName := "config.txt\0"
            missingName := "missing.txt\0"
        archive.miniz\mz_zip_archive: writer reader
        standard.memset(@writer 0 sizeof(writer))
        standard.memset(@reader 0 sizeof(reader))
        zipData :@ 0
        zipSize :size_t 0
        if: archive.mz_zip_writer_init_heap(@writer 0 0) = 0
            return: 1
        ok :int archive.mz_zip_writer_add_mem(@writer @entryName[0] @payload[0] 12 9)
        if: ok != 0
            ok := archive.mz_zip_writer_finalize_heap_archive(@writer @zipData @zipSize)
        closed :int archive.mz_zip_writer_end(@writer)
        if: ok = 0 || closed = 0
            archive.mz_free(zipData)
            return: 1
        if: archive.mz_zip_reader_init_mem(@reader zipData zipSize 0) = 0
            archive.mz_free(zipData)
            return: 1
        index :int archive.mz_zip_reader_locate_file(@reader @entryName[0] 0 0)
        restored :[12]char
        ok := index >= 0
        if: ok != 0
            ok := archive.mz_zip_reader_extract_to_mem(@reader index @restored[0] 12 0)
        if: ok != 0
            ok := standard.memcmp(@restored[0] @payload[0] 12) = 0
        if: archive.mz_zip_reader_locate_file(@reader @missingName[0] 0 0) >= 0
            ok := 0
        closed := archive.mz_zip_reader_end(@reader)
        archive.mz_free(zipData)
        if: ok = 0 || closed = 0
            return: 1
        standard.puts("miniz-memory-zip: ok")
        return: 0
```

Прочитанные 12 байтов совпадают с исходным текстом; поиск отсутствующего имени возвращает отказ. Писатель, читатель и буфер архива освобождаются отдельно.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-memory-zip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_ef1b429c0f61b7f1"></a>
## `mz_zip_writer_add_mem_ex`

uncomp_size/uncomp_crc32 ar используется только в том случае, если указан flag MZ_ZIP_FLAG_COMPRESSED_DATA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const: @` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const: @` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `uncomp_size` | `mz_uint64` | Исходная несжатая длина в байтах, используемая при передаче уже сжатого входа. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 исходных несжатых байтов при передаче уже сжатого входа. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_mem_ex`](../archive.lm2#L8905):**

```lm2
archive.miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
```

**Реализация C:** [miniz_zip.c:3260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3260)

Источник: [miniz_zip.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-389) · [LMX adapter: archive.lm2:8880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8880) · [miniz_zip.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-390) · [LMX adapter: archive.lm2:8880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8880)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_c56c3269c554a3e3"></a>
## `mz_zip_writer_add_mem_ex_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `pBuf` | `const: @` | Входные байты члена архива; уже сжатые только при выборе MZ_ZIP_FLAG_COMPRESSED_DATA. † |
| `buf_size` | `size_t` | Число байтов, передаваемых во входном буфере члена архива. † |
| `pComment` | `const: @` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `uncomp_size` | `mz_uint64` | Исходная несжатая длина в байтах, используемая при передаче уже сжатого входа. † |
| `uncomp_crc32` | `mz_uint32` | CRC-32 исходных несжатых байтов при передаче уже сжатого входа. † |
| `last_modified` | `@MZ_TIME_T` | Необязательное время изменения члена архива, создаваемого из памяти. † |
| `user_extra_data_local` | `const: @char` | Дополнительные байты вызывающей стороны для локального заголовка члена архива. † |
| `user_extra_data_local_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_local`. † |
| `user_extra_data_central` | `const: @char` | Дополнительные байты вызывающей стороны для заголовка члена архива в центральном каталоге. † |
| `user_extra_data_central_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_central`. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex_v2 ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 , MZ_TIME_T * last_modified , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_mem_ex_v2`](../archive.lm2#L8945):**

```lm2
archive.miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**Реализация C:** [miniz_zip.c:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3266)

Источник: [miniz_zip.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-393) · [LMX adapter: archive.lm2:8910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8910)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_dc9aa06dd54011f6"></a>
## `mz_zip_writer_add_read_buf_callback`

Данные файла передаются через callback чтения. Пользователь mz_zip_writer_add_(c)file для непосредственного добавления файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pArchive_name` | `const: @char` | Имя члена внутри ZIP-архива, отдельное от пути исходного или выходного файла. † |
| `read_callback` | `mz_file_read_func` | Функция источника, читающая байты члена архива с запрошенного смещения в указанный буфер. † |
| `callback_opaque` | `@` | Контекст вызывающей стороны для функции чтения члена архива. † |
| `max_size` | `mz_uint64` | Верхний предел числа байтов данных члена архива, читаемых из источника. † |
| `pFile_time` | `const: @MZ_TIME_T` | Необязательное время изменения, записываемое для нового члена архива. † |
| `pComment` | `const: @` | Байты комментария, сохраняемые для нового члена архива. † |
| `comment_size` | `mz_uint16` | Длина комментария члена архива в байтах. † |
| `level_and_flags` | `mz_uint` | Уровень сжатия, объединённый с mz_zip_flags, включая уже сжатый вход и настройки имени или заголовка. † |
| `user_extra_data_local` | `const: @char` | Дополнительные байты вызывающей стороны для локального заголовка члена архива. † |
| `user_extra_data_local_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_local`. † |
| `user_extra_data_central` | `const: @char` | Дополнительные байты вызывающей стороны для заголовка члена архива в центральном каталоге. † |
| `user_extra_data_central_len` | `mz_uint` | Длина или размер данных, на которые ссылается `user_extra_data_central`. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_add_read_buf_callback ( mz_zip_archive * pZip , const char * pArchive_name , mz_file_read_func read_callback , void * callback_opaque , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_add_read_buf_callback`](../archive.lm2#L9006):**

```lm2
archive.miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**Реализация C:** [miniz_zip.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3552)

Источник: [miniz_zip.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-398) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972) · [miniz_zip.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-399) · [LMX adapter: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_20b479f72a9b9e72"></a>
## `mz_zip_writer_end`

Обратите внимание, что для того, чтобы архив был действительным, он *должен* быть финализирован перед завершением (эта function не сделает это за вас).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_end ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_end`](../archive.lm2#L10006):**

```lm2
archive.miniz\mz_zip_writer_end(input_pZip)
```

**Реализация C:** [miniz_zip.c:4519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4519)

Источник: [miniz_zip.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-428) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-429) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_70e24b1555acbb44"></a>
## `mz_zip_writer_finalize_archive`

Архив должен быть финализирован вручную путем вызова этой function, чтобы он был действительным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_finalize_archive ( mz_zip_archive * pZip )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_finalize_archive`](../archive.lm2#L10012):**

```lm2
archive.miniz\mz_zip_writer_finalize_archive(input_pZip)
```

**Реализация C:** [miniz_zip.c:4406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4406)

Источник: [miniz_zip.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-420) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979) · [miniz_zip.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-421) · [LMX adapter: archive.lm2:9979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9979)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_9aa063607a9573ca"></a>
## `mz_zip_writer_finalize_heap_archive`

Блок heap будет выделен с использованием callback alloc/realloc mz_zip_archive.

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

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_finalize_heap_archive`](../archive.lm2#L9610):**

```lm2
archive.miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
```

**Реализация C:** [miniz_zip.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4494)

Источник: [miniz_zip.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-424) · [LMX adapter: archive.lm2:9600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9600) · [miniz_zip.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-425) · [LMX adapter: archive.lm2:9600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9600)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_5d3c30f1d34ec896"></a>
## `mz_zip_writer_init`

Вывод является потоковым, т. е. file_ofs в mz_file_write_func всегда увеличивается только на n.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `existing_size` | `mz_uint64` | Начальная длина в байтах, уже существующая перед записью новых записей ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init ( mz_zip_archive * pZip , mz_uint64 existing_size )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init`](../archive.lm2#L9303):**

```lm2
archive.miniz\mz_zip_writer_init(input_pZip input_existing_size)
```

**Реализация C:** [miniz_zip.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2859)

Источник: [miniz_zip.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-361) · [LMX adapter: archive.lm2:9295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9295) · [miniz_zip.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-362) · [LMX adapter: archive.lm2:9295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9295)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_writer_init_cfile`](../archive.lm2#L9560):**

```lm2
archive.miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
```

**Реализация C:** [miniz_zip.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2966)

Источник: [miniz_zip.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-371) · [LMX adapter: archive.lm2:9551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9551)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_67c431d4531c4df0"></a>
## `mz_zip_writer_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Число байтов, резервируемых в начале перед записями членов ZIP. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_file`](../archive.lm2#L9085):**

```lm2
archive.miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
```

**Реализация C:** [miniz_zip.c:2914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2914)

Источник: [miniz_zip.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-369) · [LMX adapter: archive.lm2:9076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9076)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_99d878f08204a54f"></a>
## `mz_zip_writer_init_file_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `size_to_reserve_at_beginning` | `mz_uint64` | Число байтов, резервируемых в начале перед записями членов ZIP. † |
| `flags` | `mz_uint` | Настройки инициализации записи, включая принудительный ZIP64 и разрешение чтения результата. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_file_v2`](../archive.lm2#L9101):**

```lm2
archive.miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
```

**Реализация C:** [miniz_zip.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2919)

Источник: [miniz_zip.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-370) · [LMX adapter: archive.lm2:9090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9090)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_d5809562365996a8"></a>
## `mz_zip_writer_init_from_reader`

архив завершен, центральный каталог файла будет удален.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader ( mz_zip_archive * pZip , const char * pFilename )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_from_reader`](../archive.lm2#L8803):**

```lm2
archive.miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
```

**Реализация C:** [miniz_zip.c:3075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3075)

Источник: [miniz_zip.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-379) · [LMX adapter: archive.lm2:8795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8795) · [miniz_zip.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-380) · [LMX adapter: archive.lm2:8795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8795)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_f3820213b9243617"></a>
## `mz_zip_writer_init_from_reader_v2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |
| `pFilename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `flags` | `mz_uint` | Настройки инициализации записи, включая принудительный ZIP64 и разрешение чтения результата. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`mz_zip_writer_init_from_reader_v2`](../archive.lm2#L9040):**

```lm2
archive.miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
```

**Реализация C:** [miniz_zip.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2987)

Источник: [miniz_zip.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-381) · [LMX adapter: archive.lm2:9031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9031)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_writer_init_heap`](../archive.lm2#L9623):**

```lm2
archive.miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
```

**Реализация C:** [miniz_zip.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2892)

Источник: [miniz_zip.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-365) · [LMX adapter: archive.lm2:9615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9615)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_writer_init_heap_v2`](../archive.lm2#L9638):**

```lm2
archive.miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
```

**Реализация C:** [miniz_zip.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2864)

Источник: [miniz_zip.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-366) · [LMX adapter: archive.lm2:9628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9628)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`mz_zip_writer_init_v2`](../archive.lm2#L9317):**

```lm2
archive.miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
```

**Реализация C:** [miniz_zip.c:2810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2810)

Источник: [miniz_zip.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-363) · [LMX adapter: archive.lm2:9308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9308)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_0719b95f14a76238"></a>
## `mz_zip_zero_struct`

Важно: это необходимо сделать перед передачей структуры в любую function mz_zip.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pZip` | `@mz_zip_archive` | Объект ZIP-архива и состояние его чтения или записи. † |

```c
MINIZ_EXPORT void mz_zip_zero_struct ( mz_zip_archive * pZip )
```

**Нативный результат:** `void`.

**Форма вызова [`mz_zip_zero_struct`](../archive.lm2#L10102):**

```lm2
archive.miniz\mz_zip_zero_struct(input_pZip)
```

**Реализация C:** [miniz_zip.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-959)

Источник: [miniz_zip.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-238) · [LMX adapter: archive.lm2:10097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10097) · [miniz_zip.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-239) · [LMX adapter: archive.lm2:10097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10097)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_0b5571d1266fa001"></a>
## `tdefl_compress`

Сжимает блок данных, используя как можно большую часть указанного input buffer и записывая как можно больше сжатых данных в указанный output buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |
| `pIn_buf` | `const: @` | Несжатые входные байты, обрабатываемые компрессором DEFLATE. † |
| `pIn_buf_size` | `@size_t` | Длина или размер данных, на которые ссылается `pIn_buf`. † |
| `pOut_buf` | `@` | Буфер назначения сжатых байтов, когда выходная функция не настроена. † |
| `pOut_buf_size` | `@size_t` | Длина или размер данных, на которые ссылается `pOut_buf`. † |
| `flush` | `tdefl_flush` | Режим TDEFL: продолжение входа, синхронизация, сброс истории либо завершение потока. † |

**Тип результата LMX:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress ( tdefl_compressor * d , const void * pIn_buf , size_t * pIn_buf_size , void * pOut_buf , size_t * pOut_buf_size , tdefl_flush flush )
```

**Нативный результат:** `tdefl_status`.

**Форма вызова [`tdefl_compress`](../archive.lm2#L9677):**

```lm2
archive.miniz\tdefl_compress(input_d input_pIn_buf input_pIn_buf_size input_pOut_buf input_pOut_buf_size input_flush)
```

**Реализация C:** [miniz_tdef.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1266)

Источник: [miniz_tdef.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-171) · [LMX adapter: archive.lm2:9658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9658) · [miniz_tdef.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-172) · [LMX adapter: archive.lm2:9658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9658)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_d0fc3ca227724ffa"></a>
## `tdefl_compress_buffer`

tdefl_compress_buffer() всегда использует весь input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@tdefl_compressor` | Состояние компрессора DEFLATE с историей LZ, хеш-цепочками, таблицами Хаффмана, накопителем битов и выходной функцией. † |
| `pIn_buf` | `const: @` | Несжатые входные байты, обрабатываемые компрессором DEFLATE. † |
| `in_buf_size` | `size_t` | Число несжатых входных байтов; функция с выходным обработчиком потребляет их полностью. † |
| `flush` | `tdefl_flush` | Режим TDEFL: продолжение входа, синхронизация, сброс истории либо завершение потока. † |

**Тип результата LMX:** `tdefl_status`.

```c
MINIZ_EXPORT tdefl_status tdefl_compress_buffer ( tdefl_compressor * d , const void * pIn_buf , size_t in_buf_size , tdefl_flush flush )
```

**Нативный результат:** `tdefl_status`.

**Форма вызова [`tdefl_compress_buffer`](../archive.lm2#L9696):**

```lm2
archive.miniz\tdefl_compress_buffer(input_d input_pIn_buf input_in_buf_size input_flush)
```

**Реализация C:** [miniz_tdef.c:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1334)

Источник: [miniz_tdef.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-175) · [LMX adapter: archive.lm2:9682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9682) · [miniz_tdef.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-176) · [LMX adapter: archive.lm2:9682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9682)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_62a1477e58e0e8d6"></a>
## `tdefl_compress_mem_to_heap`

Вызывающий должен free() заблокировать возвращенный блок, когда он больше не нужен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrc_buf` | `const: @` | Указатель на исходный блок для сжатия; 1-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `src_buf_len` | `size_t` | Размер исходного блока для сжатия; 2-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `pOut_len` | `@size_t` | Получает размер выделенного сжатого результата в байтах. † |
| `flags` | `int` | Максимальное число probes match finder (по умолчанию 128), объединённое побитовым OR с перечисленными flags. Большее число probes замедляет работу, но повышает степень сжатия. |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * tdefl_compress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`tdefl_compress_mem_to_heap`](../archive.lm2#L8506):**

```lm2
archive.miniz\tdefl_compress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

**Реализация C:** [miniz_tdef.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1433)

Источник: [miniz_tdef.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-55) · [LMX adapter: archive.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8491) · [miniz_tdef.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-56) · [LMX adapter: archive.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8491) · [miniz_tdef.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-51) · [LMX adapter: archive.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8491) · [miniz_tdef.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-50) · [LMX adapter: archive.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8491)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)

<a id="scenario-miniz-raw-deflate"></a>
**Сжать поток DEFLATE без контейнера**

Сожмём 256 байтов чередующегося узора в сырой поток DEFLATE: без заголовка zlib и без ZIP-каталога.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"

MinizRawDeflate:
    return: int
    run:
        [256]uchar: input restored
        i :size_t 0
        while: i < 256
            input[i] := 0xaa
            if: i % 2 != 0
                input[i] := 0x55
            i += 1
        packedSize :size_t 0
        packed :@ archive.tdefl_compress_mem_to_heap(@input[0] 256 @packedSize 128)
        if: packed = 0
            return: 1
        decoded :size_t archive.tinfl_decompress_mem_to_mem(@restored[0] 256 packed packedSize 0)
        archive.mz_free(packed)
        if: decoded != 256 || standard.memcmp(@input[0] @restored[0] 256) != 0
            return: 1
        standard.puts("miniz-raw-deflate: ok")
        return: 0
```

Низкоуровневый декодер восстанавливает ровно 256 исходных байтов. Выделенный кодировщиком буфер освобождается через mz_free.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_ac070b74ea31a6c0"></a>
## `tdefl_compress_mem_to_mem`

Возвращает 0 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut_buf` | `@` | Буфер назначения для сжатого потока DEFLATE или zlib. † |
| `out_buf_len` | `size_t` | Вместимость буфера сжатого результата в байтах. † |
| `pSrc_buf` | `const: @` | Исходные несжатые байты для кодирования. † |
| `src_buf_len` | `size_t` | Число исходных несжатых байтов. † |
| `flags` | `int` | Настройки TDEFL, объединяющие интенсивность поиска по словарю с обрамлением zlib, контрольной суммой и выбором разбора или кодов Хаффмана. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t tdefl_compress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tdefl_compress_mem_to_mem`](../archive.lm2#L8766):**

```lm2
archive.miniz\tdefl_compress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

**Реализация C:** [miniz_tdef.c:1448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1448)

Источник: [miniz_tdef.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-59) · [LMX adapter: archive.lm2:8751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8751) · [miniz_tdef.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-60) · [LMX adapter: archive.lm2:8751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8751)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_f3be2dd189ecc18e"></a>
## `tdefl_compress_mem_to_output`

tdefl_compress_mem_to_output() сжимает блок в output stream. Вышеупомянутые помощники используют эту function внутренне.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pBuf` | `const: @` | Исходные несжатые байты для кодирования. † |
| `buf_len` | `size_t` | Число исходных несжатых байтов. † |
| `pPut_buf_func` | `tdefl_put_buf_func_ptr` | Функция приёмника сжатых блоков, возвращающая признак успешного приёма байтов. † |
| `pPut_buf_user` | `@` | Контекст вызывающей стороны, передаваемый без изменений функции приёма сжатых данных. † |
| `flags` | `int` | Настройки TDEFL, объединяющие интенсивность поиска по словарю с обрамлением zlib, контрольной суммой и выбором разбора или кодов Хаффмана. † |

**Тип результата LMX:** `mz_bool`.

```c
MINIZ_EXPORT mz_bool tdefl_compress_mem_to_output ( const void * pBuf , size_t buf_len , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Нативный результат:** `mz_bool`.

**Форма вызова [`tdefl_compress_mem_to_output`](../archive.lm2#L8540):**

```lm2
archive.miniz\tdefl_compress_mem_to_output(input_pBuf input_buf_len input_pPut_buf_func input_pPut_buf_user input_flags)
```

**Реализация C:** [miniz_tdef.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1386)

Источник: [miniz_tdef.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-78) · [LMX adapter: archive.lm2:8523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8523) · [miniz_tdef.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-79) · [LMX adapter: archive.lm2:8523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8523)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_3322e95e25579dd6"></a>
## `tdefl_compressor_alloc`

размер structure и механизм распределения.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@tdefl_compressor`.

```c
MINIZ_EXPORT tdefl_compressor * tdefl_compressor_alloc ( void )
```

**Нативный результат:** `tdefl_compressor *`.

**Форма вызова [`tdefl_compressor_alloc`](../archive.lm2#L9944):**

```lm2
archive.miniz\tdefl_compressor_alloc()
```

**Реализация C:** [miniz_tdef.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1583)

Источник: [miniz_tdef.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-190) · [LMX adapter: archive.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9938) · [miniz_tdef.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-191) · [LMX adapter: archive.lm2:9938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9938)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`tdefl_compressor_free`](../archive.lm2#L10143):**

```lm2
archive.miniz\tdefl_compressor_free(input_pComp)
```

**Реализация C:** [miniz_tdef.c:1588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1588)

Источник: [miniz_tdef.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-192) · [LMX adapter: archive.lm2:10138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10138)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_fe101b284fd175d5"></a>
## `tdefl_create_comp_flags_from_zip_params`

стратегия может быть либо MZ_DEFAULT_STRATEGY, MZ_FILTERED, MZ_HUFFMAN_ONLY, MZ_RLE, , либо MZ_FIXED.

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

**Нативный результат:** `mz_uint`.

**Форма вызова [`tdefl_create_comp_flags_from_zip_params`](../archive.lm2#L8307):**

```lm2
archive.miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
```

<details>
<summary>Подробности из документации библиотеки</summary>

уровень на самом деле может варьироваться от [0,10] (10  — это максимальный уровень "hidden", где нам нужно немного больше сжатия, и это нормально, если пропускная способность для некоторых файлов резко упадет).

</details>

**Реализация C:** [miniz_tdef.c:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1462)

Источник: [miniz_tdef.c:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1461) · [miniz_tdef.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-184) · [LMX adapter: archive.lm2:8297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8297) · [miniz_tdef.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-185) · [LMX adapter: archive.lm2:8297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8297)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`tdefl_get_adler32`](../archive.lm2#L10124):**

```lm2
archive.miniz\tdefl_get_adler32(input_d)
```

<a id="worked-capi_f35053ed03415d0f"></a>
**Пример на LMX · `tdefl_get_adler32`**

Соберём входные данные для `tdefl_get_adler32` в одном описании метода.

```lm2
ReadTdeflGetAdler32:
    d :@archive.miniz\tdefl_compressor
    return: archive.miniz\mz_uint32
    run:
        return: archive.miniz\tdefl_get_adler32(d)
```

При вызове `run` получим значение типа `mz_uint32`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [miniz_tdef.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1381)

Источник: [miniz_tdef.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-179) · [LMX adapter: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

[По теме: Как checksum и CRC замечают повреждения данных](../../../../html/read.html?doc=html/reading/checksums.ru.md&lang=ru)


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

**Форма вызова [`tdefl_get_prev_return_status`](../archive.lm2#L10134):**

```lm2
archive.miniz\tdefl_get_prev_return_status(input_d)
```

**Реализация C:** [miniz_tdef.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1376)

Источник: [miniz_tdef.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-178) · [LMX adapter: archive.lm2:10128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10128)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`tdefl_init`](../archive.lm2#L9714):**

```lm2
archive.miniz\tdefl_init(input_d input_pPut_buf_func input_pPut_buf_user input_flags)
```

**Реализация C:** [miniz_tdef.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1340)

Источник: [miniz_tdef.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-168) · [LMX adapter: archive.lm2:9701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9701) · [miniz_tdef.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-169) · [LMX adapter: archive.lm2:9701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9701)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_8874763e3c9bfeae"></a>
## `tdefl_write_image_to_png_file_in_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pImage` | `const: @` | Входные пиксели с плотно упакованными 8-битными каналами: w × num_chans байтов на строку. † |
| `w` | `int` | Ширина изображения в пикселях. † |
| `h` | `int` | Высота изображения в пикселях. † |
| `num_chans` | `int` | Число каналов пикселя: 1 — серый, 2 — серый с альфа-каналом, 3 — RGB, 4 — RGBA. † |
| `pLen_out` | `@size_t` | Получает длину закодированного PNG-файла в байтах. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out )
```

**Нативный результат:** `void *`.

**Форма вызова [`tdefl_write_image_to_png_file_in_memory`](../archive.lm2#L8426):**

```lm2
archive.miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
```

**Реализация C:** [miniz_tdef.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1573)

Источник: [miniz_tdef.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-73) · [LMX adapter: archive.lm2:8415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8415)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_cb266e447308f882"></a>
## `tdefl_write_image_to_png_file_in_memory_ex`

Вызывающий должен mz_free() вернуть блок heap (который обычно больше *pLen_out), когда он больше не нужен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pImage` | `const: @` | Входные пиксели с плотно упакованными 8-битными каналами: w × num_chans байтов на строку. † |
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

**Нативный результат:** `void *`.

**Форма вызова [`tdefl_write_image_to_png_file_in_memory_ex`](../archive.lm2#L8448):**

```lm2
archive.miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Простая function записи PNG от Алекса Эванса, 2011. Выпущено в общественное достояние: https://gist.github.com/908299,. Дополнительный context: http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.. На самом деле это модификация исходного кода Алекса, поэтому файлы PNG, сгенерированные этой function, проходят проверку pngcheck.

</details>

**Реализация C:** [miniz_tdef.c:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1490)

Источник: [miniz_tdef.c:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1487) · [miniz_tdef.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-71) · [LMX adapter: archive.lm2:8431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8431) · [miniz_tdef.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-72) · [LMX adapter: archive.lm2:8431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8431)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_226335b40e2a1184"></a>
## `tinfl_decompress`

Это универсальный API, т. е. его можно использовать в качестве строительного блока для создания любого желаемого более высокого уровня декомпрессии API. В предельном случае его можно вызывать один раз для каждого ввода или вывода byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@tinfl_decompressor` | Состояние распаковки с позицией битового буфера, таблицами декодирования Хаффмана, расстояниями словаря и контрольной суммой. † |
| `pIn_buf_next` | `const: @mz_uint8` | Следующие сжатые входные байты потока DEFLATE или zlib. † |
| `pIn_buf_size` | `@size_t` | Число доступных входных байтов на входе; получает число потреблённых байтов. † |
| `pOut_buf_start` | `@mz_uint8` | Начало выходной памяти и словаря для разрешения обратных ссылок DEFLATE. † |
| `pOut_buf_next` | `@mz_uint8` | Следующая позиция записи в выходном буфере и словаре. † |
| `pOut_buf_size` | `@size_t` | Число доступных для записи выходных байтов на входе; получает число произведённых байтов. † |
| `decomp_flags` | `const: mz_uint32` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `tinfl_status`.

```c
MINIZ_EXPORT tinfl_status tinfl_decompress ( tinfl_decompressor * r , const mz_uint8 * pIn_buf_next , size_t * pIn_buf_size , mz_uint8 * pOut_buf_start , mz_uint8 * pOut_buf_next , size_t * pOut_buf_size , const mz_uint32 decomp_flags )
```

**Нативный результат:** `tinfl_status`.

**Форма вызова [`tinfl_decompress`](../archive.lm2#L9740):**

```lm2
archive.miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
```

**Реализация C:** [miniz_tinfl.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-187)

Источник: [miniz_tinfl.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-103) · [LMX adapter: archive.lm2:9719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9719) · [miniz_tinfl.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-104) · [LMX adapter: archive.lm2:9719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9719)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_b0f0f190f13e9c21"></a>
## `tinfl_decompress_mem_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pIn_buf` | `const: @` | Следующие сжатые входные байты потока DEFLATE или zlib. † |
| `pIn_buf_size` | `@size_t` | Длина или размер данных, на которые ссылается `pIn_buf`. † |
| `pPut_buf_func` | `tinfl_put_buf_func_ptr` | Функция приёмника распакованных блоков из внутреннего выходного буфера. † |
| `pPut_buf_user` | `@` | Контекст вызывающей стороны, без изменений передаваемый функции приёма распакованных данных. † |
| `flags` | `int` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `int`.

```c
MINIZ_EXPORT int tinfl_decompress_mem_to_callback ( const void * pIn_buf , size_t * pIn_buf_size , tinfl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`tinfl_decompress_mem_to_callback`](../archive.lm2#L8468):**

```lm2
archive.miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
```

**Реализация C:** [miniz_tinfl.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-729)

Источник: [miniz_tinfl.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-42) · [LMX adapter: archive.lm2:8453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8453)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_09ce39c7fe43d743"></a>
## `tinfl_decompress_mem_to_heap`

Вызывающий должен вызвать mz_free() для возвращенного блока, когда он больше не нужен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSrc_buf` | `const: @` | Указатель на исходные данные Deflate или zlib для распаковки; 1-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `src_buf_len` | `size_t` | Размер исходных данных Deflate или zlib для распаковки; 2-й параметр группы `pSrc_buf, src_buf_len` (указатель и размер). |
| `pOut_len` | `@size_t` | Получает длину распакованного результата в байтах. † |
| `flags` | `int` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `@`.

```c
MINIZ_EXPORT void * tinfl_decompress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )
```

**Нативный результат:** `void *`.

**Форма вызова [`tinfl_decompress_mem_to_heap`](../archive.lm2#L8518):**

```lm2
archive.miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вспомогательные function более высокого уровня.

</details>

**Реализация C:** [miniz_tinfl.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-682)

Источник: [miniz_tinfl.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-681) · [miniz_tinfl.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-31) · [LMX adapter: archive.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8491) · [miniz_tinfl.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-32) · [LMX adapter: archive.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8491) · [miniz_tinfl.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-27) · [LMX adapter: archive.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8491)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_5dc36e2519671f9d"></a>
## `tinfl_decompress_mem_to_mem`

Возвращает TINFL_DECOMPRESS_MEM_TO_MEM_FAILED в случае неудачи или количество byte, записанных в случае успеха.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pOut_buf` | `@` | Буфер назначения распакованных байтов. † |
| `out_buf_len` | `size_t` | Вместимость буфера распакованного результата в байтах. † |
| `pSrc_buf` | `const: @` | Входные байты сжатого потока DEFLATE или zlib. † |
| `src_buf_len` | `size_t` | Размер сжатого входа в байтах. † |
| `flags` | `int` | Настройки TINFL: обрамление zlib, наличие дальнейшего входа, кольцевой выходной буфер и вычисление Adler-32. † |

**Тип результата LMX:** `size_t`.

```c
MINIZ_EXPORT size_t tinfl_decompress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )
```

**Нативный результат:** `size_t`.

**Форма вызова [`tinfl_decompress_mem_to_mem`](../archive.lm2#L8777):**

```lm2
archive.miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

**Реализация C:** [miniz_tinfl.c:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-720)

Источник: [miniz_tinfl.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-35) · [LMX adapter: archive.lm2:8751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8751) · [miniz_tinfl.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-37) · [LMX adapter: archive.lm2:8751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8751)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_1e8a58f36d12c21b"></a>
## `tinfl_decompressor_alloc`

размер structure и механизм распределения.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@tinfl_decompressor`.

```c
MINIZ_EXPORT tinfl_decompressor * tinfl_decompressor_alloc ( void )
```

**Нативный результат:** `tinfl_decompressor *`.

**Форма вызова [`tinfl_decompressor_alloc`](../archive.lm2#L9953):**

```lm2
archive.miniz\tinfl_decompressor_alloc()
```

**Реализация C:** [miniz_tinfl.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-760)

Источник: [miniz_tinfl.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-50) · [LMX adapter: archive.lm2:9947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9947) · [miniz_tinfl.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-51) · [LMX adapter: archive.lm2:9947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9947)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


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

**Форма вызова [`tinfl_decompressor_free`](../archive.lm2#L10153):**

```lm2
archive.miniz\tinfl_decompressor_free(input_pDecomp)
```

**Реализация C:** [miniz_tinfl.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-768)

Источник: [miniz_tinfl.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-52) · [LMX adapter: archive.lm2:10148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10148)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_604230d50754f693"></a>
## `uncompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `source_len` | `mz_ulong` | Размер сжатого входа в байтах. † |

**Тип результата LMX:** `int`.

```c
static int uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )
```

**Нативный результат:** `int`.

**Форма вызова [`uncompress`](../archive.lm2#L9782):**

```lm2
archive.miniz\uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация в заголовке:** [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745)

Источник: [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [LMX adapter: archive.lm2:9745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9745)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_33dafdf976016d37"></a>
## `uncompress2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `@uchar` | Целевое хранилище результата операции. † |
| `pDest_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pDest`. † |
| `pSource` | `const: @uchar` | Исходные данные операции. † |
| `pSource_len` | `@mz_ulong` | Длина или размер данных, на которые ссылается `pSource`. † |

**Тип результата LMX:** `int`.

```c
static int uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )
```

**Нативный результат:** `int`.

**Форма вызова [`uncompress2`](../archive.lm2#L9835):**

```lm2
archive.miniz\uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

**Реализация в заголовке:** [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [LMX adapter: archive.lm2:9816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9816)

Источник: [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [LMX adapter: archive.lm2:9816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9816)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)


<a id="method-capi_60cab15d4f2f811e"></a>
## `zError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код состояния miniz/zlib для преобразования в строку ошибки. † |

**Тип результата LMX:** `const: @char`.

```c
static const char * zError ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`zError`](../archive.lm2#L8293):**

```lm2
archive.miniz\zError(input_err)
```

**Реализация в заголовке:** [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [LMX adapter: archive.lm2:8282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8282)

Источник: [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [LMX adapter: archive.lm2:8282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8282)

[По теме: Как lossless и lossy compression уменьшают данные](../../../../html/read.html?doc=html/reading/compression.ru.md&lang=ru)
