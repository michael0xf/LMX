# media:nestegg — справка по методам

Закреплённая версия исходников: `767aab25013acefbdcc6d68a2a7a2c9081303e3f`. Лицензия: ISC.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_bf627c39be5dfc64"></a>
## `nestegg_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | #nestegg context, который нужно освободить.  @см. nestegg_init |

```c
void nestegg_destroy ( nestegg * context )
```

Уничтожьте context гнезда и освободите связанную memory.

**Нативный результат:** `void`.

**Форма вызова [`nestegg_destroy`](../video.lm2#L3047):**

```lm2
video\nestegg\nestegg_destroy(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2755)

Источник: [nestegg.h:231](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L231) · [nestegg.h:233](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_destroy](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)


<a id="method-capi_bf4e76c6c116bd73"></a>
## `nestegg_duration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `duration` | `@uint64_t` | Хранение на запрошенный период. |

**Тип результата LMX:** `int`.

```c
int nestegg_duration ( nestegg * context , uint64_t * duration )
```

Запросите продолжительность медиапотока в наносекундах.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_duration`](../video.lm2#L2704):**

```lm2
video\nestegg\nestegg_duration(input_context input_duration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2765)

Источник: [nestegg.h:235](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L235) · [nestegg.h:240](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)


<a id="method-capi_143237ad0fb250a4"></a>
## `nestegg_free_packet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | #nestegg_packet будет освобожден. @см. nestegg_read_packet |

```c
void nestegg_free_packet ( nestegg_packet * packet )
```

Уничтожьте nestegg_packet и освободите связанную memory.

**Нативный результат:** `void`.

**Форма вызова [`nestegg_free_packet`](../video.lm2#L3080):**

```lm2
video\nestegg\nestegg_free_packet(input_packet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3761)

Источник: [nestegg.h:421](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L421) · [nestegg.h:423](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_free_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)


<a id="method-capi_9d7e3bfa6b458193"></a>
## `nestegg_get_cue_point`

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

Запросите начальное и конечное offset для определенного кластера.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_get_cue_point`](../video.lm2#L2821):**

```lm2
video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2803)

Источник: [nestegg.h:258](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L258) · [nestegg.h:268](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_get_cue_point](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)


<a id="method-capi_17acc50677033048"></a>
## `nestegg_has_cues`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |

**Тип результата LMX:** `int`.

```c
int nestegg_has_cues ( nestegg * context )
```

Запросите наличие подсказок.

**Результат:** 0 В СМИ нет никаких намеков.
1 В СМИ есть подсказки.

**Форма вызова [`nestegg_has_cues`](../video.lm2#L3031):**

```lm2
video\nestegg\nestegg_has_cues(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3953)

Источник: [nestegg.h:548](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L548) · [nestegg.h:552](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_has_cues](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)


<a id="method-capi_e5ab1d9446f52ebb"></a>
## `nestegg_init`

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

Инициализируйте context Nesteg. Во время инициализации анализатор будет считывать в stream обработки все элементы до тех пор, пока не будет достигнут первый блок мультимедиа. На этом этапе все метаданные трека обработаны.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_init`](../video.lm2#L2959):**

```lm2
video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2675)

Источник: [nestegg.h:220](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L220) · [nestegg.h:229](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_init](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)


<a id="method-capi_b8c46b23489e6e1d"></a>
## `nestegg_offset_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `offset` | `uint64_t` | Абсолютное offset в byte. |

**Тип результата LMX:** `int`.

```c
int nestegg_offset_seek ( nestegg * context , uint64_t offset )
```

Seek to `offset.` Stream будет искать прямое offset. Должен использоваться для поиска начала кластера; синтаксический анализатор не сможет понять другие offset.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_offset_seek`](../video.lm2#L2780):**

```lm2
video\nestegg\nestegg_offset_seek(input_context input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2869)

Источник: [nestegg.h:272](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L272) · [nestegg.h:279](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_offset_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)


<a id="method-capi_9def6d9d2205e8dc"></a>
## `nestegg_packet_additional_data`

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

Получите pointer на дополнительные данные с идентификатором `id` дополнительных пакетных данных. Если `id` отсутствует в packet, возвращается -1.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_additional_data`](../video.lm2#L2642):**

```lm2
video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3854)

Источник: [nestegg.h:472](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L472) · [nestegg.h:482](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_additional_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)


<a id="method-capi_4c74fcf8cb812ce7"></a>
## `nestegg_packet_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `count` | `@uint` | storage для количества запрошенных фрагментов. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_count ( nestegg_packet * packet , unsigned int * count )
```

Запрос количества фрагментов данных, содержащихся в `packet.`.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_count`](../video.lm2#L2581):**

```lm2
video\nestegg\nestegg_packet_count(input_packet input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3829)

Источник: [nestegg.h:454](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L454) · [nestegg.h:459](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)


<a id="method-capi_737b85f7fb38af76"></a>
## `nestegg_packet_data`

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

Получите pointer на номер фрагмента `item` пакетных данных.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_data`](../video.lm2#L2660):**

```lm2
video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3836)

Источник: [nestegg.h:461](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L461) · [nestegg.h:469](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)


<a id="method-capi_d49d119ea0ff5c8e"></a>
## `nestegg_packet_discard_padding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `discard_padding` | `@int64_t` | pointer для сохранения отбрасываемого заполнения. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_discard_padding ( nestegg_packet * packet , int64_t * discard_padding )
```

Возвращает discard_padding для данного packet.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_discard_padding`](../video.lm2#L2539):**

```lm2
video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3804)

Источник: [nestegg.h:485](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L485) · [nestegg.h:490](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_discard_padding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)


<a id="method-capi_78230c810cfe533b"></a>
## `nestegg_packet_duration`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `duration` | `@uint64_t` | Хранение на запрошенную продолжительность в наносекундах. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_duration ( nestegg_packet * packet , uint64_t * duration )
```

Запрос продолжительности в наносекундах `packet.`

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_duration`](../video.lm2#L2608):**

```lm2
video\nestegg\nestegg_packet_duration(input_packet input_duration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3795)

Источник: [nestegg.h:447](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L447) · [nestegg.h:452](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)


<a id="method-capi_fb7e74564808676f"></a>
## `nestegg_packet_encryption`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_encryption ( nestegg_packet * packet )
```

Запрос, зашифрован ли packet.

**Результат:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE Нет byte сигнала, информация о шифровании не считывается из packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED bit шифрования не установлен, информация о шифровании не считывается из packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED bitset шифрования, информация о шифровании считывается из packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Набор разбитых bit, информация о шифровании и разделении считывается из packet.
Ошибка -1.

**Форма вызова [`nestegg_packet_encryption`](../video.lm2#L3063):**

```lm2
video\nestegg\nestegg_packet_encryption(input_packet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3875)

Источник: [nestegg.h:493](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L493) · [nestegg.h:504](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_encryption](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)


<a id="method-capi_2a6d5f4302b3a832"></a>
## `nestegg_packet_end_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `end_offset` | `@int64_t` | Хранение запрошенного offset. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_end_offset ( nestegg_packet * packet , int64_t * end_offset )
```

Запросите позицию логического stream после того, как packet будет полностью прочитан. Для packet SimpleBlock это конец блока; для packet BlockGroup это конец всей группы, включая любые элементы BlockDuration, ReferenceBlock и BlockAdditions.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_end_offset`](../video.lm2#L2554):**

```lm2
video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3822)

Источник: [nestegg.h:538](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L538) · [nestegg.h:546](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_end_offset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)


<a id="method-capi_f1fc0486dabc6791"></a>
## `nestegg_packet_has_keyframe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_has_keyframe ( nestegg_packet * packet )
```

Запросить статус ключевого кадра для данного packet.

**Результат:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE packet не содержит ключевых кадров.
#NESTEGG_PACKET_HAS_KEYFRAME_TRUE packet содержит ключевые кадры.
#NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Неизвестное содержимое ключевого кадра packet.
Ошибка -1.

**Форма вызова [`nestegg_packet_has_keyframe`](../video.lm2#L3071):**

```lm2
video\nestegg\nestegg_packet_has_keyframe(input_packet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3775)

Источник: [nestegg.h:425](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L425) · [nestegg.h:431](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_has_keyframe](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)


<a id="method-capi_c4695af0858ffc8b"></a>
## `nestegg_packet_iv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `iv` | `const_uchar_ptr_ptr` | Хранение запрошенных iv. |
| `length` | `@size_t` | Длина возвращаемого iv может быть 0. Данные принадлежат packet #nestegg_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_iv ( nestegg_packet * packet , unsigned char const * * iv , size_t * length )
```

Запросите IV для получения зашифрованного packet. Ожидает packet от зашифрованной дорожки и возвращает ошибку, если получен packet, не имеющий сигнала.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_iv`](../video.lm2#L2508):**

```lm2
video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3900)

Источник: [nestegg.h:506](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L506) · [nestegg.h:515](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_iv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)


<a id="method-capi_8d69ba33acb9ce16"></a>
## `nestegg_packet_offsets`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `partition_offsets` | `const_uint32_t_ptr_ptr` | Хранение запрошенных offset. |
| `num_offsets` | `@uint8_t` | Длина возвращаемых offset может быть 0. Данные принадлежат packet #nestegg_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_offsets ( nestegg_packet * packet , uint32_t const * * partition_offsets , uint8_t * num_offsets )
```

Запросите packet на наличие offset.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_offsets`](../video.lm2#L2525):**

```lm2
video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3924)

Источник: [nestegg.h:518](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L518) · [nestegg.h:526](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_offsets](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)


<a id="method-capi_423ff4390deb92b0"></a>
## `nestegg_packet_reference_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `reference_block` | `@int64_t` | pointer для сохранения ссылочного блока. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_reference_block ( nestegg_packet * packet , int64_t * reference_block )
```

Возвращает reference_block заданный packet.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_reference_block`](../video.lm2#L2567):**

```lm2
video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3813)

Источник: [nestegg.h:530](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L530) · [nestegg.h:535](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_reference_block](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)


<a id="method-capi_e53b4d7e411647eb"></a>
## `nestegg_packet_track`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `track` | `@uint` | storage для запрошенного index дорожки, начинающегося с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_track ( nestegg_packet * packet , unsigned int * track )
```

Запросить трек-номер `packet.`

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_track`](../video.lm2#L2594):**

```lm2
video\nestegg\nestegg_packet_track(input_packet input_track)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3781)

Источник: [nestegg.h:433](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L433) · [nestegg.h:438](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_track](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)


<a id="method-capi_7340c45ae49c9152"></a>
## `nestegg_packet_tstamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `packet` | `@nestegg_packet` | packet инициализируется #nestegg_read_packet. |
| `tstamp` | `@uint64_t` | Хранение запрошенной метки времени в наносекундах. |

**Тип результата LMX:** `int`.

```c
int nestegg_packet_tstamp ( nestegg_packet * packet , uint64_t * tstamp )
```

Запросите метку времени в наносекундах для `packet.`.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_packet_tstamp`](../video.lm2#L2621):**

```lm2
video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3788)

Источник: [nestegg.h:440](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L440) · [nestegg.h:445](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_tstamp](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)


<a id="method-capi_84009f994768b882"></a>
## `nestegg_read_last_packet`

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

Прочитайте последний packet трека, не затрагивая текущее состояние parser.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_read_last_packet`](../video.lm2#L2869):**

```lm2
video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3684)

Источник: [nestegg.h:403](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L403) · [nestegg.h:409](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_last_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)


<a id="method-capi_18b563ab2e1eae7f"></a>
## `nestegg_read_packet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context, возвращаемый #nestegg_init. |
| `packet` | `@@nestegg_packet` | storage для возвращенного nestegg_packet. |

**Тип результата LMX:** `int`.

```c
int nestegg_read_packet ( nestegg * context , nestegg_packet * * packet )
```

Прочитайте packet медиаданных. packet состоит из одного или нескольких фрагментов данных, связанных с одной дорожкой. nestegg_read_packet следует вызывать в цикле, пока return value — 1, чтобы запустить анализатор stream вперед. @см. nestegg_free_packet

**Результат:** 1 Дополнительные packet могут быть прочитаны при последующих вызовах.
0 Конец stream.
Ошибка -1.

**Форма вызова [`nestegg_read_packet`](../video.lm2#L2676):**

```lm2
video\nestegg\nestegg_read_packet(input_context input_packet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3444)

Источник: [nestegg.h:392](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L392) · [nestegg.h:401](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)


<a id="method-capi_e6da36f56a9a2c5a"></a>
## `nestegg_read_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |

**Тип результата LMX:** `int`.

```c
int nestegg_read_reset ( nestegg * context )
```

Сбросьте состояние синтаксического анализатора до последнего допустимого состояния перед сбоем nestegg_read_packet.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_read_reset`](../video.lm2#L3038):**

```lm2
video\nestegg\nestegg_read_reset(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3437)

Источник: [nestegg.h:386](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L386) · [nestegg.h:390](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_reset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)


<a id="method-capi_2aefd2c70e0dc63b"></a>
## `nestegg_read_total_frames_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `frames_out` | `@uint64_t` | storage для возвращенного общего количества frame. |

**Тип результата LMX:** `int`.

```c
int nestegg_read_total_frames_count ( nestegg * context , uint64_t * frames_out )
```

Считайте общее количество frame для дорожки, не затрагивая текущее состояние анализатора.\ Это необходимо вызывать перед любым вызовом nestegg_read_packet!

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_read_total_frames_count`](../video.lm2#L2718):**

```lm2
video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:4235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-4235)

Источник: [nestegg.h:413](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L413) · [nestegg.h:419](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_total_frames_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)


<a id="method-capi_66f52b7e9b1664f1"></a>
## `nestegg_sniff_mkv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_uchar_ptr` | buffer, содержащий начало медиафайла. |
| `length` | `size_t` | Размер buffer. |

**Тип результата LMX:** `int`.

```c
int nestegg_sniff_mkv ( unsigned char const * buffer , size_t length )
```

Попробуйте определить, похож ли buffer на начало файла Mkv.

**Результат:** 0 Этот файл не является файлом MKV.
1 Файл имеет формат Mkv Mkv.

**Форма вызова [`nestegg_sniff_mkv`](../video.lm2#L2483):**

```lm2
video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3981)

Источник: [nestegg.h:561](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L561) · [nestegg.h:566](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_sniff_mkv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)


<a id="method-capi_10edd758cdb5fa82"></a>
## `nestegg_sniff_webm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_uchar_ptr` | buffer, содержащий начало медиафайла. |
| `length` | `size_t` | Размер buffer. |

**Тип результата LMX:** `int`.

```c
int nestegg_sniff_webm ( unsigned char const * buffer , size_t length )
```

Попробуйте определить, похож ли buffer на начало файла WebM.

**Результат:** 0 Этот файл не является файлом WebM.
1 Это файл WebM.

**Форма вызова [`nestegg_sniff_webm`](../video.lm2#L2491):**

```lm2
video\nestegg\nestegg_sniff_webm(input_buffer input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3976)

Источник: [nestegg.h:554](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L554) · [nestegg.h:559](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_sniff_webm](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)


<a id="method-capi_0d9c77ab854a72e4"></a>
## `nestegg_track_audio_params`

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

Запросите parameter звука, указанные в `track.`.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_audio_params`](../video.lm2#L2837):**

```lm2
video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3280)

Источник: [nestegg.h:345](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L345) · [nestegg.h:351](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_audio_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)


<a id="method-capi_0026c79e2638eb9e"></a>
## `nestegg_track_codec_data`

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

Получите pointer на номер фрагмента `item` данных инициализации кодека для дорожки.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_codec_data`](../video.lm2#L2940):**

```lm2
video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3065)

Источник: [nestegg.h:323](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L323) · [nestegg.h:333](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_codec_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)


<a id="method-capi_671b2b4e6b37e393"></a>
## `nestegg_track_codec_data_count`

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

Запросите количество фрагментов инициализации кодека для `track.`. Каждый фрагмент данных должен быть передан function инициализации кодека в возвращенном порядке.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_codec_data_count`](../video.lm2#L2886):**

```lm2
video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3013)

Источник: [nestegg.h:312](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L312) · [nestegg.h:320](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_codec_data_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)


<a id="method-capi_78dc994acee1cd41"></a>
## `nestegg_track_codec_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_codec_id ( nestegg * context , unsigned int track )
```

Запросите кодек ID, указанный в `track.`.

**Результат:** #NESTEGG_CODEC_VP8 Кодек трека: VP8.
#NESTEGG_CODEC_VP9 Кодек трека: VP9.
#NESTEGG_CODEC_AV1 Кодек трека: AV1.
#NESTEGG_CODEC_VORBIS Кодек трека — Vorbis.
#NESTEGG_CODEC_OPUS Кодек трека — Opus.
#NESTEGG_CODEC_UNKNOWN Кодек дорожки неизвестен.
Ошибка -1.

**Форма вызова [`nestegg_track_codec_id`](../video.lm2#L2747):**

```lm2
video\nestegg\nestegg_track_codec_id(input_context input_track)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2956)

Источник: [nestegg.h:300](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L300) · [nestegg.h:310](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_codec_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)


<a id="method-capi_539a23147bacaa97"></a>
## `nestegg_track_content_enc_key_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |
| `content_enc_key_id` | `const_uchar_ptr_ptr` | storage для запрошенного идентификатора. Используемый cryptographic key контента. Принадлежит Nestegg и будет освобожден отдельно. |
| `content_enc_key_id_length` | `@size_t` | Длина запрошенного ContentEncKeyId в byte. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_content_enc_key_id ( nestegg * context , unsigned int track , unsigned char const * * content_enc_key_id , size_t * content_enc_key_id_length )
```

Запрос ContentEncKeyId для `track.`. Возвращает ошибку, если трек не зашифрован или не распознан.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_content_enc_key_id`](../video.lm2#L2799):**

```lm2
video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3347)

Источник: [nestegg.h:363](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L363) · [nestegg.h:372](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_content_enc_key_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)


<a id="method-capi_733291c55bf38748"></a>
## `nestegg_track_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `tracks` | `@uint` | Хранение запрошенного количества дорожек. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_count ( nestegg * context , unsigned int * tracks )
```

Запросите количество дорожек в медиапотоке.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_count`](../video.lm2#L2690):**

```lm2
video\nestegg\nestegg_track_count(input_context input_tracks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2796)

Источник: [nestegg.h:251](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L251) · [nestegg.h:256](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)


<a id="method-capi_7822adac378c2a23"></a>
## `nestegg_track_default_duration`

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

Запросите длительность frame по умолчанию для `track.`. Для видеодорожки это обычно обратная частота frame видео.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_default_duration`](../video.lm2#L2903):**

```lm2
video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3419)

Источник: [nestegg.h:376](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L376) · [nestegg.h:383](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_default_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)


<a id="method-capi_2841089fd82ca616"></a>
## `nestegg_track_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_encoding ( nestegg * context , unsigned int track )
```

Запросить статус кодировки для `track.`. Если трек имеет несколько кодировок, будет возвращена первая.

**Результат:** #NESTEGG_ENCODING_COMPRESSION Трек сжат, но не зашифрован.
#NESTEGG_ENCODING_ENCRYPTION Трек зашифрован и сжат.
Ошибка -1.

**Форма вызова [`nestegg_track_encoding`](../video.lm2#L2756):**

```lm2
video\nestegg\nestegg_track_encoding(input_context input_track)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3317)

Источник: [nestegg.h:354](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L354) · [nestegg.h:361](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_encoding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)


<a id="method-capi_3e7869317e00aff3"></a>
## `nestegg_track_seek`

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

Поиск от `track` до `tstamp.` Поиск в stream завершится в самой ранней ключевой точке stream, в момент `tstamp.` или раньше. Другие дорожки в stream будут выводить packet с неуказанными, но близкими timestamp.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_seek`](../video.lm2#L2920):**

```lm2
video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2888)

Источник: [nestegg.h:281](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L281) · [nestegg.h:289](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)


<a id="method-capi_8c60cd4a03dcbfe9"></a>
## `nestegg_track_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `track` | `uint` | Трек-номер, начинающийся с нуля. |

**Тип результата LMX:** `int`.

```c
int nestegg_track_type ( nestegg * context , unsigned int track )
```

Запросите type, указанный в `track.`.

**Результат:** #NESTEGG_TRACK_VIDEO type дорожки — видео.
#NESTEGG_TRACK_AUDIO type дорожки — аудио.
#NESTEGG_TRACK_UNKNOWN type трека неизвестен.
Ошибка -1.

**Форма вызова [`nestegg_track_type`](../video.lm2#L2765):**

```lm2
video\nestegg\nestegg_track_type(input_context input_track)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2934)

Источник: [nestegg.h:291](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L291) · [nestegg.h:298](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_type](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)


<a id="method-capi_086d87a73a2b1579"></a>
## `nestegg_track_video_params`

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

Запросите parameter видео, указанные `track.`.

**Результат:** 0 Успех.
Ошибка -1.

**Форма вызова [`nestegg_track_video_params`](../video.lm2#L2853):**

```lm2
video\nestegg\nestegg_track_video_params(input_context input_track input_params)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:3146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3146)

Источник: [nestegg.h:336](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L336) · [nestegg.h:342](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_video_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)


<a id="method-capi_e8192bcbe59db5ff"></a>
## `nestegg_tstamp_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@nestegg` | context stream инициализируется #nestegg_init. |
| `scale` | `@uint64_t` | Хранение запрошенного масштабного коэффициента. |

**Тип результата LMX:** `int`.

```c
int nestegg_tstamp_scale ( nestegg * context , uint64_t * scale )
```

Запросите масштаб tstamp медиапотока в наносекундах.

**Результат:** 0 Успех.
Ошибка -1.

Примечание. timestamp, представленные negtegg, масштабируются на это значение перед представлением вызывающему объекту.

**Форма вызова [`nestegg_tstamp_scale`](../video.lm2#L2731):**

```lm2
video\nestegg\nestegg_tstamp_scale(input_context input_scale)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [nestegg.c:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2787)

Источник: [nestegg.h:242](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L242) · [nestegg.h:249](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_tstamp_scale](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)
