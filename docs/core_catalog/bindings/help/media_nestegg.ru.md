# media:nestegg — справка по методам

Закреплённая версия исходников: `767aab25013acefbdcc6d68a2a7a2c9081303e3f`. Лицензия: ISC.

<a id="example"></a>
## Пример на LMX · `nestegg_sniff_webm`

Проверим, могут ли четыре нулевых байта начинать запись WebM.

```lm2
DetectWebm:
    const: @uchar: header
    return: int
    run:
        size_t: length := 4
        return: video\nestegg\nestegg_sniff_webm(header length)
```

Результат 0 означает отсутствие обязательного заголовка EBML, с которого начинается файл WebM.

[`nestegg_sniff_webm`](#method-capi_10edd758cdb5fa82)

## Практические примеры

- [Отличить WebM по заголовку EBML](#scenario-more_systems_webm_signature)

## Примеры вызовов

[`nestegg_read_reset`](#worked-capi_e6da36f56a9a2c5a)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_bf627c39be5dfc64"></a>
## `nestegg_destroy`

Уничтожьте context гнезда и освободите связанную memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | #nestegg context, который нужно освободить.  @см. nestegg_init |

```c
void nestegg_destroy ( nestegg * context )
```

**Нативный результат:** `void`.

**Форма вызова [`nestegg_destroy`](../video.lm2#L3028):**

```lm2
video\nestegg\nestegg_destroy(input_context)
```

**Реализация C:** [nestegg.c:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2755)

Источник: [nestegg.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-231) · [Адаптер LMX: video.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3023) · [nestegg.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-233) · [Адаптер LMX: video.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3023)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:233 (nestegg: nestegg_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-233) · [Адаптер LMX: video.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3023)


<a id="method-capi_bf4e76c6c116bd73"></a>
## `nestegg_duration`

Запросите продолжительность медиапотока в наносекундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `duration` | `@uint64_t` | Хранение на запрошенный период. |

**Тип результата LMX:** `int`.

```c
int nestegg_duration ( nestegg * context , uint64_t * duration )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_duration`](../video.lm2#L2685):**

```lm2
video\nestegg\nestegg_duration(input_context input_duration)
```

**Реализация C:** [nestegg.c:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2765)

Источник: [nestegg.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-235) · [Адаптер LMX: video.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2676) · [nestegg.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-240) · [Адаптер LMX: video.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2676)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:240 (nestegg: nestegg_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-240) · [Адаптер LMX: video.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2676)


<a id="method-capi_143237ad0fb250a4"></a>
## `nestegg_free_packet`

Уничтожьте nestegg_packet и освободите связанную memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | #nestegg_packet будет освобожден. @см. nestegg_read_packet |

```c
void nestegg_free_packet ( nestegg_packet * packet )
```

**Нативный результат:** `void`.

**Форма вызова [`nestegg_free_packet`](../video.lm2#L3061):**

```lm2
video\nestegg\nestegg_free_packet(input_packet)
```

**Реализация C:** [nestegg.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3761)

Источник: [nestegg.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-421) · [Адаптер LMX: video.lm2:3056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3056) · [nestegg.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-423) · [Адаптер LMX: video.lm2:3056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3056)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:423 (nestegg: nestegg_free_packet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-423) · [Адаптер LMX: video.lm2:3056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3056)


<a id="method-capi_9d7e3bfa6b458193"></a>
## `nestegg_get_cue_point`

Запросите начальное и конечное offset для определенного кластера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `cluster_num` | `uint` | Номер кластера, отсчитываемый от нуля; порядок их появления в репликах. |
| `max_offset` | `int64_t` | Необязательное максимальное offset для чтения. Установите -1 для игнорирования. |
| `start_pos` | `@int64_t` | Начальное offset кластера. -1 означает несуществующий. |
| `end_pos` | `@int64_t` | Начальное offset кластера. -1 означает несуществующий или последний кластер. |
| `tstamp` | `@uint64_t` | Начальная timestamp кластера. |

**Тип результата LMX:** `int`.

```c
int nestegg_get_cue_point ( nestegg * context , unsigned int cluster_num , int64_t max_offset , int64_t * start_pos , int64_t * end_pos , uint64_t * tstamp )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_get_cue_point`](../video.lm2#L2802):**

```lm2
video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
```

**Реализация C:** [nestegg.c:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2803)

Источник: [nestegg.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-258) · [Адаптер LMX: video.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2785) · [nestegg.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2785)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:268 (nestegg: nestegg_get_cue_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2785)


<a id="method-capi_17acc50677033048"></a>
## `nestegg_has_cues`

Запросите наличие подсказок.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |

**Тип результата LMX:** `int`.

```c
int nestegg_has_cues ( nestegg * context )
```

**Результат:** 0 В СМИ нет никаких намеков.
1 В СМИ есть подсказки.

**Форма вызова [`nestegg_has_cues`](../video.lm2#L3012):**

```lm2
video\nestegg\nestegg_has_cues(input_context)
```

**Реализация C:** [nestegg.c:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3953)

Источник: [nestegg.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-548) · [Адаптер LMX: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3005) · [nestegg.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-552) · [Адаптер LMX: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3005)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:552 (nestegg: nestegg_has_cues)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-552) · [Адаптер LMX: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3005)


<a id="method-capi_e5ab1d9446f52ebb"></a>
## `nestegg_init`

Инициализируйте context Nesteg. Во время инициализации анализатор будет считывать в stream обработки все элементы до тех пор, пока не будет достигнут первый блок мультимедиа. На этом этапе все метаданные трека обработаны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@@nestegg` | storage для нового context Nestegg.  @см. nestegg_destroy |
| `io` | `nestegg_io` | Предоставленный пользователем context IO. |
| `callback` | `nestegg_log` | Необязательный pointer callback журнала.  Может быть NULL. |
| `max_offset` | `int64_t` | Необязательное максимальное offset для чтения. Установите -1 для игнорирования. |

**Тип результата LMX:** `int`.

```c
int nestegg_init ( nestegg * * context , nestegg_io io , nestegg_log callback , int64_t max_offset )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_init`](../video.lm2#L2940):**

```lm2
video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
```

**Реализация C:** [nestegg.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2675)

Источник: [nestegg.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-220) · [Адаптер LMX: video.lm2:2926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2926) · [nestegg.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-229) · [Адаптер LMX: video.lm2:2926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2926)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:229 (nestegg: nestegg_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-229) · [Адаптер LMX: video.lm2:2926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2926)


<a id="method-capi_b8c46b23489e6e1d"></a>
## `nestegg_offset_seek`

Seek to `offset.` Stream будет искать прямое offset. Должен использоваться для поиска начала кластера; синтаксический анализатор не сможет понять другие offset.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `offset` | `uint64_t` | Абсолютное offset в byte. |

**Тип результата LMX:** `int`.

```c
int nestegg_offset_seek ( nestegg * context , uint64_t offset )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_offset_seek`](../video.lm2#L2761):**

```lm2
video\nestegg\nestegg_offset_seek(input_context input_offset)
```

**Реализация C:** [nestegg.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2869)

Источник: [nestegg.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-272) · [Адаптер LMX: video.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2751) · [nestegg.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-279) · [Адаптер LMX: video.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2751)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:279 (nestegg: nestegg_offset_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-279) · [Адаптер LMX: video.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2751)


<a id="method-capi_9def6d9d2205e8dc"></a>
## `nestegg_packet_additional_data`

Получите pointer на дополнительные данные с идентификатором `id` дополнительных пакетных данных. Если `id` отсутствует в packet, возвращается -1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `id` | `uint` | Специальный идентификатор кодека. Для VP8 используйте 1, чтобы получить закодированный frame VP8, содержащий альфа-канал в плоскости Y. |
| `data` | `@@uchar` | storage для запрошенного pointer данных. Данные принадлежат packet #nestegg_packet. |
| `length` | `@size_t` | storage для запрошенного размера данных. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_additional_data ( nestegg_packet * packet , unsigned int id , unsigned char * * data , size_t * length )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_additional_data`](../video.lm2#L2623):**

```lm2
video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
```

**Реализация C:** [nestegg.c:3854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3854)

Источник: [nestegg.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-472) · [Адаптер LMX: video.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2607) · [nestegg.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-482) · [Адаптер LMX: video.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2607)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:482 (nestegg: nestegg_packet_additional_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-482) · [Адаптер LMX: video.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2607)


<a id="method-capi_4c74fcf8cb812ce7"></a>
## `nestegg_packet_count`

Запрос количества фрагментов данных, содержащихся в `packet.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `count` | `@uint` | storage для количества запрошенных фрагментов. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_count ( nestegg_packet * packet , unsigned int * count )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_count`](../video.lm2#L2562):**

```lm2
video\nestegg\nestegg_packet_count(input_packet input_count)
```

**Реализация C:** [nestegg.c:3829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3829)

Источник: [nestegg.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-454) · [Адаптер LMX: video.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2553) · [nestegg.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-459) · [Адаптер LMX: video.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2553)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:459 (nestegg: nestegg_packet_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-459) · [Адаптер LMX: video.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2553)


<a id="method-capi_737b85f7fb38af76"></a>
## `nestegg_packet_data`

Получите pointer на номер фрагмента `item` пакетных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `item` | `uint` | Номер элемента фрагмента, отсчитываемый от нуля. |
| `data` | `@@uchar` | storage для запрошенного pointer данных. Данные принадлежат packet #nestegg_packet. |
| `length` | `@size_t` | storage для запрошенного размера данных. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_data ( nestegg_packet * packet , unsigned int item , unsigned char * * data , size_t * length )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_data`](../video.lm2#L2641):**

```lm2
video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
```

**Реализация C:** [nestegg.c:3836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3836)

Источник: [nestegg.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-461) · [Адаптер LMX: video.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2627) · [nestegg.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-469) · [Адаптер LMX: video.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2627)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:469 (nestegg: nestegg_packet_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-469) · [Адаптер LMX: video.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2627)


<a id="method-capi_d49d119ea0ff5c8e"></a>
## `nestegg_packet_discard_padding`

Возвращает discard_padding для данного packet.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `discard_padding` | `@int64_t` | pointer для сохранения отбрасываемого заполнения. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_discard_padding ( nestegg_packet * packet , int64_t * discard_padding )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_discard_padding`](../video.lm2#L2520):**

```lm2
video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
```

**Реализация C:** [nestegg.c:3804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3804)

Источник: [nestegg.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-485) · [Адаптер LMX: video.lm2:2511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2511) · [nestegg.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-490) · [Адаптер LMX: video.lm2:2511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2511)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:490 (nestegg: nestegg_packet_discard_padding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-490) · [Адаптер LMX: video.lm2:2511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2511)


<a id="method-capi_78230c810cfe533b"></a>
## `nestegg_packet_duration`

Запрос продолжительности в наносекундах `packet.`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `duration` | `@uint64_t` | Хранение на запрошенную продолжительность в наносекундах. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_duration ( nestegg_packet * packet , uint64_t * duration )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_duration`](../video.lm2#L2589):**

```lm2
video\nestegg\nestegg_packet_duration(input_packet input_duration)
```

**Реализация C:** [nestegg.c:3795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3795)

Источник: [nestegg.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-447) · [Адаптер LMX: video.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2580) · [nestegg.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-452) · [Адаптер LMX: video.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2580)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:452 (nestegg: nestegg_packet_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-452) · [Адаптер LMX: video.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2580)


<a id="method-capi_fb7e74564808676f"></a>
## `nestegg_packet_encryption`

Запрос, зашифрован ли packet.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_encryption ( nestegg_packet * packet )
```

**Результат:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE Нет byte сигнала, информация о шифровании не считывается из packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED bit шифрования не установлен, информация о шифровании не считывается из packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED bitset шифрования, информация о шифровании считывается из packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Набор разбитых bit, информация о шифровании и разделении считывается из packet.
Ошибка -1.

**Форма вызова [`nestegg_packet_encryption`](../video.lm2#L3044):**

```lm2
video\nestegg\nestegg_packet_encryption(input_packet)
```

**Реализация C:** [nestegg.c:3875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3875)

Источник: [nestegg.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-493) · [Адаптер LMX: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3033) · [nestegg.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-504) · [Адаптер LMX: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3033)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:504 (nestegg: nestegg_packet_encryption)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-504) · [Адаптер LMX: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3033)


<a id="method-capi_2a6d5f4302b3a832"></a>
## `nestegg_packet_end_offset`

Запросите позицию логического stream после того, как packet будет полностью прочитан. Для packet SimpleBlock это конец блока; для packet BlockGroup это конец всей группы, включая любые элементы BlockDuration, ReferenceBlock и BlockAdditions.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `end_offset` | `@int64_t` | Хранение запрошенного offset. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_end_offset ( nestegg_packet * packet , int64_t * end_offset )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_end_offset`](../video.lm2#L2535):**

```lm2
video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
```

**Реализация C:** [nestegg.c:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3822)

Источник: [nestegg.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-538) · [Адаптер LMX: video.lm2:2524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2524) · [nestegg.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-546) · [Адаптер LMX: video.lm2:2524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2524)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:546 (nestegg: nestegg_packet_end_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-546) · [Адаптер LMX: video.lm2:2524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2524)


<a id="method-capi_f1fc0486dabc6791"></a>
## `nestegg_packet_has_keyframe`

Запросить статус ключевого кадра для данного packet.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_has_keyframe ( nestegg_packet * packet )
```

**Результат:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE packet не содержит ключевых кадров.
#NESTEGG_PACKET_HAS_KEYFRAME_TRUE packet содержит ключевые кадры.
#NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Неизвестное содержимое ключевого кадра packet.
Ошибка -1.

**Форма вызова [`nestegg_packet_has_keyframe`](../video.lm2#L3052):**

```lm2
video\nestegg\nestegg_packet_has_keyframe(input_packet)
```

**Реализация C:** [nestegg.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3775)

Источник: [nestegg.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-425) · [Адаптер LMX: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3033) · [nestegg.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3033)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:431 (nestegg: nestegg_packet_has_keyframe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3033)


<a id="method-capi_c4695af0858ffc8b"></a>
## `nestegg_packet_iv`

Запросите IV для получения зашифрованного packet. Ожидает packet от зашифрованной дорожки и возвращает ошибку, если получен packet, не имеющий сигнала.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `iv` | `const: @@uchar` | Хранение запрошенных iv. |
| `length` | `@size_t` | Длина возвращаемого iv может быть 0. Данные принадлежат packet #nestegg_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_iv ( nestegg_packet * packet , unsigned char const * * iv , size_t * length )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_iv`](../video.lm2#L2489):**

```lm2
video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
```

**Реализация C:** [nestegg.c:3900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3900)

Источник: [nestegg.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-506) · [Адаптер LMX: video.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2477) · [nestegg.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-515) · [Адаптер LMX: video.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:515 (nestegg: nestegg_packet_iv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-515) · [Адаптер LMX: video.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2477)


<a id="method-capi_8d69ba33acb9ce16"></a>
## `nestegg_packet_offsets`

Запросите packet на наличие offset.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `partition_offsets` | `const: @@uint32_t` | Хранение запрошенных offset. |
| `num_offsets` | `@uint8_t` | Длина возвращаемых offset может быть 0. Данные принадлежат packet #nestegg_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_offsets ( nestegg_packet * packet , uint32_t const * * partition_offsets , uint8_t * num_offsets )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_offsets`](../video.lm2#L2506):**

```lm2
video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
```

**Реализация C:** [nestegg.c:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3924)

Источник: [nestegg.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-518) · [Адаптер LMX: video.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2494) · [nestegg.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-526) · [Адаптер LMX: video.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:526 (nestegg: nestegg_packet_offsets)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-526) · [Адаптер LMX: video.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2494)


<a id="method-capi_423ff4390deb92b0"></a>
## `nestegg_packet_reference_block`

Возвращает reference_block заданный packet.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `reference_block` | `@int64_t` | pointer для сохранения ссылочного блока. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_reference_block ( nestegg_packet * packet , int64_t * reference_block )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_reference_block`](../video.lm2#L2548):**

```lm2
video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
```

**Реализация C:** [nestegg.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3813)

Источник: [nestegg.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-530) · [Адаптер LMX: video.lm2:2539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2539) · [nestegg.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-535) · [Адаптер LMX: video.lm2:2539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2539)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:535 (nestegg: nestegg_packet_reference_block)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-535) · [Адаптер LMX: video.lm2:2539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2539)


<a id="method-capi_e53b4d7e411647eb"></a>
## `nestegg_packet_track`

Запросить трек-номер `packet.`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `track` | `@uint` | storage для запрошенного index дорожки, начинающегося с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_track ( nestegg_packet * packet , unsigned int * track )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_track`](../video.lm2#L2575):**

```lm2
video\nestegg\nestegg_packet_track(input_packet input_track)
```

**Реализация C:** [nestegg.c:3781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3781)

Источник: [nestegg.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-433) · [Адаптер LMX: video.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2566) · [nestegg.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-438) · [Адаптер LMX: video.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:438 (nestegg: nestegg_packet_track)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-438) · [Адаптер LMX: video.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2566)


<a id="method-capi_7340c45ae49c9152"></a>
## `nestegg_packet_tstamp`

Запросите метку времени в наносекундах для `packet.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `tstamp` | `@uint64_t` | Хранение запрошенной метки времени в наносекундах. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_tstamp ( nestegg_packet * packet , uint64_t * tstamp )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_tstamp`](../video.lm2#L2602):**

```lm2
video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
```

**Реализация C:** [nestegg.c:3788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3788)

Источник: [nestegg.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-440) · [Адаптер LMX: video.lm2:2593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2593) · [nestegg.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-445) · [Адаптер LMX: video.lm2:2593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2593)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:445 (nestegg: nestegg_packet_tstamp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-445) · [Адаптер LMX: video.lm2:2593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2593)


<a id="method-capi_84009f994768b882"></a>
## `nestegg_read_last_packet`

Прочитайте последний packet трека, не затрагивая текущее состояние parser.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `packet` | `@@nestegg_packet` | storage для возвращенного nestegg_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_read_last_packet ( nestegg * context , unsigned int track , nestegg_packet * * packet )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_read_last_packet`](../video.lm2#L2850):**

```lm2
video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
```

**Реализация C:** [nestegg.c:3684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3684)

Источник: [nestegg.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-403) · [Адаптер LMX: video.lm2:2839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2839) · [nestegg.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-409) · [Адаптер LMX: video.lm2:2839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2839)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:409 (nestegg: nestegg_read_last_packet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-409) · [Адаптер LMX: video.lm2:2839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2839)


<a id="method-capi_18b563ab2e1eae7f"></a>
## `nestegg_read_packet`

Прочитайте packet медиаданных. packet состоит из одного или нескольких фрагментов данных, связанных с одной дорожкой. nestegg_read_packet следует вызывать в цикле, пока return value — 1, чтобы запустить анализатор stream вперед. @см. nestegg_free_packet

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context, возвращаемый #nestegg_init. |
| `packet` | `@@nestegg_packet` | storage для возвращенного nestegg_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_read_packet ( nestegg * context , nestegg_packet * * packet )
```

**Результат:** 1 Дополнительные packet могут быть прочитаны при последующих вызовах.
0 Конец stream.
Ошибка -1.

**Форма вызова [`nestegg_read_packet`](../video.lm2#L2657):**

```lm2
video\nestegg\nestegg_read_packet(input_context input_packet)
```

**Реализация C:** [nestegg.c:3444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3444)

Источник: [nestegg.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-392) · [Адаптер LMX: video.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2646) · [nestegg.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-401) · [Адаптер LMX: video.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2646)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:401 (nestegg: nestegg_read_packet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-401) · [Адаптер LMX: video.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2646)


<a id="method-capi_e6da36f56a9a2c5a"></a>
## `nestegg_read_reset`

Сбросьте состояние синтаксического анализатора до последнего допустимого состояния перед сбоем nestegg_read_packet.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |

**Тип результата LMX:** `int`.

```c
int nestegg_read_reset ( nestegg * context )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_read_reset`](../video.lm2#L3019):**

```lm2
video\nestegg\nestegg_read_reset(input_context)
```

<a id="worked-capi_e6da36f56a9a2c5a"></a>
**Пример на LMX · `nestegg_read_reset`**

Сверим ответ `nestegg_read_reset` с контрольным значением `expected` того же типа.

```lm2
int: observed := video\nestegg\nestegg_read_reset(context)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [nestegg.c:3437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3437)

Источник: [nestegg.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-386) · [Адаптер LMX: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3005) · [nestegg.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-390) · [Адаптер LMX: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3005)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:390 (nestegg: nestegg_read_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-390) · [Адаптер LMX: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3005)


<a id="method-capi_2aefd2c70e0dc63b"></a>
## `nestegg_read_total_frames_count`

Считайте общее количество frame для дорожки, не затрагивая текущее состояние анализатора.\ Это необходимо вызывать перед любым вызовом nestegg_read_packet!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `frames_out` | `@uint64_t` | storage для возвращенного общего количества frame. |

**Тип результата LMX:** `int`.

```c
int nestegg_read_total_frames_count ( nestegg * context , uint64_t * frames_out )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_read_total_frames_count`](../video.lm2#L2699):**

```lm2
video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
```

**Реализация C:** [nestegg.c:4235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-4235)

Источник: [nestegg.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-413) · [Адаптер LMX: video.lm2:2689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2689) · [nestegg.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-419) · [Адаптер LMX: video.lm2:2689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2689)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:419 (nestegg: nestegg_read_total_frames_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-419) · [Адаптер LMX: video.lm2:2689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2689)


<a id="method-capi_66f52b7e9b1664f1"></a>
## `nestegg_sniff_mkv`

Попробуйте определить, похож ли buffer на начало файла Mkv.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @uchar` | buffer, содержащий начало медиафайла. |
| `length` | `size_t` | Размер buffer. |

**Тип результата LMX:** `int`.

```c
int nestegg_sniff_mkv ( unsigned char const * buffer , size_t length )
```

**Результат:** 0 Этот файл не является файлом MKV.
1 Файл имеет формат Mkv Mkv.

**Форма вызова [`nestegg_sniff_mkv`](../video.lm2#L2464):**

```lm2
video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
```

**Реализация C:** [nestegg.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3981)

Источник: [nestegg.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-561) · [Адаптер LMX: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2455) · [nestegg.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2455)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:566 (nestegg: nestegg_sniff_mkv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2455)


<a id="method-capi_10edd758cdb5fa82"></a>
## `nestegg_sniff_webm`

Попробуйте определить, похож ли buffer на начало файла WebM.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @uchar` | buffer, содержащий начало медиафайла. |
| `length` | `size_t` | Размер buffer. |

**Тип результата LMX:** `int`.

```c
int nestegg_sniff_webm ( unsigned char const * buffer , size_t length )
```

**Результат:** 0 Этот файл не является файлом WebM.
1 Это файл WebM.

**Форма вызова [`nestegg_sniff_webm`](../video.lm2#L2472):**

```lm2
video\nestegg\nestegg_sniff_webm(input_buffer input_length)
```

**Реализация C:** [nestegg.c:3976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3976)

Источник: [nestegg.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-554) · [Адаптер LMX: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2455) · [nestegg.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-559) · [Адаптер LMX: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2455)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:559 (nestegg: nestegg_sniff_webm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-559) · [Адаптер LMX: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2455)

<a id="scenario-more_systems_webm_signature"></a>
**Отличить WebM по заголовку EBML**

EBML хранит поля с идентификатором и длиной; поле DocType сообщает тип контейнера. Передадим минимальный заголовок с DocType=webm.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"

MoreSystemsWebmSignature:
    return: int
    run:
        []uchar: header := [0x1a 0x45 0xdf 0xa3 0x87 0x42 0x82 0x84 119 101 98 109]
        Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 12) = 1)
        Standard\assert(video\nestegg\nestegg_sniff_mkv(@header[0] 12) = 0)
        Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 4) = 0)
        Standard\puts("EBML DocType: WebM accepted, Matroska rejected")
        return: 0
```

Проверка WebM принимает заголовок, проверка Matroska его не принимает. Обрезанный до четырёх байтов ввод также не распознаётся как WebM.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_0d9c77ab854a72e4"></a>
## `nestegg_track_audio_params`

Запросите parameter звука, указанные в `track.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `params` | `@nestegg_audio_params` | Хранение запрошенных аудиопараметров. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_audio_params ( nestegg * context , unsigned int track , nestegg_audio_params * params )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_audio_params`](../video.lm2#L2818):**

```lm2
video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
```

**Реализация C:** [nestegg.c:3280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3280)

Источник: [nestegg.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-345) · [Адаптер LMX: video.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2807) · [nestegg.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-351) · [Адаптер LMX: video.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2807)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:351 (nestegg: nestegg_track_audio_params)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-351) · [Адаптер LMX: video.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2807)


<a id="method-capi_0026c79e2638eb9e"></a>
## `nestegg_track_codec_data`

Получите pointer на номер фрагмента `item` данных инициализации кодека для дорожки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `item` | `uint` | Номер элемента фрагмента, отсчитываемый от нуля. |
| `data` | `@@uchar` | storage для запрошенного pointer данных. Данные принадлежат context #nestegg. |
| `length` | `@size_t` | storage для запрошенного размера данных. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_codec_data ( nestegg * context , unsigned int track , unsigned int item , unsigned char * * data , size_t * length )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_codec_data`](../video.lm2#L2921):**

```lm2
video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
```

**Реализация C:** [nestegg.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3065)

Источник: [nestegg.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-323) · [Адаптер LMX: video.lm2:2906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2906) · [nestegg.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-333) · [Адаптер LMX: video.lm2:2906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2906)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:333 (nestegg: nestegg_track_codec_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-333) · [Адаптер LMX: video.lm2:2906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2906)


<a id="method-capi_671b2b4e6b37e393"></a>
## `nestegg_track_codec_data_count`

Запросите количество фрагментов инициализации кодека для `track.`. Каждый фрагмент данных должен быть передан function инициализации кодека в возвращенном порядке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `count` | `@uint` | storage для количества запрошенных фрагментов. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_codec_data_count ( nestegg * context , unsigned int track , unsigned int * count )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_codec_data_count`](../video.lm2#L2867):**

```lm2
video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
```

**Реализация C:** [nestegg.c:3013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3013)

Источник: [nestegg.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-312) · [Адаптер LMX: video.lm2:2855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2855) · [nestegg.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:2855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2855)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:320 (nestegg: nestegg_track_codec_data_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:2855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2855)


<a id="method-capi_78dc994acee1cd41"></a>
## `nestegg_track_codec_id`

Запросите кодек ID, указанный в `track.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_codec_id ( nestegg * context , unsigned int track )
```

**Результат:** #NESTEGG_CODEC_VP8 Кодек трека: VP8.
#NESTEGG_CODEC_VP9 Кодек трека: VP9.
#NESTEGG_CODEC_AV1 Кодек трека: AV1.
#NESTEGG_CODEC_VORBIS Кодек трека — Vorbis.
#NESTEGG_CODEC_OPUS Кодек трека — Opus.
#NESTEGG_CODEC_UNKNOWN Кодек дорожки неизвестен.
Ошибка -1.

**Форма вызова [`nestegg_track_codec_id`](../video.lm2#L2728):**

```lm2
video\nestegg\nestegg_track_codec_id(input_context input_track)
```

**Реализация C:** [nestegg.c:2956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2956)

Источник: [nestegg.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-300) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717) · [nestegg.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-310) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:310 (nestegg: nestegg_track_codec_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-310) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717)


<a id="method-capi_539a23147bacaa97"></a>
## `nestegg_track_content_enc_key_id`

Запрос ContentEncKeyId для `track.`. Возвращает ошибку, если трек не зашифрован или не распознан.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `content_enc_key_id` | `const: @@uchar` | storage для запрошенного идентификатора. Используемый cryptographic key контента. Принадлежит Nestegg и будет освобожден отдельно. |
| `content_enc_key_id_length` | `@size_t` | Длина запрошенного ContentEncKeyId в byte. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_content_enc_key_id ( nestegg * context , unsigned int track , unsigned char const * * content_enc_key_id , size_t * content_enc_key_id_length )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_content_enc_key_id`](../video.lm2#L2780):**

```lm2
video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
```

**Реализация C:** [nestegg.c:3347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3347)

Источник: [nestegg.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-363) · [Адаптер LMX: video.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2766) · [nestegg.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2766)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:372 (nestegg: nestegg_track_content_enc_key_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2766)


<a id="method-capi_733291c55bf38748"></a>
## `nestegg_track_count`

Запросите количество дорожек в медиапотоке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `tracks` | `@uint` | Хранение запрошенного количества дорожек. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_count ( nestegg * context , unsigned int * tracks )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_count`](../video.lm2#L2671):**

```lm2
video\nestegg\nestegg_track_count(input_context input_tracks)
```

**Реализация C:** [nestegg.c:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2796)

Источник: [nestegg.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-251) · [Адаптер LMX: video.lm2:2662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2662) · [nestegg.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-256) · [Адаптер LMX: video.lm2:2662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2662)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:256 (nestegg: nestegg_track_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-256) · [Адаптер LMX: video.lm2:2662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2662)


<a id="method-capi_7822adac378c2a23"></a>
## `nestegg_track_default_duration`

Запросите длительность frame по умолчанию для `track.`. Для видеодорожки это обычно обратная частота frame видео.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `duration` | `@uint64_t` | Хранение в течение продолжительности по умолчанию в наносекундах. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_default_duration ( nestegg * context , unsigned int track , uint64_t * duration )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_default_duration`](../video.lm2#L2884):**

```lm2
video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
```

**Реализация C:** [nestegg.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3419)

Источник: [nestegg.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-376) · [Адаптер LMX: video.lm2:2872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2872) · [nestegg.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:2872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2872)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:383 (nestegg: nestegg_track_default_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:2872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2872)


<a id="method-capi_2841089fd82ca616"></a>
## `nestegg_track_encoding`

Запросить статус кодировки для `track.`. Если трек имеет несколько кодировок, будет возвращена первая.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_encoding ( nestegg * context , unsigned int track )
```

**Результат:** #NESTEGG_ENCODING_COMPRESSION Трек сжат, но не зашифрован.
#NESTEGG_ENCODING_ENCRYPTION Трек зашифрован и сжат.
Ошибка -1.

**Форма вызова [`nestegg_track_encoding`](../video.lm2#L2737):**

```lm2
video\nestegg\nestegg_track_encoding(input_context input_track)
```

**Реализация C:** [nestegg.c:3317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3317)

Источник: [nestegg.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-354) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717) · [nestegg.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-361) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:361 (nestegg: nestegg_track_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-361) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717)


<a id="method-capi_3e7869317e00aff3"></a>
## `nestegg_track_seek`

Поиск от `track` до `tstamp.` Поиск в stream завершится в самой ранней ключевой точке stream, в момент `tstamp.` или раньше. Другие дорожки в stream будут выводить packet с неуказанными, но близкими timestamp.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `tstamp` | `uint64_t` | Абсолютная timestamp в наносекундах. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_seek ( nestegg * context , unsigned int track , uint64_t tstamp )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_seek`](../video.lm2#L2901):**

```lm2
video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
```

**Реализация C:** [nestegg.c:2888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2888)

Источник: [nestegg.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-281) · [Адаптер LMX: video.lm2:2889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2889) · [nestegg.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-289) · [Адаптер LMX: video.lm2:2889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2889)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:289 (nestegg: nestegg_track_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-289) · [Адаптер LMX: video.lm2:2889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2889)


<a id="method-capi_8c60cd4a03dcbfe9"></a>
## `nestegg_track_type`

Запросите type, указанный в `track.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_type ( nestegg * context , unsigned int track )
```

**Результат:** #NESTEGG_TRACK_VIDEO type дорожки — видео.
#NESTEGG_TRACK_AUDIO type дорожки — аудио.
#NESTEGG_TRACK_UNKNOWN type трека неизвестен.
Ошибка -1.

**Форма вызова [`nestegg_track_type`](../video.lm2#L2746):**

```lm2
video\nestegg\nestegg_track_type(input_context input_track)
```

**Реализация C:** [nestegg.c:2934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2934)

Источник: [nestegg.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717) · [nestegg.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-298) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:298 (nestegg: nestegg_track_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-298) · [Адаптер LMX: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2717)


<a id="method-capi_086d87a73a2b1579"></a>
## `nestegg_track_video_params`

Запросите parameter видео, указанные `track.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `params` | `@nestegg_video_params` | Хранение запрошенных parameter видео. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_video_params ( nestegg * context , unsigned int track , nestegg_video_params * params )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_video_params`](../video.lm2#L2834):**

```lm2
video\nestegg\nestegg_track_video_params(input_context input_track input_params)
```

**Реализация C:** [nestegg.c:3146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3146)

Источник: [nestegg.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-336) · [Адаптер LMX: video.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2823) · [nestegg.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-342) · [Адаптер LMX: video.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2823)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:342 (nestegg: nestegg_track_video_params)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-342) · [Адаптер LMX: video.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2823)


<a id="method-capi_e8192bcbe59db5ff"></a>
## `nestegg_tstamp_scale`

Запросите масштаб tstamp медиапотока в наносекундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `scale` | `@uint64_t` | Хранение запрошенного масштабного коэффициента. |

**Тип результата LMX:** `int`.

```c
int nestegg_tstamp_scale ( nestegg * context , uint64_t * scale )
```

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_tstamp_scale`](../video.lm2#L2712):**

```lm2
video\nestegg\nestegg_tstamp_scale(input_context input_scale)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. timestamp, представленные negtegg, масштабируются на это значение перед представлением вызывающему объекту.

</details>

**Реализация C:** [nestegg.c:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2787)

Источник: [nestegg.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-242) · [Адаптер LMX: video.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2703) · [nestegg.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-249) · [Адаптер LMX: video.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2703)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:249 (nestegg: nestegg_tstamp_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-249) · [Адаптер LMX: video.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2703)
