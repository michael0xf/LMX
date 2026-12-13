# systems:miniz — справка по методам

Закреплённая версия исходников: `3.1.2`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `mz_crc32`

Проверим CRC-32 перед упаковкой девяти байтов ASCII `123456789`. Начальное значение для новой последовательности равно нулю.

```lm2
ZipChecksum:
    const: @uchar: bytes
    return: archive\miniz\mz_ulong
    run:
        archive\miniz\mz_ulong: initial := 0
        size_t: count := 9
        return: archive\miniz\mz_crc32(initial bytes count)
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

**Форма вызова [`adler32`](../archive.lm2#L9002):**

```lm2
archive\miniz\adler32(input_adler input_ptr input_buf_len)
```

**Реализация в заголовке:** [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583) · [Адаптер LMX: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8992)

Источник: [miniz.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583) · [Адаптер LMX: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8992)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:583 (miniz: adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583) · [Адаптер LMX: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8992)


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

**Форма вызова [`compress`](../archive.lm2#L10058):**

```lm2
archive\miniz\compress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация в заголовке:** [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

Источник: [miniz.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:526 (miniz: compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)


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

**Форма вызова [`compress2`](../archive.lm2#L10103):**

```lm2
archive\miniz\compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

**Реализация в заголовке:** [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [Адаптер LMX: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

Источник: [miniz.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [Адаптер LMX: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:530 (miniz: compress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [Адаптер LMX: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)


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

**Форма вызова [`compressBound`](../archive.lm2#L10330):**

```lm2
archive\miniz\compressBound(input_source_len)
```

**Реализация в заголовке:** [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [Адаптер LMX: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

Источник: [miniz.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [Адаптер LMX: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:534 (miniz: compressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [Адаптер LMX: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)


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

**Форма вызова [`crc32`](../archive.lm2#L9025):**

```lm2
archive\miniz\crc32(input_crc input_ptr input_buf_len)
```

**Реализация в заголовке:** [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578) · [Адаптер LMX: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9015)

Источник: [miniz.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578) · [Адаптер LMX: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9015)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:578 (miniz: crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578) · [Адаптер LMX: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9015)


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

**Форма вызова [`deflate`](../archive.lm2#L8856):**

```lm2
archive\miniz\deflate(input_pStream input_flush)
```

**Реализация в заголовке:** [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

Источник: [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:514 (miniz: deflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)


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

**Форма вызова [`deflateBound`](../archive.lm2#L8979):**

```lm2
archive\miniz\deflateBound(input_pStream input_source_len)
```

**Реализация в заголовке:** [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [Адаптер LMX: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

Источник: [miniz.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [Адаптер LMX: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:522 (miniz: deflateBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [Адаптер LMX: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)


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

**Форма вызова [`deflateEnd`](../archive.lm2#L10195):**

```lm2
archive\miniz\deflateEnd(input_pStream)
```

**Реализация в заголовке:** [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

Источник: [miniz.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:518 (miniz: deflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`deflateInit`](../archive.lm2#L8906):**

```lm2
archive\miniz\deflateInit(input_pStream input_level)
```

**Реализация в заголовке:** [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

Источник: [miniz.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-501) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896) · [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896) · [miniz.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896) · [miniz.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-359) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:502 (miniz: deflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)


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

**Форма вызова [`deflateInit2`](../archive.lm2#L8953):**

```lm2
archive\miniz\deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

**Реализация в заголовке:** [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [Адаптер LMX: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

Источник: [miniz.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [Адаптер LMX: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:506 (miniz: deflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [Адаптер LMX: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)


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

**Форма вызова [`deflateReset`](../archive.lm2#L10200):**

```lm2
archive\miniz\deflateReset(input_pStream)
```

**Реализация в заголовке:** [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

Источник: [miniz.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:510 (miniz: deflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`inflate`](../archive.lm2#L8868):**

```lm2
archive\miniz\inflate(input_pStream input_flush)
```

**Реализация в заголовке:** [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

Источник: [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-424) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:557 (miniz: inflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)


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

**Форма вызова [`inflateEnd`](../archive.lm2#L10205):**

```lm2
archive\miniz\inflateEnd(input_pStream)
```

**Реализация в заголовке:** [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-562) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

Источник: [miniz.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-562) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:562 (miniz: inflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-562) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`inflateInit`](../archive.lm2#L10211):**

```lm2
archive\miniz\inflateInit(input_pStream)
```

**Реализация в заголовке:** [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-542) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

Источник: [miniz.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-541) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-542) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:542 (miniz: inflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-542) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`inflateInit2`](../archive.lm2#L8926):**

```lm2
archive\miniz\inflateInit2(input_pStream input_window_bits)
```

**Реализация в заголовке:** [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-547) · [Адаптер LMX: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8919)

Источник: [miniz.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-547) · [Адаптер LMX: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8919)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:547 (miniz: inflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-547) · [Адаптер LMX: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8919)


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

**Форма вызова [`inflateReset`](../archive.lm2#L10216):**

```lm2
archive\miniz\inflateReset(input_pStream)
```

**Реализация в заголовке:** [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-552) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

Источник: [miniz.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-552) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:552 (miniz: inflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-552) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`miniz_def_alloc_func`](../archive.lm2#L9092):**

```lm2
archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
```

**Реализация C:** [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

Источник: [miniz_common.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-80) · [Адаптер LMX: archive.lm2:9084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9084) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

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

**Форма вызова [`miniz_def_free_func`](../archive.lm2#L10457):**

```lm2
archive\miniz\miniz_def_free_func(input_opaque input_address)
```

**Реализация C:** [miniz.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-171)

Источник: [miniz_common.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-81) · [Адаптер LMX: archive.lm2:10452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10452) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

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

**Форма вызова [`miniz_def_realloc_func`](../archive.lm2#L9048):**

```lm2
archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
```

**Реализация C:** [miniz.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-176)

Источник: [miniz_common.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-82) · [Адаптер LMX: archive.lm2:9039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9039) · [miniz.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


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

**Форма вызова [`mz_adler32`](../archive.lm2#L9011):**

```lm2
archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------- API в стиле zlib

</details>

**Реализация C:** [miniz.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-40)

Источник: [miniz.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-38) · [miniz.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8992) · [miniz.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-250) · [Адаптер LMX: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8992)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:250 (miniz: mz_adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-250) · [Адаптер LMX: archive.lm2:8992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8992)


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

**Форма вызова [`mz_compress`](../archive.lm2#L10067):**

```lm2
archive\miniz\mz_compress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация C:** [miniz.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-348)

Источник: [miniz.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047) · [miniz.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-402) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:402 (miniz: mz_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-402) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)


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

**Форма вызова [`mz_compress2`](../archive.lm2#L10113):**

```lm2
archive\miniz\mz_compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
```

**Реализация C:** [miniz.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-318)

Источник: [miniz.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-403) · [Адаптер LMX: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:403 (miniz: mz_compress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-403) · [Адаптер LMX: archive.lm2:10089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)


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

**Форма вызова [`mz_compressBound`](../archive.lm2#L10337):**

```lm2
archive\miniz\mz_compressBound(input_source_len)
```

**Реализация C:** [miniz.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-353)

Источник: [miniz.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-405) · [Адаптер LMX: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325) · [miniz.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:406 (miniz: mz_compressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)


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

**Форма вызова [`mz_crc32`](../archive.lm2#L9034):**

```lm2
archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
```

**Реализация C — варианты исходников:** [miniz.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-70) · [miniz.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-95)

Источник: [miniz.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-253) · [Адаптер LMX: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9015) · [miniz.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-254) · [Адаптер LMX: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9015)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:254 (miniz: mz_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-254) · [Адаптер LMX: archive.lm2:9015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9015)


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

**Форма вызова [`mz_deflate`](../archive.lm2#L8878):**

```lm2
archive\miniz\mz_deflate(input_pStream input_flush)
```

**Реализация C:** [miniz.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-241)

Источник: [miniz.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:389 (miniz: mz_deflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)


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

**Форма вызова [`mz_deflateBound`](../archive.lm2#L8987):**

```lm2
archive\miniz\mz_deflateBound(input_pStream input_source_len)
```

**Реализация C:** [miniz.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-311)

Источник: [miniz.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-397) · [Адаптер LMX: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972) · [miniz.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-398) · [Адаптер LMX: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:398 (miniz: mz_deflateBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-398) · [Адаптер LMX: archive.lm2:8972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)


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

**Форма вызова [`mz_deflateEnd`](../archive.lm2#L10222):**

```lm2
archive\miniz\mz_deflateEnd(input_pStream)
```

<a id="worked-capi_fd55cfad963f3f8e"></a>
**Пример на LMX · `mz_deflateEnd`**

Сверим ответ `mz_deflateEnd` с контрольным значением `expected` того же типа.

```lm2
int: observed := archive\miniz\mz_deflateEnd(pStream), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [miniz.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-299)

Источник: [miniz.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-394) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:395 (miniz: mz_deflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`mz_deflateInit`](../archive.lm2#L8915):**

```lm2
archive\miniz\mz_deflateInit(input_pStream input_level)
```

**Реализация C:** [miniz.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-191)

Источник: [miniz.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-366) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896) · [miniz.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-367) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896) · [miniz.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-359) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:367 (miniz: mz_deflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-367) · [Адаптер LMX: archive.lm2:8896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)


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

**Форма вызова [`mz_deflateInit2`](../archive.lm2#L8967):**

```lm2
archive\miniz\mz_deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
```

**Реализация C:** [miniz.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-196)

Источник: [miniz.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-373) · [Адаптер LMX: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939) · [miniz.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:374 (miniz: mz_deflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:8939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)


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

**Форма вызова [`mz_deflateReset`](../archive.lm2#L10229):**

```lm2
archive\miniz\mz_deflateReset(input_pStream)
```

**Реализация C:** [miniz.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-232)

Источник: [miniz.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-376) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-377) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:377 (miniz: mz_deflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-377) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`mz_error`](../archive.lm2#L8590):**

```lm2
archive\miniz\mz_error(input_err)
```

**Реализация C:** [miniz.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-599)

Источник: [miniz.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-447) · [Адаптер LMX: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584) · [miniz.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-448) · [Адаптер LMX: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:448 (miniz: mz_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-448) · [Адаптер LMX: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)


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

**Форма вызова [`mz_free`](../archive.lm2#L10468):**

```lm2
archive\miniz\mz_free(input_p)
```

**Реализация C:** [miniz.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-161)

Источник: [miniz.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-245) · [Адаптер LMX: archive.lm2:10461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10461) · [miniz.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-246) · [Адаптер LMX: archive.lm2:10461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10461)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:246 (miniz: mz_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-246) · [Адаптер LMX: archive.lm2:10461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10461)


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

**Форма вызова [`mz_inflate`](../archive.lm2#L8892):**

```lm2
archive\miniz\mz_inflate(input_pStream input_flush)
```

**Реализация C:** [miniz.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-438)

Источник: [miniz.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-435) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-436) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-424) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:436 (miniz: mz_inflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-436) · [Адаптер LMX: archive.lm2:8847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)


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

**Форма вызова [`mz_inflateEnd`](../archive.lm2#L10235):**

```lm2
archive\miniz\mz_inflateEnd(input_pStream)
```

<a id="worked-capi_9709811cc931661c"></a>
**Пример на LMX · `mz_inflateEnd`**

Сверим ответ `mz_inflateEnd` с контрольным значением `expected` того же типа.

```lm2
int: observed := archive\miniz\mz_inflateEnd(pStream), matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [miniz.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-550)

Источник: [miniz.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-438) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-439) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:439 (miniz: mz_inflateEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-439) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`mz_inflateInit`](../archive.lm2#L10241):**

```lm2
archive\miniz\mz_inflateInit(input_pStream)
```

**Реализация C:** [miniz.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-407)

Источник: [miniz.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-412) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-413) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:413 (miniz: mz_inflateInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-413) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`mz_inflateInit2`](../archive.lm2#L8934):**

```lm2
archive\miniz\mz_inflateInit2(input_pStream input_window_bits)
```

**Реализация C:** [miniz.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-371)

Источник: [miniz.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-416) · [Адаптер LMX: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8919) · [miniz.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-417) · [Адаптер LMX: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8919)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:417 (miniz: mz_inflateInit2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-417) · [Адаптер LMX: archive.lm2:8919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8919)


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

**Форма вызова [`mz_inflateReset`](../archive.lm2#L10248):**

```lm2
archive\miniz\mz_inflateReset(input_pStream)
```

**Реализация C:** [miniz.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-412)

Источник: [miniz.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-419) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-420) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:420 (miniz: mz_inflateReset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-420) · [Адаптер LMX: archive.lm2:10190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)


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

**Форма вызова [`mz_uncompress`](../archive.lm2#L10076):**

```lm2
archive\miniz\mz_uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация C:** [miniz.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-592)

Источник: [miniz.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-442) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047) · [miniz.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:443 (miniz: mz_uncompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)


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

**Форма вызова [`mz_uncompress2`](../archive.lm2#L10129):**

```lm2
archive\miniz\mz_uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

**Реализация C:** [miniz.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-561)

Источник: [miniz.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:444 (miniz: mz_uncompress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)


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

**Форма вызова [`mz_version`](../archive.lm2#L10429):**

```lm2
archive\miniz\mz_version()
```

**Реализация C:** [miniz.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-182)

Источник: [miniz.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:10423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10423) · [miniz.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:10423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10423)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:352 (miniz: mz_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:10423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10423)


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

**Форма вызова [`mz_zip_add_mem_to_archive_file_in_place`](../archive.lm2#L8654):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags)
```

**Реализация C:** [miniz_zip.c:4525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4525)

Источник: [miniz_zip.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-436) · [Адаптер LMX: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8634) · [miniz_zip.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-437) · [Адаптер LMX: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8634) · [miniz_zip.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-435) · [Адаптер LMX: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:437 (miniz: mz_zip_add_mem_to_archive_file_in_place)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-437) · [Адаптер LMX: archive.lm2:8634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8634)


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

**Форма вызова [`mz_zip_add_mem_to_archive_file_in_place_v2`](../archive.lm2#L8679):**

```lm2
archive\miniz\mz_zip_add_mem_to_archive_file_in_place_v2(input_pZip_filename input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4530)

Источник: [miniz_zip.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-438) · [Адаптер LMX: archive.lm2:8659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8659)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:438 (miniz: mz_zip_add_mem_to_archive_file_in_place_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-438) · [Адаптер LMX: archive.lm2:8659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8659)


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

**Форма вызова [`mz_zip_clear_last_error`](../archive.lm2#L10539):**

```lm2
archive\miniz\mz_zip_clear_last_error(input_pZip)
```

**Реализация C:** [miniz_zip.c:4704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4704)

Источник: [miniz_zip.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-258) · [Адаптер LMX: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10534)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:258 (miniz: mz_zip_clear_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-258) · [Адаптер LMX: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10534)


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

**Форма вызова [`mz_zip_end`](../archive.lm2#L10479):**

```lm2
archive\miniz\mz_zip_end(input_pZip)
```

**Реализация C:** [miniz_zip.c:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4876)

Источник: [miniz_zip.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473) · [miniz_zip.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-353) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:353 (miniz: mz_zip_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-353) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)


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

**Форма вызова [`mz_zip_extract_archive_file_to_heap`](../archive.lm2#L8697):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap(input_pZip_filename input_pArchive_name input_pSize input_flags)
```

**Реализация C:** [miniz_zip.c:4662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4662)

Источник: [miniz_zip.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:8684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8684) · [miniz_zip.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:8684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8684)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:444 (miniz: mz_zip_extract_archive_file_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:8684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8684)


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

**Форма вызова [`mz_zip_extract_archive_file_to_heap_v2`](../archive.lm2#L8629):**

```lm2
archive\miniz\mz_zip_extract_archive_file_to_heap_v2(input_pZip_filename input_pArchive_name input_pComment input_pSize input_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:4623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4623)

Источник: [miniz_zip.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-445) · [Адаптер LMX: archive.lm2:8614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:445 (miniz: mz_zip_extract_archive_file_to_heap_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-445) · [Адаптер LMX: archive.lm2:8614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8614)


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

**Форма вызова [`mz_zip_get_archive_file_start_offset`](../archive.lm2#L10525):**

```lm2
archive\miniz\mz_zip_get_archive_file_start_offset(input_pZip)
```

**Реализация C:** [miniz_zip.c:4828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4828)

Источник: [miniz_zip.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-248) · [Адаптер LMX: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:248 (miniz: mz_zip_get_archive_file_start_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-248) · [Адаптер LMX: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10520)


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

**Форма вызова [`mz_zip_get_archive_size`](../archive.lm2#L10530):**

```lm2
archive\miniz\mz_zip_get_archive_size(input_pZip)
```

**Реализация C:** [miniz_zip.c:4821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4821)

Источник: [miniz_zip.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-247) · [Адаптер LMX: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:247 (miniz: mz_zip_get_archive_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-247) · [Адаптер LMX: archive.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10520)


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

**Форма вызова [`mz_zip_get_central_dir_size`](../archive.lm2#L10587):**

```lm2
archive\miniz\mz_zip_get_central_dir_size(input_pZip)
```

<a id="worked-capi_677316e56f9910b4"></a>
**Пример на LMX · `mz_zip_get_central_dir_size`**

Сравним результат `mz_zip_get_central_dir_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := archive\miniz\mz_zip_get_central_dir_size(pZip)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [miniz_zip.c:4808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4808)

Источник: [miniz_zip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10581) · [miniz_zip.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-290) · [Адаптер LMX: archive.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10581)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:290 (miniz: mz_zip_get_central_dir_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-290) · [Адаптер LMX: archive.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10581)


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

**Форма вызова [`mz_zip_get_cfile`](../archive.lm2#L10577):**

```lm2
archive\miniz\mz_zip_get_cfile(input_pZip)
```

**Реализация C:** [miniz_zip.c:4835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4835)

Источник: [miniz_zip.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:10572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10572)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:249 (miniz: mz_zip_get_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:10572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10572)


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

**Форма вызова [`mz_zip_get_error_string`](../archive.lm2#L10383):**

```lm2
archive\miniz\mz_zip_get_error_string(input_mz_err)
```

**Реализация C:** [miniz_zip.c:4722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4722)

Источник: [miniz_zip.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-260) · [Адаптер LMX: archive.lm2:10378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10378)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:260 (miniz: mz_zip_get_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-260) · [Адаптер LMX: archive.lm2:10378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10378)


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

**Форма вызова [`mz_zip_get_last_error`](../archive.lm2#L10544):**

```lm2
archive\miniz\mz_zip_get_last_error(input_pZip)
```

**Реализация C:** [miniz_zip.c:4709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4709)

Источник: [miniz_zip.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-259) · [Адаптер LMX: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10534)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:259 (miniz: mz_zip_get_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-259) · [Адаптер LMX: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10534)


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

**Форма вызова [`mz_zip_get_mode`](../archive.lm2#L10559):**

```lm2
archive\miniz\mz_zip_get_mode(input_pZip)
```

**Реализация C:** [miniz_zip.c:4673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4673)

Источник: [miniz_zip.c:4671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4671) · [miniz_zip.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-241) · [Адаптер LMX: archive.lm2:10553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10553)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:241 (miniz: mz_zip_get_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-241) · [Адаптер LMX: archive.lm2:10553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10553)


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

**Форма вызова [`mz_zip_get_type`](../archive.lm2#L10568):**

```lm2
archive\miniz\mz_zip_get_type(input_pZip)
```

**Реализация C:** [miniz_zip.c:4678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4678)

Источник: [miniz_zip.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-242) · [Адаптер LMX: archive.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10563)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:242 (miniz: mz_zip_get_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-242) · [Адаптер LMX: archive.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10563)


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

**Форма вызова [`mz_zip_is_zip64`](../archive.lm2#L10486):**

```lm2
archive\miniz\mz_zip_is_zip64(input_pZip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Тот факт, что архив не в формате zip64, не обязательно означает, что в нем нет дополнительного field расширенной информации Zip64, ага.

</details>

**Реализация C:** [miniz_zip.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4800)

Источник: [miniz_zip.c:4799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4799) · [miniz_zip.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-285) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473) · [miniz_zip.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-286) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:286 (miniz: mz_zip_is_zip64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-286) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)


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

**Форма вызова [`mz_zip_peek_last_error`](../archive.lm2#L10549):**

```lm2
archive\miniz\mz_zip_peek_last_error(input_pZip)
```

**Реализация C:** [miniz_zip.c:4696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4696)

Источник: [miniz_zip.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-257) · [Адаптер LMX: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10534)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:257 (miniz: mz_zip_peek_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-257) · [Адаптер LMX: archive.lm2:10534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10534)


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

**Форма вызова [`mz_zip_read_archive_data`](../archive.lm2#L9651):**

```lm2
archive\miniz\mz_zip_read_archive_data(input_pZip input_file_ofs input_pBuf input_n)
```

**Реализация C:** [miniz_zip.c:4842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4842)

Источник: [miniz_zip.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-251) · [Адаптер LMX: archive.lm2:9639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9639) · [miniz_zip.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:9639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9639)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:252 (miniz: mz_zip_read_archive_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:9639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9639)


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

**Форма вызова [`mz_zip_reader_end`](../archive.lm2#L10493):**

```lm2
archive\miniz\mz_zip_reader_end(input_pZip)
```

**Реализация C:** [miniz_zip.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1012)

Источник: [miniz_zip.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-232) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473) · [miniz_zip.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-233) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:233 (miniz: mz_zip_reader_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-233) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)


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

**Форма вызова [`mz_zip_reader_extract_file_iter_new`](../archive.lm2#L9356):**

```lm2
archive\miniz\mz_zip_reader_extract_file_iter_new(input_pZip input_pFilename input_flags)
```

**Реализация C:** [miniz_zip.c:2099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2099)

Источник: [miniz_zip.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-313) · [Адаптер LMX: archive.lm2:9346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9346)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:313 (miniz: mz_zip_reader_extract_file_iter_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-313) · [Адаптер LMX: archive.lm2:9346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9346)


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

**Форма вызова [`mz_zip_reader_extract_file_to_callback`](../archive.lm2#L9328):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_callback(input_pZip input_pFilename input_pCallback input_pOpaque input_flags)
```

**Реализация C:** [miniz_zip.c:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1962)

Источник: [miniz_zip.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-309) · [Адаптер LMX: archive.lm2:9313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9313)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:309 (miniz: mz_zip_reader_extract_file_to_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-309) · [Адаптер LMX: archive.lm2:9313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9313)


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

**Форма вызова [`mz_zip_reader_extract_file_to_cfile`](../archive.lm2#L9438):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_cfile(input_pZip input_pArchive_filename input_pFile input_flags)
```

**Реализация C:** [miniz_zip.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2333)

Источник: [miniz_zip.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-325) · [Адаптер LMX: archive.lm2:9426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9426)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:325 (miniz: mz_zip_reader_extract_file_to_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-325) · [Адаптер LMX: archive.lm2:9426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9426)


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

**Форма вызова [`mz_zip_reader_extract_file_to_file`](../archive.lm2#L9145):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_file(input_pZip input_pArchive_filename input_pDst_filename input_flags)
```

**Реализация C:** [miniz_zip.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2311)

Источник: [miniz_zip.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-321) · [Адаптер LMX: archive.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9134)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:321 (miniz: mz_zip_reader_extract_file_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-321) · [Адаптер LMX: archive.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9134)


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

**Форма вызова [`mz_zip_reader_extract_file_to_heap`](../archive.lm2#L9534):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_heap(input_pZip input_pFilename input_pSize input_flags)
```

**Реализация C:** [miniz_zip.c:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1750)

Источник: [miniz_zip.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-305) · [Адаптер LMX: archive.lm2:9522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:305 (miniz: mz_zip_reader_extract_file_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-305) · [Адаптер LMX: archive.lm2:9522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9522)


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

**Форма вызова [`mz_zip_reader_extract_file_to_mem`](../archive.lm2#L9493):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem(input_pZip input_pFilename input_pBuf input_buf_size input_flags)
```

**Реализация C:** [miniz_zip.c:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1709)

Источник: [miniz_zip.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-299) · [Адаптер LMX: archive.lm2:9479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9479)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:299 (miniz: mz_zip_reader_extract_file_to_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-299) · [Адаптер LMX: archive.lm2:9479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9479)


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

**Форма вызова [`mz_zip_reader_extract_file_to_mem_no_alloc`](../archive.lm2#L9517):**

```lm2
archive\miniz\mz_zip_reader_extract_file_to_mem_no_alloc(input_pZip input_pFilename input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

**Реализация C:** [miniz_zip.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1696)

Источник: [miniz_zip.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-295) · [Адаптер LMX: archive.lm2:9498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9498)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:295 (miniz: mz_zip_reader_extract_file_to_mem_no_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-295) · [Адаптер LMX: archive.lm2:9498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9498)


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

**Форма вызова [`mz_zip_reader_extract_iter_free`](../archive.lm2#L10607):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_free(input_pState)
```

**Реализация C:** [miniz_zip.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2228)

Источник: [miniz_zip.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-315) · [Адаптер LMX: archive.lm2:10601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10601)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:315 (miniz: mz_zip_reader_extract_iter_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-315) · [Адаптер LMX: archive.lm2:10601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10601)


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

**Форма вызова [`mz_zip_reader_extract_iter_new`](../archive.lm2#L9720):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_new(input_pZip input_file_index input_flags)
```

**Реализация C:** [miniz_zip.c:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1971)

Источник: [miniz_zip.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-311) · [Адаптер LMX: archive.lm2:9710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9710) · [miniz_zip.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:9710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9710)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:312 (miniz: mz_zip_reader_extract_iter_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-312) · [Адаптер LMX: archive.lm2:9710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9710)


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

**Форма вызова [`mz_zip_reader_extract_iter_read`](../archive.lm2#L9955):**

```lm2
archive\miniz\mz_zip_reader_extract_iter_read(input_pState input_pvBuf input_buf_size)
```

**Реализация C:** [miniz_zip.c:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2111)

Источник: [miniz_zip.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:9945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9945)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:314 (miniz: mz_zip_reader_extract_iter_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:9945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9945)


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

**Форма вызова [`mz_zip_reader_extract_to_callback`](../archive.lm2#L9690):**

```lm2
archive\miniz\mz_zip_reader_extract_to_callback(input_pZip input_file_index input_pCallback input_pOpaque input_flags)
```

**Реализация C:** [miniz_zip.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1762)

Источник: [miniz_zip.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-307) · [Адаптер LMX: archive.lm2:9674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9674) · [miniz_zip.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-308) · [Адаптер LMX: archive.lm2:9674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9674)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:308 (miniz: mz_zip_reader_extract_to_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-308) · [Адаптер LMX: archive.lm2:9674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9674)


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

**Форма вызова [`mz_zip_reader_extract_to_cfile`](../archive.lm2#L9738):**

```lm2
archive\miniz\mz_zip_reader_extract_to_cfile(input_pZip input_file_index input_File input_flags)
```

**Реализация C:** [miniz_zip.c:2320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2320)

Источник: [miniz_zip.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-323) · [Адаптер LMX: archive.lm2:9725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9725) · [miniz_zip.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-324) · [Адаптер LMX: archive.lm2:9725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9725)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:324 (miniz: mz_zip_reader_extract_to_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-324) · [Адаптер LMX: archive.lm2:9725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9725)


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

**Форма вызова [`mz_zip_reader_extract_to_file`](../archive.lm2#L9669):**

```lm2
archive\miniz\mz_zip_reader_extract_to_file(input_pZip input_file_index input_pDst_filename input_flags)
```

**Реализация C:** [miniz_zip.c:2277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2277)

Источник: [miniz_zip.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-319) · [Адаптер LMX: archive.lm2:9656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9656) · [miniz_zip.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-320) · [Адаптер LMX: archive.lm2:9656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9656)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:320 (miniz: mz_zip_reader_extract_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-320) · [Адаптер LMX: archive.lm2:9656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9656)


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

**Форма вызова [`mz_zip_reader_extract_to_heap`](../archive.lm2#L9835):**

```lm2
archive\miniz\mz_zip_reader_extract_to_heap(input_pZip input_file_index input_pSize input_flags)
```

**Реализация C:** [miniz_zip.c:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1714)

Источник: [miniz_zip.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:9822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9822) · [miniz_zip.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:9822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9822)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:304 (miniz: mz_zip_reader_extract_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:9822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9822)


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

**Форма вызова [`mz_zip_reader_extract_to_mem`](../archive.lm2#L9758):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem(input_pZip input_file_index input_pBuf input_buf_size input_flags)
```

**Реализация C:** [miniz_zip.c:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1704)

Источник: [miniz_zip.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-297) · [Адаптер LMX: archive.lm2:9743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9743) · [miniz_zip.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-298) · [Адаптер LMX: archive.lm2:9743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9743)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:298 (miniz: mz_zip_reader_extract_to_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-298) · [Адаптер LMX: archive.lm2:9743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9743)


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

**Форма вызова [`mz_zip_reader_extract_to_mem_no_alloc`](../archive.lm2#L9783):**

```lm2
archive\miniz\mz_zip_reader_extract_to_mem_no_alloc(input_pZip input_file_index input_pBuf input_buf_size input_flags input_pUser_read_buf input_user_read_buf_size)
```

**Реализация C:** [miniz_zip.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1691)

Источник: [miniz_zip.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-293) · [Адаптер LMX: archive.lm2:9763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9763) · [miniz_zip.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-294) · [Адаптер LMX: archive.lm2:9763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9763)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:294 (miniz: mz_zip_reader_extract_to_mem_no_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-294) · [Адаптер LMX: archive.lm2:9763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9763)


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

**Форма вызова [`mz_zip_reader_file_stat`](../archive.lm2#L9817):**

```lm2
archive\miniz\mz_zip_reader_file_stat(input_pZip input_file_index input_pStat)
```

**Реализация C:** [miniz_zip.c:4871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4871)

Источник: [miniz_zip.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:9806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9806) · [miniz_zip.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:9806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9806)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:282 (miniz: mz_zip_reader_file_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:9806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9806)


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

**Форма вызова [`mz_zip_reader_get_filename`](../archive.lm2#L9801):**

```lm2
archive\miniz\mz_zip_reader_get_filename(input_pZip input_file_index input_pFilename input_filename_buf_size)
```

**Реализация C:** [miniz_zip.c:4850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4850)

Источник: [miniz_zip.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:9788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9788) · [miniz_zip.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-273) · [Адаптер LMX: archive.lm2:9788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9788)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:273 (miniz: mz_zip_reader_get_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-273) · [Адаптер LMX: archive.lm2:9788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9788)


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

**Форма вызова [`mz_zip_reader_get_num_files`](../archive.lm2#L10516):**

```lm2
archive\miniz\mz_zip_reader_get_num_files(input_pZip)
```

**Реализация C:** [miniz_zip.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4816)

Источник: [miniz_zip.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-244) · [Адаптер LMX: archive.lm2:10510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10510) · [miniz_zip.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-245) · [Адаптер LMX: archive.lm2:10510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10510)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:245 (miniz: mz_zip_reader_get_num_files)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-245) · [Адаптер LMX: archive.lm2:10510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10510)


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

**Форма вызова [`mz_zip_reader_init`](../archive.lm2#L9634):**

```lm2
archive\miniz\mz_zip_reader_init(input_pZip input_size input_flags)
```

**Реализация C:** [miniz_zip.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1016)

Источник: [miniz_zip.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-214) · [Адаптер LMX: archive.lm2:9623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9623) · [miniz_zip.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-215) · [Адаптер LMX: archive.lm2:9623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9623)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:215 (miniz: mz_zip_reader_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-215) · [Адаптер LMX: archive.lm2:9623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9623)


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

**Форма вызова [`mz_zip_reader_init_cfile`](../archive.lm2#L9881):**

```lm2
archive\miniz\mz_zip_reader_init_cfile(input_pZip input_pFile input_archive_size input_flags)
```

**Реализация C:** [miniz_zip.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1151)

Источник: [miniz_zip.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-228) · [Адаптер LMX: archive.lm2:9867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9867) · [miniz_zip.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-229) · [Адаптер LMX: archive.lm2:9867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9867)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:229 (miniz: mz_zip_reader_init_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-229) · [Адаптер LMX: archive.lm2:9867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9867)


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

**Форма вызова [`mz_zip_reader_init_file`](../archive.lm2#L9373):**

```lm2
archive\miniz\mz_zip_reader_init_file(input_pZip input_pFilename input_flags)
```

**Реализация C:** [miniz_zip.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1092)

Источник: [miniz_zip.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-222) · [Адаптер LMX: archive.lm2:9361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9361) · [miniz_zip.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-223) · [Адаптер LMX: archive.lm2:9361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9361)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:223 (miniz: mz_zip_reader_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-223) · [Адаптер LMX: archive.lm2:9361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9361)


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

**Форма вызова [`mz_zip_reader_init_file_v2`](../archive.lm2#L9421):**

```lm2
archive\miniz\mz_zip_reader_init_file_v2(input_pZip input_pFilename input_flags input_file_start_ofs input_archive_size)
```

**Реализация C:** [miniz_zip.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1097)

Источник: [miniz_zip.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-224) · [Адаптер LMX: archive.lm2:9408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9408)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:224 (miniz: mz_zip_reader_init_file_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-224) · [Адаптер LMX: archive.lm2:9408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9408)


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

**Форма вызова [`mz_zip_reader_init_mem`](../archive.lm2#L9551):**

```lm2
archive\miniz\mz_zip_reader_init_mem(input_pZip input_pMem input_size input_flags)
```

**Реализация C:** [miniz_zip.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1044)

Источник: [miniz_zip.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-217) · [Адаптер LMX: archive.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9539)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:217 (miniz: mz_zip_reader_init_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-217) · [Адаптер LMX: archive.lm2:9539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9539)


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

**Форма вызова [`mz_zip_reader_is_file_a_directory`](../archive.lm2#L9564):**

```lm2
archive\miniz\mz_zip_reader_is_file_a_directory(input_pZip input_file_index)
```

**Реализация C:** [miniz_zip.c:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1250)

Источник: [miniz_zip.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556) · [miniz_zip.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-263) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:263 (miniz: mz_zip_reader_is_file_a_directory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-263) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556)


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

**Форма вызова [`mz_zip_reader_is_file_encrypted`](../archive.lm2#L9571):**

```lm2
archive\miniz\mz_zip_reader_is_file_encrypted(input_pZip input_file_index)
```

**Реализация C:** [miniz_zip.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1200)

Источник: [miniz_zip.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-265) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556) · [miniz_zip.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-266) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:266 (miniz: mz_zip_reader_is_file_encrypted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-266) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556)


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

**Форма вызова [`mz_zip_reader_is_file_supported`](../archive.lm2#L9579):**

```lm2
archive\miniz\mz_zip_reader_is_file_supported(input_pZip input_file_index)
```

**Реализация C:** [miniz_zip.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1214)

Источник: [miniz_zip.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-268) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556) · [miniz_zip.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:269 (miniz: mz_zip_reader_is_file_supported)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:9556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9556)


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

**Форма вызова [`mz_zip_reader_locate_file`](../archive.lm2#L9160):**

```lm2
archive\miniz\mz_zip_reader_locate_file(input_pZip input_pName input_pComment input_flags)
```

**Реализация C:** [miniz_zip.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1470)

Источник: [miniz_zip.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-277) · [Адаптер LMX: archive.lm2:9149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9149) · [miniz_zip.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:9149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9149)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:278 (miniz: mz_zip_reader_locate_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-278) · [Адаптер LMX: archive.lm2:9149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9149)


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

**Форма вызова [`mz_zip_reader_locate_file_v2`](../archive.lm2#L9177):**

```lm2
archive\miniz\mz_zip_reader_locate_file_v2(input_pZip input_pName input_pComment input_flags input_file_index)
```

**Реализация C:** [miniz_zip.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-1479)

Источник: [miniz_zip.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-279) · [Адаптер LMX: archive.lm2:9165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9165)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:279 (miniz: mz_zip_reader_locate_file_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-279) · [Адаптер LMX: archive.lm2:9165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9165)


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

**Форма вызова [`mz_zip_set_last_error`](../archive.lm2#L9848):**

```lm2
archive\miniz\mz_zip_set_last_error(input_pZip input_err_num)
```

**Реализация C:** [miniz_zip.c:4683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4683)

Источник: [miniz_zip.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-255) · [Адаптер LMX: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840) · [miniz_zip.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-256) · [Адаптер LMX: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:256 (miniz: mz_zip_set_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-256) · [Адаптер LMX: archive.lm2:9840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9840)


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

**Форма вызова [`mz_zip_validate_archive`](../archive.lm2#L9592):**

```lm2
archive\miniz\mz_zip_validate_archive(input_pZip input_flags)
```

**Реализация C:** [miniz_zip.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2566)

Источник: [miniz_zip.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-343) · [Адаптер LMX: archive.lm2:9583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9583) · [miniz_zip.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-344) · [Адаптер LMX: archive.lm2:9583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:344 (miniz: mz_zip_validate_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-344) · [Адаптер LMX: archive.lm2:9583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9583)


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

**Форма вызова [`mz_zip_validate_file`](../archive.lm2#L9706):**

```lm2
archive\miniz\mz_zip_validate_file(input_pZip input_file_index input_flags)
```

**Реализация C:** [miniz_zip.c:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2351)

Источник: [miniz_zip.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-340) · [Адаптер LMX: archive.lm2:9695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9695) · [miniz_zip.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:9695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9695)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:341 (miniz: mz_zip_validate_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:9695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9695)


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

**Форма вызова [`mz_zip_validate_file_archive`](../archive.lm2#L8712):**

```lm2
archive\miniz\mz_zip_validate_file_archive(input_pFilename input_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2658)

Источник: [miniz_zip.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-349) · [Адаптер LMX: archive.lm2:8702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8702)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:349 (miniz: mz_zip_validate_file_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-349) · [Адаптер LMX: archive.lm2:8702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8702)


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

**Форма вызова [`mz_zip_validate_mem_archive`](../archive.lm2#L8788):**

```lm2
archive\miniz\mz_zip_validate_mem_archive(input_pMem input_size input_flags input_pErr)
```

**Реализация C:** [miniz_zip.c:2616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2616)

Источник: [miniz_zip.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-346) · [Адаптер LMX: archive.lm2:8775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8775) · [miniz_zip.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-347) · [Адаптер LMX: archive.lm2:8775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8775)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:347 (miniz: mz_zip_validate_mem_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-347) · [Адаптер LMX: archive.lm2:8775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8775)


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

**Форма вызова [`mz_zip_writer_add_cfile`](../archive.lm2#L9474):**

```lm2
archive\miniz\mz_zip_writer_add_cfile(input_pZip input_pArchive_name input_pSrc_file input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**Реализация C:** [miniz_zip.c:3925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3925)

Источник: [miniz_zip.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-408) · [Адаптер LMX: archive.lm2:9443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9443) · [miniz_zip.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-409) · [Адаптер LMX: archive.lm2:9443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:409 (miniz: mz_zip_writer_add_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-409) · [Адаптер LMX: archive.lm2:9443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9443)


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

**Форма вызова [`mz_zip_writer_add_file`](../archive.lm2#L9129):**

```lm2
archive\miniz\mz_zip_writer_add_file(input_pZip input_pArchive_name input_pSrc_filename input_pComment input_comment_size input_level_and_flags)
```

**Реализация C:** [miniz_zip.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3932)

Источник: [miniz_zip.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-405) · [Адаптер LMX: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9110) · [miniz_zip.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9110) · [miniz_zip.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-405) · [Адаптер LMX: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9110)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:406 (miniz: mz_zip_writer_add_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:9110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9110)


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

**Форма вызова [`mz_zip_writer_add_from_zip_reader`](../archive.lm2#L9897):**

```lm2
archive\miniz\mz_zip_writer_add_from_zip_reader(input_pZip input_pSource_zip input_src_file_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TODO: Эта функция теперь чертовски сложна из-за zip64, разделить ее?

</details>

**Реализация C:** [miniz_zip.c:4044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4044)

Источник: [miniz_zip.c:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4043) · [miniz_zip.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-415) · [Адаптер LMX: archive.lm2:9886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9886) · [miniz_zip.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-416) · [Адаптер LMX: archive.lm2:9886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9886)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:416 (miniz: mz_zip_writer_add_from_zip_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-416) · [Адаптер LMX: archive.lm2:9886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9886)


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

**Форма вызова [`mz_zip_writer_add_mem`](../archive.lm2#L9269):**

```lm2
archive\miniz\mz_zip_writer_add_mem(input_pZip input_pArchive_name input_pBuf input_buf_size input_level_and_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

TODO: pArchive_name  — это ужасное имя!

</details>

**Реализация C:** [miniz_zip.c:3081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3081)

Источник: [miniz_zip.c:3080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3080) · [miniz_zip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-385) · [Адаптер LMX: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9252) · [miniz_zip.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-386) · [Адаптер LMX: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9252) · [miniz_zip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-385) · [Адаптер LMX: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9252)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:386 (miniz: mz_zip_writer_add_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-386) · [Адаптер LMX: archive.lm2:9252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9252)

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
        archive\miniz\mz_zip_archive: writer reader
        Standard\memset(@writer 0 sizeof(writer))
        Standard\memset(@reader 0 sizeof(reader))
        @: zipData := 0
        size_t: zipSize := 0
        if: archive\mz_zip_writer_init_heap(@writer 0 0) = 0
            return: 1
        int: ok := archive\mz_zip_writer_add_mem(@writer @entryName[0] @payload[0] 12 9)
        if: ok != 0
            ok := archive\mz_zip_writer_finalize_heap_archive(@writer @zipData @zipSize)
        int: closed := archive\mz_zip_writer_end(@writer)
        if: ok = 0 || closed = 0
            archive\mz_free(zipData)
            return: 1
        if: archive\mz_zip_reader_init_mem(@reader zipData zipSize 0) = 0
            archive\mz_free(zipData)
            return: 1
        int: index := archive\mz_zip_reader_locate_file(@reader @entryName[0] 0 0)
        [12]char: restored
        ok := index >= 0
        if: ok != 0
            ok := archive\mz_zip_reader_extract_to_mem(@reader index @restored[0] 12 0)
        if: ok != 0
            ok := Standard\memcmp(@restored[0] @payload[0] 12) = 0
        if: archive\mz_zip_reader_locate_file(@reader @missingName[0] 0 0) >= 0
            ok := 0
        closed := archive\mz_zip_reader_end(@reader)
        archive\mz_free(zipData)
        if: ok = 0 || closed = 0
            return: 1
        Standard\puts("miniz-memory-zip: ok")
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

**Форма вызова [`mz_zip_writer_add_mem_ex`](../archive.lm2#L9207):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32)
```

**Реализация C:** [miniz_zip.c:3260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3260)

Источник: [miniz_zip.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9182) · [miniz_zip.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-390) · [Адаптер LMX: archive.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9182)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:390 (miniz: mz_zip_writer_add_mem_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-390) · [Адаптер LMX: archive.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9182)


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

**Форма вызова [`mz_zip_writer_add_mem_ex_v2`](../archive.lm2#L9247):**

```lm2
archive\miniz\mz_zip_writer_add_mem_ex_v2(input_pZip input_pArchive_name input_pBuf input_buf_size input_pComment input_comment_size input_level_and_flags input_uncomp_size input_uncomp_crc32 input_last_modified input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**Реализация C:** [miniz_zip.c:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3266)

Источник: [miniz_zip.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-393) · [Адаптер LMX: archive.lm2:9212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:393 (miniz: mz_zip_writer_add_mem_ex_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-393) · [Адаптер LMX: archive.lm2:9212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9212)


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

**Форма вызова [`mz_zip_writer_add_read_buf_callback`](../archive.lm2#L9308):**

```lm2
archive\miniz\mz_zip_writer_add_read_buf_callback(input_pZip input_pArchive_name input_read_callback input_callback_opaque input_max_size input_pFile_time input_pComment input_comment_size input_level_and_flags input_user_extra_data_local input_user_extra_data_local_len input_user_extra_data_central input_user_extra_data_central_len)
```

**Реализация C:** [miniz_zip.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3552)

Источник: [miniz_zip.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-398) · [Адаптер LMX: archive.lm2:9274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9274) · [miniz_zip.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-399) · [Адаптер LMX: archive.lm2:9274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9274)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:399 (miniz: mz_zip_writer_add_read_buf_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-399) · [Адаптер LMX: archive.lm2:9274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9274)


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

**Форма вызова [`mz_zip_writer_end`](../archive.lm2#L10500):**

```lm2
archive\miniz\mz_zip_writer_end(input_pZip)
```

**Реализация C:** [miniz_zip.c:4519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4519)

Источник: [miniz_zip.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-428) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473) · [miniz_zip.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-429) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:429 (miniz: mz_zip_writer_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-429) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)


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

**Форма вызова [`mz_zip_writer_finalize_archive`](../archive.lm2#L10506):**

```lm2
archive\miniz\mz_zip_writer_finalize_archive(input_pZip)
```

**Реализация C:** [miniz_zip.c:4406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4406)

Источник: [miniz_zip.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-420) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473) · [miniz_zip.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-421) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:421 (miniz: mz_zip_writer_finalize_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-421) · [Адаптер LMX: archive.lm2:10473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10473)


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

**Форма вызова [`mz_zip_writer_finalize_heap_archive`](../archive.lm2#L9912):**

```lm2
archive\miniz\mz_zip_writer_finalize_heap_archive(input_pZip input_ppBuf input_pSize)
```

**Реализация C:** [miniz_zip.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-4494)

Источник: [miniz_zip.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-424) · [Адаптер LMX: archive.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9902) · [miniz_zip.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-425) · [Адаптер LMX: archive.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9902)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:425 (miniz: mz_zip_writer_finalize_heap_archive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-425) · [Адаптер LMX: archive.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9902)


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

**Форма вызова [`mz_zip_writer_init`](../archive.lm2#L9605):**

```lm2
archive\miniz\mz_zip_writer_init(input_pZip input_existing_size)
```

**Реализация C:** [miniz_zip.c:2859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2859)

Источник: [miniz_zip.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-361) · [Адаптер LMX: archive.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9597) · [miniz_zip.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-362) · [Адаптер LMX: archive.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9597)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:362 (miniz: mz_zip_writer_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-362) · [Адаптер LMX: archive.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9597)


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

**Форма вызова [`mz_zip_writer_init_cfile`](../archive.lm2#L9862):**

```lm2
archive\miniz\mz_zip_writer_init_cfile(input_pZip input_pFile input_flags)
```

**Реализация C:** [miniz_zip.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2966)

Источник: [miniz_zip.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-371) · [Адаптер LMX: archive.lm2:9853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9853)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:371 (miniz: mz_zip_writer_init_cfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-371) · [Адаптер LMX: archive.lm2:9853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9853)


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

**Форма вызова [`mz_zip_writer_init_file`](../archive.lm2#L9387):**

```lm2
archive\miniz\mz_zip_writer_init_file(input_pZip input_pFilename input_size_to_reserve_at_beginning)
```

**Реализация C:** [miniz_zip.c:2914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2914)

Источник: [miniz_zip.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:9378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9378)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:369 (miniz: mz_zip_writer_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:9378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9378)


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

**Форма вызова [`mz_zip_writer_init_file_v2`](../archive.lm2#L9403):**

```lm2
archive\miniz\mz_zip_writer_init_file_v2(input_pZip input_pFilename input_size_to_reserve_at_beginning input_flags)
```

**Реализация C:** [miniz_zip.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2919)

Источник: [miniz_zip.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-370) · [Адаптер LMX: archive.lm2:9392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9392)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:370 (miniz: mz_zip_writer_init_file_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-370) · [Адаптер LMX: archive.lm2:9392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9392)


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

**Форма вызова [`mz_zip_writer_init_from_reader`](../archive.lm2#L9105):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader(input_pZip input_pFilename)
```

**Реализация C:** [miniz_zip.c:3075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-3075)

Источник: [miniz_zip.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:9097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9097) · [miniz_zip.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:9097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9097)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:380 (miniz: mz_zip_writer_init_from_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:9097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9097)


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

**Форма вызова [`mz_zip_writer_init_from_reader_v2`](../archive.lm2#L9342):**

```lm2
archive\miniz\mz_zip_writer_init_from_reader_v2(input_pZip input_pFilename input_flags)
```

**Реализация C:** [miniz_zip.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2987)

Источник: [miniz_zip.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9333)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:381 (miniz: mz_zip_writer_init_from_reader_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-381) · [Адаптер LMX: archive.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9333)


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

**Форма вызова [`mz_zip_writer_init_heap`](../archive.lm2#L9925):**

```lm2
archive\miniz\mz_zip_writer_init_heap(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size)
```

**Реализация C:** [miniz_zip.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2892)

Источник: [miniz_zip.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-365) · [Адаптер LMX: archive.lm2:9917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9917)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:365 (miniz: mz_zip_writer_init_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-365) · [Адаптер LMX: archive.lm2:9917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9917)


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

**Форма вызова [`mz_zip_writer_init_heap_v2`](../archive.lm2#L9940):**

```lm2
archive\miniz\mz_zip_writer_init_heap_v2(input_pZip input_size_to_reserve_at_beginning input_initial_allocation_size input_flags)
```

**Реализация C:** [miniz_zip.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2864)

Источник: [miniz_zip.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-366) · [Адаптер LMX: archive.lm2:9930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9930)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:366 (miniz: mz_zip_writer_init_heap_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-366) · [Адаптер LMX: archive.lm2:9930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9930)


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

**Форма вызова [`mz_zip_writer_init_v2`](../archive.lm2#L9619):**

```lm2
archive\miniz\mz_zip_writer_init_v2(input_pZip input_existing_size input_flags)
```

**Реализация C:** [miniz_zip.c:2810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-2810)

Источник: [miniz_zip.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-363) · [Адаптер LMX: archive.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9610)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:363 (miniz: mz_zip_writer_init_v2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-363) · [Адаптер LMX: archive.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9610)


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

**Форма вызова [`mz_zip_zero_struct`](../archive.lm2#L10596):**

```lm2
archive\miniz\mz_zip_zero_struct(input_pZip)
```

**Реализация C:** [miniz_zip.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.c&lang=ru#line-959)

Источник: [miniz_zip.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-238) · [Адаптер LMX: archive.lm2:10591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10591) · [miniz_zip.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-239) · [Адаптер LMX: archive.lm2:10591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10591)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_zip.h:239 (miniz: mz_zip_zero_struct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_zip.h&lang=ru#line-239) · [Адаптер LMX: archive.lm2:10591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10591)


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

**Форма вызова [`tdefl_compress`](../archive.lm2#L9979):**

```lm2
archive\miniz\tdefl_compress(input_d input_pIn_buf input_pIn_buf_size input_pOut_buf input_pOut_buf_size input_flush)
```

**Реализация C:** [miniz_tdef.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1266)

Источник: [miniz_tdef.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-171) · [Адаптер LMX: archive.lm2:9960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9960) · [miniz_tdef.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-172) · [Адаптер LMX: archive.lm2:9960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:172 (miniz: tdefl_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-172) · [Адаптер LMX: archive.lm2:9960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9960)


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

**Форма вызова [`tdefl_compress_buffer`](../archive.lm2#L9998):**

```lm2
archive\miniz\tdefl_compress_buffer(input_d input_pIn_buf input_in_buf_size input_flush)
```

**Реализация C:** [miniz_tdef.c:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1334)

Источник: [miniz_tdef.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-175) · [Адаптер LMX: archive.lm2:9984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9984) · [miniz_tdef.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-176) · [Адаптер LMX: archive.lm2:9984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9984)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:176 (miniz: tdefl_compress_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-176) · [Адаптер LMX: archive.lm2:9984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9984)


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

**Форма вызова [`tdefl_compress_mem_to_heap`](../archive.lm2#L8808):**

```lm2
archive\miniz\tdefl_compress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

**Реализация C:** [miniz_tdef.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1433)

Источник: [miniz_tdef.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-55) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793) · [miniz_tdef.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-56) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793) · [miniz_tdef.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793) · [miniz_tdef.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-50) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:56 (miniz: tdefl_compress_mem_to_heap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-56) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793)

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
        size_t: i := 0
        while: i < 256
            input[i] := 0xaa
            if: i % 2 != 0
                input[i] := 0x55
            i += 1
        size_t: packedSize := 0
        @: packed := archive\tdefl_compress_mem_to_heap(@input[0] 256 @packedSize 128)
        if: packed = 0
            return: 1
        size_t: decoded := archive\tinfl_decompress_mem_to_mem(@restored[0] 256 packed packedSize 0)
        archive\mz_free(packed)
        if: decoded != 256 || Standard\memcmp(@input[0] @restored[0] 256) != 0
            return: 1
        Standard\puts("miniz-raw-deflate: ok")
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

**Форма вызова [`tdefl_compress_mem_to_mem`](../archive.lm2#L9068):**

```lm2
archive\miniz\tdefl_compress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

**Реализация C:** [miniz_tdef.c:1448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1448)

Источник: [miniz_tdef.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-59) · [Адаптер LMX: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053) · [miniz_tdef.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-60) · [Адаптер LMX: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:60 (miniz: tdefl_compress_mem_to_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-60) · [Адаптер LMX: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053)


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

**Форма вызова [`tdefl_compress_mem_to_output`](../archive.lm2#L8842):**

```lm2
archive\miniz\tdefl_compress_mem_to_output(input_pBuf input_buf_len input_pPut_buf_func input_pPut_buf_user input_flags)
```

**Реализация C:** [miniz_tdef.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1386)

Источник: [miniz_tdef.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-78) · [Адаптер LMX: archive.lm2:8825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8825) · [miniz_tdef.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8825)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:79 (miniz: tdefl_compress_mem_to_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8825)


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

**Форма вызова [`tdefl_compressor_alloc`](../archive.lm2#L10438):**

```lm2
archive\miniz\tdefl_compressor_alloc()
```

**Реализация C:** [miniz_tdef.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1583)

Источник: [miniz_tdef.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-190) · [Адаптер LMX: archive.lm2:10432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10432) · [miniz_tdef.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:10432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10432)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:191 (miniz: tdefl_compressor_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:10432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10432)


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

**Форма вызова [`tdefl_compressor_free`](../archive.lm2#L10637):**

```lm2
archive\miniz\tdefl_compressor_free(input_pComp)
```

**Реализация C:** [miniz_tdef.c:1588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1588)

Источник: [miniz_tdef.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-192) · [Адаптер LMX: archive.lm2:10632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10632)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:192 (miniz: tdefl_compressor_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-192) · [Адаптер LMX: archive.lm2:10632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10632)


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

**Форма вызова [`tdefl_create_comp_flags_from_zip_params`](../archive.lm2#L8609):**

```lm2
archive\miniz\tdefl_create_comp_flags_from_zip_params(input_level input_window_bits input_strategy)
```

<details>
<summary>Подробности из документации библиотеки</summary>

уровень на самом деле может варьироваться от [0,10] (10  — это максимальный уровень "hidden", где нам нужно немного больше сжатия, и это нормально, если пропускная способность для некоторых файлов резко упадет).

</details>

**Реализация C:** [miniz_tdef.c:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1462)

Источник: [miniz_tdef.c:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1461) · [miniz_tdef.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-184) · [Адаптер LMX: archive.lm2:8599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8599) · [miniz_tdef.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-185) · [Адаптер LMX: archive.lm2:8599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8599)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:185 (miniz: tdefl_create_comp_flags_from_zip_params)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-185) · [Адаптер LMX: archive.lm2:8599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8599)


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

**Форма вызова [`tdefl_get_adler32`](../archive.lm2#L10618):**

```lm2
archive\miniz\tdefl_get_adler32(input_d)
```

<a id="worked-capi_f35053ed03415d0f"></a>
**Пример на LMX · `tdefl_get_adler32`**

Соберём входные данные для `tdefl_get_adler32` в одном описании метода.

```lm2
ReadTdeflGetAdler32:
    @archive\miniz\tdefl_compressor: d
    return: archive\miniz\mz_uint32
    run:
        return: archive\miniz\tdefl_get_adler32(d)
```

При вызове `run` получим значение типа `mz_uint32`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [miniz_tdef.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1381)

Источник: [miniz_tdef.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-179) · [Адаптер LMX: archive.lm2:10612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10612)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:179 (miniz: tdefl_get_adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-179) · [Адаптер LMX: archive.lm2:10612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10612)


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

**Форма вызова [`tdefl_get_prev_return_status`](../archive.lm2#L10628):**

```lm2
archive\miniz\tdefl_get_prev_return_status(input_d)
```

**Реализация C:** [miniz_tdef.c:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1376)

Источник: [miniz_tdef.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-178) · [Адаптер LMX: archive.lm2:10622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10622)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:178 (miniz: tdefl_get_prev_return_status)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-178) · [Адаптер LMX: archive.lm2:10622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10622)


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

**Форма вызова [`tdefl_init`](../archive.lm2#L10016):**

```lm2
archive\miniz\tdefl_init(input_d input_pPut_buf_func input_pPut_buf_user input_flags)
```

**Реализация C:** [miniz_tdef.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1340)

Источник: [miniz_tdef.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-168) · [Адаптер LMX: archive.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10003) · [miniz_tdef.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10003)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:169 (miniz: tdefl_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10003)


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

**Форма вызова [`tdefl_write_image_to_png_file_in_memory`](../archive.lm2#L8728):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory(input_pImage input_w input_h input_num_chans input_pLen_out)
```

**Реализация C:** [miniz_tdef.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1573)

Источник: [miniz_tdef.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8717)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:73 (miniz: tdefl_write_image_to_png_file_in_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:8717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8717)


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

**Форма вызова [`tdefl_write_image_to_png_file_in_memory_ex`](../archive.lm2#L8750):**

```lm2
archive\miniz\tdefl_write_image_to_png_file_in_memory_ex(input_pImage input_w input_h input_num_chans input_pLen_out input_level input_flip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Простая function записи PNG от Алекса Эванса, 2011. Выпущено в общественное достояние: https://gist.github.com/908299,. Дополнительный context: http://altdevblogaday.org/2011/04/06/a-smaller-jpg-encoder/.. На самом деле это модификация исходного кода Алекса, поэтому файлы PNG, сгенерированные этой function, проходят проверку pngcheck.

</details>

**Реализация C:** [miniz_tdef.c:1490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1490)

Источник: [miniz_tdef.c:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1487) · [miniz_tdef.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:8733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8733) · [miniz_tdef.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:8733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8733)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:72 (miniz: tdefl_write_image_to_png_file_in_memory_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:8733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8733)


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

**Форма вызова [`tinfl_decompress`](../archive.lm2#L10042):**

```lm2
archive\miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
```

**Реализация C:** [miniz_tinfl.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-187)

Источник: [miniz_tinfl.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-103) · [Адаптер LMX: archive.lm2:10021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10021) · [miniz_tinfl.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-104) · [Адаптер LMX: archive.lm2:10021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10021)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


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

**Форма вызова [`tinfl_decompress_mem_to_callback`](../archive.lm2#L8770):**

```lm2
archive\miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
```

**Реализация C:** [miniz_tinfl.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-729)

Источник: [miniz_tinfl.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-42) · [Адаптер LMX: archive.lm2:8755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8755)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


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

**Форма вызова [`tinfl_decompress_mem_to_heap`](../archive.lm2#L8820):**

```lm2
archive\miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вспомогательные function более высокого уровня.

</details>

**Реализация C:** [miniz_tinfl.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-682)

Источник: [miniz_tinfl.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-681) · [miniz_tinfl.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-31) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793) · [miniz_tinfl.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-32) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793) · [miniz_tinfl.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-27) · [Адаптер LMX: archive.lm2:8793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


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

**Форма вызова [`tinfl_decompress_mem_to_mem`](../archive.lm2#L9079):**

```lm2
archive\miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
```

**Реализация C:** [miniz_tinfl.c:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-720)

Источник: [miniz_tinfl.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-35) · [Адаптер LMX: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053) · [miniz_tinfl.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-37) · [Адаптер LMX: archive.lm2:9053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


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

**Форма вызова [`tinfl_decompressor_alloc`](../archive.lm2#L10447):**

```lm2
archive\miniz\tinfl_decompressor_alloc()
```

**Реализация C:** [miniz_tinfl.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-760)

Источник: [miniz_tinfl.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-50) · [Адаптер LMX: archive.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10441) · [miniz_tinfl.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10441)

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

**Форма вызова [`tinfl_decompressor_free`](../archive.lm2#L10647):**

```lm2
archive\miniz\tinfl_decompressor_free(input_pDecomp)
```

**Реализация C:** [miniz_tinfl.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-768)

Источник: [miniz_tinfl.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.h&lang=ru#line-52) · [Адаптер LMX: archive.lm2:10642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10642)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)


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

**Форма вызова [`uncompress`](../archive.lm2#L10084):**

```lm2
archive\miniz\uncompress(input_pDest input_pDest_len input_pSource input_source_len)
```

**Реализация в заголовке:** [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

Источник: [miniz.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:567 (miniz: uncompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [Адаптер LMX: archive.lm2:10047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)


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

**Форма вызова [`uncompress2`](../archive.lm2#L10137):**

```lm2
archive\miniz\uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
```

**Реализация в заголовке:** [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [Адаптер LMX: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

Источник: [miniz.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [Адаптер LMX: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:572 (miniz: uncompress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [Адаптер LMX: archive.lm2:10118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)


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

**Форма вызова [`zError`](../archive.lm2#L8595):**

```lm2
archive\miniz\zError(input_err)
```

**Реализация в заголовке:** [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [Адаптер LMX: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

Источник: [miniz.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [Адаптер LMX: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:591 (miniz: zError)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [Адаптер LMX: archive.lm2:8584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)
