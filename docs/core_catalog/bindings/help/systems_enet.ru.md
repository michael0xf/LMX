# systems:enet — справка по методам

Закреплённая версия исходников: `v1.3.18`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `enet_list_size`

Инициализируем список ENet через `enet_list_clear` и добавим в него три разных узла. Проверим длину очереди.

```lm2
QueuedItems:
    @net\enet\ENetList: queue
    return: size_t
    run:
        return: net\enet\enet_list_size(queue)
```

Функция насчитает 3 узла. Служебный узел границы списка в длину не входит.

[`enet_list_size`](#method-capi_7c035c48814806b1)

## Практические примеры

- [Дополнить пакет ENet перед отправкой](#scenario-more_systems_enet_packet_resize)

## Примеры вызовов

[`enet_host_channel_limit`](#worked-capi_031a97569f2c730e) · [`enet_linked_version`](#worked-capi_e9f8f3732a9cfb93) · [`enet_packet_resize`](#worked-capi_f5b2ccadcaf39144) · [`enet_peer_receive`](#worked-capi_289a493a5e43989a)

[`enet_protocol_command_size`](#worked-capi_b5516530af5164eb) · [`enet_time_get`](#worked-capi_ba04ff619bdb43b3)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_19318b3d400c50b3"></a>
## `enet_address_get_host`

Пытается выполнить обратный поиск field хоста в parameter адреса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `const: @ENetAddress` | адрес, используемый для обратного поиска |
| `hostName` | `@char` | место назначения для имени не должно быть NULL |
| `nameLength` | `size_t` | максимальная длина hostName. |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_get_host ( const ENetAddress * address , char * hostName , size_t nameLength )
```

**Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

**Форма вызова [`enet_address_get_host`](../net.lm2#L9453):**

```lm2
net\enet\enet_address_get_host(input_address input_hostName input_nameLength)
```

**Реализация C — варианты исходников:** [unix.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-192) · [win32.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-121)

Источник: [enet.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-550) · [Адаптер LMX: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9442) · [enet.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-558) · [Адаптер LMX: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9442)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:558 (enet: enet_address_get_host)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-558) · [Адаптер LMX: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9442)


<a id="method-capi_1eef69c015e6b309"></a>
## `enet_address_get_host_ip`

Предоставляет печатную форму адреса IP, указанного в parameter адреса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `const: @ENetAddress` | адрес напечатан |
| `hostName` | `@char` | место назначения для имени не должно быть NULL |
| `nameLength` | `size_t` | максимальная длина hostName. |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_get_host_ip ( const ENetAddress * address , char * hostName , size_t nameLength )
```

**Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

**Форма вызова [`enet_address_get_host_ip`](../net.lm2#L9462):**

```lm2
net\enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
```

**Реализация C — варианты исходников:** [unix.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-172) · [win32.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-105)

Источник: [enet.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9442) · [enet.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9442)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:548 (enet: enet_address_get_host_ip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9442)


<a id="method-capi_d6f0944f0ff4b699"></a>
## `enet_address_set_host`

Пытается разрешить хост, указанный в parameter hostName, и в случае успеха устанавливает field хоста в parameter адреса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@ENetAddress` | пункт назначения для сохранения разрешенного адреса |
| `hostName` | `const: @char` | имя хоста для поиска |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_set_host ( ENetAddress * address , const char * hostName )
```

**Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

**Форма вызова [`enet_address_set_host`](../net.lm2#L9078):**

```lm2
net\enet\enet_address_set_host(input_address input_hostName)
```

**Реализация C — варианты исходников:** [unix.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-117) · [win32.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-90)

Источник: [enet.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-530) · [Адаптер LMX: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9068) · [enet.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9068)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:538 (enet: enet_address_set_host)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9068)


<a id="method-capi_23884bc6b11fd201"></a>
## `enet_address_set_host_ip`

Пытается проанализировать печатную форму адреса IP в parameter hostName и в случае успеха устанавливает field хоста в parameter адреса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@ENetAddress` | место назначения для хранения проанализированного адреса IP |
| `hostName` | `const: @char` | IP адрес для анализа |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_set_host_ip ( ENetAddress * address , const char * hostName )
```

**Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

**Форма вызова [`enet_address_set_host_ip`](../net.lm2#L9087):**

```lm2
net\enet\enet_address_set_host_ip(input_address input_hostName)
```

**Реализация C — варианты исходников:** [unix.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-104) · [win32.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-64)

Источник: [enet.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-520) · [Адаптер LMX: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9068) · [enet.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-528) · [Адаптер LMX: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9068)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:528 (enet: enet_address_set_host_ip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-528) · [Адаптер LMX: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9068)


<a id="method-capi_b3a8b3aa63ccd350"></a>
## `enet_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @ENetBuffer` | Участки байтов, последовательность которых включается в контрольную сумму. † |
| `arg2` | `size_t` | Число участков байтов в переданном массиве буферов. † |

**Тип результата LMX:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_crc32 ( const ENetBuffer * , size_t )
```

**Нативный результат:** `enet_uint32`.

**Форма вызова [`enet_crc32`](../net.lm2#L9496):**

```lm2
net\enet\enet_crc32(input_arg1 input_arg2)
```

**Реализация C:** [packet.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-138)

Источник: [enet.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-565) · [Адаптер LMX: net.lm2:9489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9489) · [packet.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:565 (enet: enet_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-565) · [Адаптер LMX: net.lm2:9489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9489)


<a id="method-capi_d687bcd92a334e83"></a>
## `enet_deinitialize`

Отключает ENet глобально. Должен вызываться при выходе из программы, инициализировавшей ENet.

### Аргументы

Без аргументов.

```c
ENET_API void enet_deinitialize ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_deinitialize`](../net.lm2#L9547):**

```lm2
net\enet\enet_deinitialize()
```

**Реализация C — варианты исходников:** [unix.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-73) · [win32.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-38)

Источник: [enet.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:9542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9542) · [enet.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-474) · [Адаптер LMX: net.lm2:9542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9542)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:474 (enet: enet_deinitialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-474) · [Адаптер LMX: net.lm2:9542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9542)


<a id="method-capi_d538aad89a218910"></a>
## `enet_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Выделенная ENet память для освобождения. † |

```c
extern void enet_free ( void * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_free`](../net.lm2#L9556):**

```lm2
net\enet\enet_free(input_arg1)
```

**Реализация C:** [callbacks.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-49)

Источник: [callbacks.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-22) · [Адаптер LMX: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9552) · [callbacks.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-49)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: callbacks.h:22 (enet: enet_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-22) · [Адаптер LMX: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9552)


<a id="method-capi_66940a52dc133bf4"></a>
## `enet_host_bandwidth_limit`

Регулирует ограничения пропускной способности хоста. parameter входящей и исходящей полосы пропускания идентичны по function parameter, указанным в enet_host_create().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для настройки |
| `arg2` | `enet_uint32` | новая входящая полоса пропускания |
| `arg3` | `enet_uint32` | новая исходящая полоса пропускания |

```c
ENET_API void enet_host_bandwidth_limit ( ENetHost * , enet_uint32 , enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_host_bandwidth_limit`](../net.lm2#L9101):**

```lm2
net\enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [host.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-331)

Источник: [host.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-323) · [enet.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:9092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9092)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:577 (enet: enet_host_bandwidth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:9092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9092)


<a id="method-capi_cfc8bbf50881d96e"></a>
## `enet_host_bandwidth_throttle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | Локальный узел ENet с сокетом, участниками, очередями событий и настройками пропускной способности и сжатия. † |

```c
extern void enet_host_bandwidth_throttle ( ENetHost * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_host_bandwidth_throttle`](../net.lm2#L9581):**

```lm2
net\enet\enet_host_bandwidth_throttle(input_arg1)
```

**Реализация C:** [host.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-339)

Источник: [enet.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-578) · [Адаптер LMX: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9576) · [host.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-339)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:578 (enet: enet_host_bandwidth_throttle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-578) · [Адаптер LMX: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9576)


<a id="method-capi_4dcc7ce8c879559e"></a>
## `enet_host_broadcast`

Ставит packet в queue для отправки всем узлам, связанным с хостом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост, на который будет транслироваться packet |
| `arg2` | `enet_uint8` | канал, на котором будет транслироваться |
| `arg3` | `@ENetPacket` | packet для трансляции |

```c
ENET_API void enet_host_broadcast ( ENetHost * , enet_uint8 , ENetPacket * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_host_broadcast`](../net.lm2#L9115):**

```lm2
net\enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [host.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-272)

Источник: [host.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-266) · [enet.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-573) · [Адаптер LMX: net.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:573 (enet: enet_host_broadcast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-573) · [Адаптер LMX: net.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9106)


<a id="method-capi_031a97569f2c730e"></a>
## `enet_host_channel_limit`

Ограничивает максимально разрешенные каналы будущих входящих соединений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для ограничения |
| `arg2` | `size_t` | максимальное количество разрешенных каналов; если 0, то это эквивалентно ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |

```c
ENET_API void enet_host_channel_limit ( ENetHost * , size_t )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_host_channel_limit`](../net.lm2#L9190):**

```lm2
net\enet\enet_host_channel_limit(input_arg1 input_arg2)
```

<a id="worked-capi_031a97569f2c730e"></a>
**Пример на LMX · `enet_host_channel_limit`**

Посчитаем вызовы `enet_host_channel_limit` при обработке очередного элемента.

```lm2
if: hasItem
    net\enet\enet_host_channel_limit(inputENetHost1 inputSizeT2)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [host.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-311)

Источник: [host.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-306) · [enet.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:576 (enet: enet_host_channel_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9182)


<a id="method-capi_9231fb418f86124f"></a>
## `enet_host_check_events`

Проверяет наличие событий в очереди на хосте и отправляет одно из них, если оно доступно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для проверки событий |
| `arg2` | `@ENetEvent` | structure события, в которой будут размещены сведения о событии, если они доступны |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_host_check_events ( ENetHost * , ENetEvent * )
```

**Результат:** > 0, если событие было отправлено. 0, если событий нет. < 0 в случае сбоя.

**Форма вызова [`enet_host_check_events`](../net.lm2#L9129):**

```lm2
net\enet\enet_host_check_events(input_arg1 input_arg2)
```

**Реализация C:** [protocol.c:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1769)

Источник: [protocol.c:1759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1759) · [enet.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-570) · [Адаптер LMX: net.lm2:9120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:570 (enet: enet_host_check_events)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-570) · [Адаптер LMX: net.lm2:9120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9120)


<a id="method-capi_07cc1209f93ed7b7"></a>
## `enet_host_compress`

Устанавливает компрессор packet, который хост должен использовать для сжатия и распаковки packet.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост, чтобы включить или отключить сжатие для |
| `arg2` | `const: @ENetCompressor` | callback для компрессора packet; если NULL, то сжатие отключено |

```c
ENET_API void enet_host_compress ( ENetHost * , const ENetCompressor * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_host_compress`](../net.lm2#L9177):**

```lm2
net\enet\enet_host_compress(input_arg1 input_arg2)
```

**Реализация C:** [host.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-295)

Источник: [host.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-290) · [enet.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-574) · [Адаптер LMX: net.lm2:9170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9170)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:574 (enet: enet_host_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-574) · [Адаптер LMX: net.lm2:9170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9170)


<a id="method-capi_9c5b94a085865ed4"></a>
## `enet_host_compress_with_range_coder`

Устанавливает компрессор packet, который должен использовать хост, в кодировщик диапазона по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `host` | `@ENetHost` | хост, чтобы включить кодер диапазона для |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_host_compress_with_range_coder ( ENetHost * host )
```

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_host_compress_with_range_coder`](../net.lm2#L9604):**

```lm2
net\enet\enet_host_compress_with_range_coder(input_host)
```

**Реализация C:** [compress.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-638)

Источник: [compress.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-633) · [enet.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9597)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:575 (enet: enet_host_compress_with_range_coder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9597)


<a id="method-capi_cc3996afb49ea388"></a>
## `enet_host_connect`

Инициирует соединение с внешним хостом. Возвращенный узел не завершит соединение до тех пор, пока enet_host_service() не уведомит о событии ENET_EVENT_TYPE_CONNECT для узла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост ищет соединение |
| `arg2` | `const: @ENetAddress` | пункт назначения для связи |
| `arg3` | `size_t` | количество каналов для выделения |
| `arg4` | `enet_uint32` | пользовательские данные, передаваемые принимающему хосту |

**Тип результата LMX:** `@ENetPeer`.

```c
ENET_API ENetPeer * enet_host_connect ( ENetHost * , const ENetAddress * , size_t , enet_uint32 )
```

**Результат:** одноранговый узел, представляющий внешний хост в случае успеха, NULL в случае неудачи

**Форма вызова [`enet_host_connect`](../net.lm2#L9165):**

```lm2
net\enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [host.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-184)

Источник: [host.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-174) · [enet.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-569) · [Адаптер LMX: net.lm2:9151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:569 (enet: enet_host_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-569) · [Адаптер LMX: net.lm2:9151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9151)


<a id="method-capi_d2bf17e64f0360d4"></a>
## `enet_host_create`

Создает хост для общения с одноранговыми узлами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @ENetAddress` | адрес, по которому другие узлы могут подключаться к этому хосту.  Если NULL, ни один одноранговый узел не может подключиться к хосту. |
| `arg2` | `size_t` | максимальное количество пиров, которое должно быть выделено для хоста. |
| `arg3` | `size_t` | максимальное количество разрешенных каналов; если 0, то это эквивалентно ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |
| `arg4` | `enet_uint32` | нисходящая полоса пропускания хоста в byte/секунду; если 0, ENet предполагает неограниченную пропускную способность. |
| `arg5` | `enet_uint32` | восходящая полоса пропускания хоста в byte/секунду; если 0, ENet предполагает неограниченную пропускную способность. |

**Тип результата LMX:** `@ENetHost`.

```c
ENET_API ENetHost * enet_host_create ( const ENetAddress * , size_t , size_t , enet_uint32 , enet_uint32 )
```

**Результат:** хост в случае успеха и NULL в случае неудачи

**Форма вызова [`enet_host_create`](../net.lm2#L9484):**

```lm2
net\enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ENet будет стратегически отбрасывать packet на определенных сторонах соединения между хостами, чтобы гарантировать, что пропускная способность хоста не будет перегружена.  parameter полосы пропускания также определяют размер окна соединения, который ограничивает количество надежных packet, которые могут находиться в пути в любой момент времени.

</details>

**Реализация C:** [host.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-29)

Источник: [host.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-13) · [enet.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-567) · [Адаптер LMX: net.lm2:9467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:567 (enet: enet_host_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-567) · [Адаптер LMX: net.lm2:9467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9467)


<a id="method-capi_f2a35b058b676fe3"></a>
## `enet_host_destroy`

Уничтожает хост и все связанные с ним ресурсы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | pointer на хост, который нужно уничтожить |

```c
ENET_API void enet_host_destroy ( ENetHost * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_host_destroy`](../net.lm2#L9587):**

```lm2
net\enet\enet_host_destroy(input_arg1)
```

**Реализация C:** [host.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-141)

Источник: [host.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-137) · [enet.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-568) · [Адаптер LMX: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9576)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:568 (enet: enet_host_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-568) · [Адаптер LMX: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9576)


<a id="method-capi_176ee1420728e47a"></a>
## `enet_host_flush`

Отправляет все packet, находящиеся в очереди на указанном хосте, назначенным узлам.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для промывки |

```c
ENET_API void enet_host_flush ( ENetHost * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_host_flush`](../net.lm2#L9593):**

```lm2
net\enet\enet_host_flush(input_arg1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

эту function необходимо использовать только в случаях, когда необходимо отправить packet в очереди раньше, чем при вызове enet_host_service().

</details>

**Реализация C:** [protocol.c:1752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1752)

Источник: [protocol.c:1745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1745) · [enet.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-572) · [Адаптер LMX: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9576)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:572 (enet: enet_host_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-572) · [Адаптер LMX: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9576)


<a id="method-capi_f654efcba3a07e3f"></a>
## `enet_host_random`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | Локальный узел ENet с сокетом, участниками, очередями событий и настройками пропускной способности и сжатия. † |

**Тип результата LMX:** `enet_uint32`.

```c
extern enet_uint32 enet_host_random ( ENetHost * )
```

**Нативный результат:** `enet_uint32`.

**Форма вызова [`enet_host_random`](../net.lm2#L9572):**

```lm2
net\enet\enet_host_random(input_arg1)
```

**Реализация C:** [host.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-165)

Источник: [enet.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-580) · [Адаптер LMX: net.lm2:9566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9566) · [host.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:580 (enet: enet_host_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-580) · [Адаптер LMX: net.lm2:9566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9566)


<a id="method-capi_77aa20150b1ea626"></a>
## `enet_host_random_seed`

### Аргументы

Без аргументов.

**Тип результата LMX:** `enet_uint32`.

```c
extern enet_uint32 enet_host_random_seed ( void )
```

**Нативный результат:** `enet_uint32`.

**Форма вызова [`enet_host_random_seed`](../net.lm2#L9515):**

```lm2
net\enet\enet_host_random_seed()
```

**Реализация C — варианты исходников:** [unix.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-78) · [win32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-46)

Источник: [enet.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-579) · [Адаптер LMX: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9510)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:579 (enet: enet_host_random_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-579) · [Адаптер LMX: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9510)


<a id="method-capi_3153064a9e075cfd"></a>
## `enet_host_service`

Ожидает событий на указанном хосте и передает packet между хостом и его узлами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для обслуживания |
| `arg2` | `@ENetEvent` | structure событий, в которой будут размещены сведения о событии, если оно произойдет. Если событие == NULL, то никакие события не будут доставлены. |
| `arg3` | `enet_uint32` | количество миллисекунд, в течение которых ENet должен ожидать событий |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_host_service ( ENetHost * , ENetEvent * , enet_uint32 )
```

**Результат:** > 0, если событие произошло в течение указанного периода времени. 0, если событие не произошло. < 0 в случае сбоя.

**Форма вызова [`enet_host_service`](../net.lm2#L9146):**

```lm2
net\enet\enet_host_service(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Подробности из документации библиотеки</summary>

enet_host_service следует вызывать достаточно регулярно для адекватной производительности.

</details>

**Реализация C:** [protocol.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1794)

Источник: [protocol.c:1780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1780) · [enet.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-571) · [Адаптер LMX: net.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:571 (enet: enet_host_service)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-571) · [Адаптер LMX: net.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9134)


<a id="method-capi_0999b4a7787886f9"></a>
## `enet_initialize`

Инициализирует ENet глобально. Должен быть вызван перед использованием любых function в ENet.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
ENET_API int enet_initialize ( void )
```

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_initialize`](../net.lm2#L9531):**

```lm2
net\enet\enet_initialize()
```

**Реализация C — варианты исходников:** [unix.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-67) · [win32.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-16)

Источник: [enet.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:9524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9524) · [enet.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-459) · [Адаптер LMX: net.lm2:9524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9524)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:459 (enet: enet_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-459) · [Адаптер LMX: net.lm2:9524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9524)


<a id="method-capi_f2b4f130166b8ba7"></a>
## `enet_initialize_with_callbacks`

Инициализирует ENet глобально и предоставляет переопределяемые пользователем callback. Должен быть вызван перед использованием любых function в ENet. Не используйте enet_initialize(), если вы используете этот вариант. Убедитесь, что structure ENetCallbacks обнулена, чтобы любые дополнительные callback, добавленные в будущих версиях, были правильно проигнорированы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `version` | `ENetVersion` | необходимо указать константу ENET_VERSION, чтобы ENet знал, какую версию структуры ENetCallbacks использовать. |
| `inits` | `const: @ENetCallbacks` | переопределяемые пользователем callback, где любые callback NULL будут использовать значения по умолчанию ENet |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_initialize_with_callbacks ( ENetVersion version , const ENetCallbacks * inits )
```

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_initialize_with_callbacks`](../net.lm2#L9046):**

```lm2
net\enet\enet_initialize_with_callbacks(input_version input_inits)
```

**Реализация C:** [callbacks.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-11)

Источник: [enet.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-461) · [Адаптер LMX: net.lm2:9034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9034) · [enet.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-468) · [Адаптер LMX: net.lm2:9034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:468 (enet: enet_initialize_with_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-468) · [Адаптер LMX: net.lm2:9034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9034)


<a id="method-capi_e9f8f3732a9cfb93"></a>
## `enet_linked_version`

Предоставляет связанную версию библиотеки ENet.

### Аргументы

Без аргументов.

**Тип результата LMX:** `ENetVersion`.

```c
ENET_API ENetVersion enet_linked_version ( void )
```

**Результат:** номер версии

**Форма вызова [`enet_linked_version`](../net.lm2#L9507):**

```lm2
net\enet\enet_linked_version()
```

<a id="worked-capi_e9f8f3732a9cfb93"></a>
**Пример на LMX · `enet_linked_version`**

Соберём входные данные для `enet_linked_version` в одном описании метода.

```lm2
ReadEnetLinkedVersion:
    return: net\enet\ENetVersion
    run:
        return: net\enet\enet_linked_version()
```

При вызове `run` получим значение типа `ENetVersion`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [callbacks.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-32)

Источник: [enet.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:9500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9500) · [enet.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:9500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9500)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:480 (enet: enet_linked_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:9500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9500)


<a id="method-capi_d53b4e0c569f3d19"></a>
## `enet_list_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetList` | Головной узел интрузивного связанного списка, состав которого исследуется или сбрасывается. † |

```c
extern void enet_list_clear ( ENetList * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_list_clear`](../net.lm2#L9622):**

```lm2
net\enet\enet_list_clear(input_arg1)
```

**Реализация C:** [list.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-14)

Источник: [list.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-23) · [Адаптер LMX: net.lm2:9618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9618) · [list.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-14)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:23 (enet: enet_list_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-23) · [Адаптер LMX: net.lm2:9618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9618)


<a id="method-capi_a4023ab55bfbac26"></a>
## `enet_list_insert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetListIterator` | Итератор списка, определяющий место вставки либо удаляемый узел. † |
| `arg2` | `@` | Интрузивный узел списка для вставки в выбранную позицию. † |

**Тип результата LMX:** `ENetListIterator`.

```c
extern ENetListIterator enet_list_insert ( ENetListIterator , void * )
```

**Нативный результат:** `ENetListIterator`.

**Форма вызова [`enet_list_insert`](../net.lm2#L8860):**

```lm2
net\enet\enet_list_insert(input_arg1 input_arg2)
```

**Реализация C:** [list.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-21)

Источник: [list.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-25) · [Адаптер LMX: net.lm2:8853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8853) · [list.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-21)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:25 (enet: enet_list_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-25) · [Адаптер LMX: net.lm2:8853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8853)


<a id="method-capi_12239a8a449f4f6a"></a>
## `enet_list_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetListIterator` | Итератор списка, определяющий место вставки либо удаляемый узел. † |
| `arg2` | `@` | Первый или последний узел, ограничивающий перемещаемый участок списка. † |
| `arg3` | `@` | Первый или последний узел, ограничивающий перемещаемый участок списка. † |

**Тип результата LMX:** `ENetListIterator`.

```c
extern ENetListIterator enet_list_move ( ENetListIterator , void * , void * )
```

**Нативный результат:** `ENetListIterator`.

**Форма вызова [`enet_list_move`](../net.lm2#L8873):**

```lm2
net\enet\enet_list_move(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [list.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-44)

Источник: [list.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-27) · [Адаптер LMX: net.lm2:8865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8865) · [list.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:27 (enet: enet_list_move)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-27) · [Адаптер LMX: net.lm2:8865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8865)


<a id="method-capi_a378d1f975619f59"></a>
## `enet_list_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetListIterator` | Итератор списка, определяющий место вставки либо удаляемый узел. † |

**Тип результата LMX:** `@`.

```c
extern void * enet_list_remove ( ENetListIterator )
```

**Нативный результат:** `void *`.

**Форма вызова [`enet_list_remove`](../net.lm2#L8653):**

```lm2
net\enet\enet_list_remove(input_arg1)
```

**Реализация C:** [list.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-35)

Источник: [list.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-26) · [Адаптер LMX: net.lm2:8648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8648) · [list.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-35)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:26 (enet: enet_list_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-26) · [Адаптер LMX: net.lm2:8648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8648)


<a id="method-capi_7c035c48814806b1"></a>
## `enet_list_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetList` | Головной узел интрузивного связанного списка, состав которого исследуется или сбрасывается. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t enet_list_size ( ENetList * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`enet_list_size`](../net.lm2#L9614):**

```lm2
net\enet\enet_list_size(input_arg1)
```

**Реализация C:** [list.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-62)

Источник: [list.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-29) · [Адаптер LMX: net.lm2:9609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9609) · [list.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: list.h:29 (enet: enet_list_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=ru#line-29) · [Адаптер LMX: net.lm2:9609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9609)


<a id="method-capi_6934a297d9649cfd"></a>
## `enet_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `size_t` | Запрошенный размер выделяемой памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
extern void * enet_malloc ( size_t )
```

**Нативный результат:** `void *`.

**Форма вызова [`enet_malloc`](../net.lm2#L9689):**

```lm2
net\enet\enet_malloc(input_arg1)
```

**Реализация C:** [callbacks.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-38)

Источник: [callbacks.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-17) · [Адаптер LMX: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9684) · [callbacks.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-21) · [Адаптер LMX: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9684) · [callbacks.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-17) · [Адаптер LMX: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9684) · [callbacks.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-38)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: callbacks.h:21 (enet: enet_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=ru#line-21) · [Адаптер LMX: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9684)


<a id="method-capi_fb15a872bee1a47c"></a>
## `enet_packet_create`

Создает packet, который может быть отправлен партнеру.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @` | исходное содержимое данных packet; данные packet останутся неинициализированными, если данные имеют вид NULL. |
| `arg2` | `size_t` | размер данных, выделенных для этого packet |
| `arg3` | `enet_uint32` | flag для этого packet, как описано для structure ENetPacket. |

**Тип результата LMX:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_packet_create ( const void * , size_t , enet_uint32 )
```

**Результат:** packet в случае успеха, NULL в случае неудачи

**Форма вызова [`enet_packet_create`](../net.lm2#L9063):**

```lm2
net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [packet.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-20)

Источник: [packet.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-13) · [enet.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-562) · [Адаптер LMX: net.lm2:9051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9051)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:562 (enet: enet_packet_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-562) · [Адаптер LMX: net.lm2:9051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9051)

<a id="scenario-more_systems_enet_packet_resize"></a>
**Дополнить пакет ENet перед отправкой**

Создадим надёжный пакет из четырёх байтов и расширим его до шести. Пакет владеет копией полезных данных; сетевое соединение здесь не нужно.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_enet.lm2"

MoreSystemsEnetPacketResize:
    return: int
    run:
        []uchar: first := [1 2 3 4]
        @net\enet\ENetPacket: packet := net\enet\enet_packet_create(@first[0] 4 EnetNative\ENET_PACKET_FLAG_RELIABLE())
        Standard\assert(packet != 0 && packet\dataLength = 4)
        Standard\assert(net\enet\enet_packet_resize(packet 6) = 0)
        Standard\assert(packet\dataLength = 6 && Standard\memcmp(packet\data @first[0] 4) = 0)
        packet\data[4] := 5
        packet\data[5] := 6
        Standard\assert(packet\data[0] = 1 && packet\data[5] = 6)
        Standard\assert(packet\flags & EnetNative\ENET_PACKET_FLAG_RELIABLE())
        net\enet\enet_packet_destroy(packet)
        Standard\puts("ENet packet: 6 bytes, reliable flag preserved")
        return: 0
```

Первые четыре байта сохраняются, последние два заполняются приложением. После проверки длины и содержимого пакет уничтожается.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_bc4f91bd7cb1a65d"></a>
## `enet_packet_destroy`

Уничтожает packet и освобождает его данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPacket` | packet, подлежащий уничтожению |

```c
ENET_API void enet_packet_destroy ( ENetPacket * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_packet_destroy`](../net.lm2#L9632):**

```lm2
net\enet\enet_packet_destroy(input_arg1)
```

**Реализация C:** [packet.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-57)

Источник: [packet.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-53) · [enet.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-563) · [Адаптер LMX: net.lm2:9627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9627)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:563 (enet: enet_packet_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-563) · [Адаптер LMX: net.lm2:9627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9627)


<a id="method-capi_f5b2ccadcaf39144"></a>
## `enet_packet_resize`

Пытается изменить размер данных в packet до длины, указанной в parameter dataLength.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPacket` | packet для изменения размера |
| `arg2` | `size_t` | новый размер пакетных данных |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_packet_resize ( ENetPacket * , size_t )
```

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_packet_resize`](../net.lm2#L9204):**

```lm2
net\enet\enet_packet_resize(input_arg1 input_arg2)
```

<a id="worked-capi_f5b2ccadcaf39144"></a>
**Пример на LMX · `enet_packet_resize`**

Проверим, успешно ли завершился вызов `enet_packet_resize`.

```lm2
int:
    status := net\enet\enet_packet_resize(inputENetPacket1 inputSizeT2)
    succeeded := status = 0
```

При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

**Реализация C:** [packet.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-77)

Источник: [packet.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-70) · [enet.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-564) · [Адаптер LMX: net.lm2:9195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9195)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:564 (enet: enet_packet_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-564) · [Адаптер LMX: net.lm2:9195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9195)


<a id="method-capi_c325e5a3b04d492e"></a>
## `enet_peer_disconnect`

Запросите отключение от узла. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для запроса отключения |
| `arg2` | `enet_uint32` | данные, описывающие отключение |

```c
ENET_API void enet_peer_disconnect ( ENetPeer * , enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_disconnect`](../net.lm2#L9229):**

```lm2
net\enet\enet_peer_disconnect(input_arg1 input_arg2)
```

**Реализация C:** [peer.c:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-538)

Источник: [peer.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-531) · [enet.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-588) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:588 (enet: enet_peer_disconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-588) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)


<a id="method-capi_1950d17151ecb8c9"></a>
## `enet_peer_disconnect_later`

Запросите отключение от узла, но только после отправки всех стоящих в очереди исходящих packet. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для запроса отключения |
| `arg2` | `enet_uint32` | данные, описывающие отключение |

```c
ENET_API void enet_peer_disconnect_later ( ENetPeer * , enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_disconnect_later`](../net.lm2#L9237):**

```lm2
net\enet\enet_peer_disconnect_later(input_arg1 input_arg2)
```

**Реализация C:** [peer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-592)

Источник: [peer.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-585) · [enet.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-590) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:590 (enet: enet_peer_disconnect_later)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-590) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)


<a id="method-capi_6060085453caaf07"></a>
## `enet_peer_disconnect_now`

Принудительно отключиться от узла. Событие ENET_EVENT_DISCONNECT генерироваться не будет. Внешний узел не гарантированно получит уведомление об отключении и сбрасывается сразу после возврата из этой function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для отключения |
| `arg2` | `enet_uint32` | данные, описывающие отключение |

```c
ENET_API void enet_peer_disconnect_now ( ENetPeer * , enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_disconnect_now`](../net.lm2#L9246):**

```lm2
net\enet\enet_peer_disconnect_now(input_arg1 input_arg2)
```

**Реализация C:** [peer.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-507)

Источник: [peer.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-499) · [enet.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-589) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:589 (enet: enet_peer_disconnect_now)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-589) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)


<a id="method-capi_7dc1e2c6dd57cb4c"></a>
## `enet_peer_dispatch_incoming_reliable_commands`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `@ENetChannel` | Состояние канала участника с нумерацией и ожидающими надёжными и ненадёжными входящими командами. † |
| `arg3` | `@ENetIncomingCommand` | Полученная команда в очереди с пакетом и состоянием фрагментов и сборки. † |

```c
extern void enet_peer_dispatch_incoming_reliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_dispatch_incoming_reliable_commands`](../net.lm2#L9307):**

```lm2
net\enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [peer.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-808)

Источник: [enet.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9298) · [peer.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-808)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:600 (enet: enet_peer_dispatch_incoming_reliable_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9298)


<a id="method-capi_121daf251e11445c"></a>
## `enet_peer_dispatch_incoming_unreliable_commands`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `@ENetChannel` | Состояние канала участника с нумерацией и ожидающими надёжными и ненадёжными входящими командами. † |
| `arg3` | `@ENetIncomingCommand` | Полученная команда в очереди с пакетом и состоянием фрагментов и сборки. † |

```c
extern void enet_peer_dispatch_incoming_unreliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_dispatch_incoming_unreliable_commands`](../net.lm2#L9315):**

```lm2
net\enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [peer.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-725)

Источник: [enet.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9298) · [peer.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-725)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:599 (enet: enet_peer_dispatch_incoming_unreliable_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9298)


<a id="method-capi_5ae0330c30d19e1f"></a>
## `enet_peer_has_outgoing_commands`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |

**Тип результата LMX:** `int`.

```c
extern int enet_peer_has_outgoing_commands ( ENetPeer * )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_peer_has_outgoing_commands`](../net.lm2#L9643):**

```lm2
net\enet\enet_peer_has_outgoing_commands(input_arg1)
```

**Реализация C:** [peer.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-575)

Источник: [enet.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-594) · [Адаптер LMX: net.lm2:9637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9637) · [peer.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-575)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:594 (enet: enet_peer_has_outgoing_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-594) · [Адаптер LMX: net.lm2:9637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9637)


<a id="method-capi_41efd8f67f308ac1"></a>
## `enet_peer_on_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |

```c
extern void enet_peer_on_connect ( ENetPeer * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_on_connect`](../net.lm2#L9652):**

```lm2
net\enet\enet_peer_on_connect(input_arg1)
```

**Реализация C:** [peer.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-353)

Источник: [enet.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-601) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647) · [peer.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:601 (enet: enet_peer_on_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-601) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647)


<a id="method-capi_59b59a7f1d84b768"></a>
## `enet_peer_on_disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |

```c
extern void enet_peer_on_disconnect ( ENetPeer * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_on_disconnect`](../net.lm2#L9658):**

```lm2
net\enet\enet_peer_on_disconnect(input_arg1)
```

**Реализация C:** [peer.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-365)

Источник: [enet.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647) · [peer.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-365)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:602 (enet: enet_peer_on_disconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647)


<a id="method-capi_5c9e4bc633700f75"></a>
## `enet_peer_ping`

Отправляет запрос ping партнеру. Запросы ping учитываются в среднем времени прохождения туда и обратно, как указано в field roundTripTime в structure ENetPeer. ENet автоматически проверяет все подключенные узлы через определенные промежутки времени, однако эту function можно вызывать для обеспечения более частых запросов проверки связи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | место назначения для запроса ping |

```c
ENET_API void enet_peer_ping ( ENetPeer * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_ping`](../net.lm2#L9666):**

```lm2
net\enet\enet_peer_ping(input_arg1)
```

**Реализация C:** [peer.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-446)

Источник: [peer.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-438) · [enet.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-584) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:584 (enet: enet_peer_ping)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-584) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647)


<a id="method-capi_3c4113e5ab3f07b0"></a>
## `enet_peer_ping_interval`

Устанавливает интервал, с которым пинги будут отправляться одноранговому узлу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | партнер для корректировки |
| `arg2` | `enet_uint32` | интервал отправки пингов; по умолчанию ENET_PEER_PING_INTERVAL, если 0 |

```c
ENET_API void enet_peer_ping_interval ( ENetPeer * , enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_ping_interval`](../net.lm2#L9253):**

```lm2
net\enet\enet_peer_ping_interval(input_arg1 input_arg2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пинги используются как для мониторинга работоспособности соединения, так и для динамической регулировки дроссельной заслонки в периоды низкого трафика, чтобы дроссельная заслонка имела разумную реакцию во время пиков трафика.

</details>

**Реализация C:** [peer.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-469)

Источник: [peer.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-459) · [enet.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-585) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:585 (enet: enet_peer_ping_interval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-585) · [Адаптер LMX: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9221)


<a id="method-capi_eb73d3dd42a634a3"></a>
## `enet_peer_queue_acknowledgement`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `const: @ENetProtocol` | Заголовок команды сетевого протокола и её поля для постановки в очередь или подтверждения. † |
| `arg3` | `enet_uint16` | Время передачи из полученной команды, возвращаемое в подтверждении. † |

**Тип результата LMX:** `@ENetAcknowledgement`.

```c
extern ENetAcknowledgement * enet_peer_queue_acknowledgement ( ENetPeer * , const ENetProtocol * , enet_uint16 )
```

**Нативный результат:** `ENetAcknowledgement *`.

**Форма вызова [`enet_peer_queue_acknowledgement`](../net.lm2#L9365):**

```lm2
net\enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [peer.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-605)

Источник: [enet.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-598) · [Адаптер LMX: net.lm2:9354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9354) · [peer.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-605)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:598 (enet: enet_peer_queue_acknowledgement)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-598) · [Адаптер LMX: net.lm2:9354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9354)


<a id="method-capi_7160313a754e0c09"></a>
## `enet_peer_queue_incoming_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `const: @ENetProtocol` | Заголовок команды сетевого протокола и её поля для постановки в очередь или подтверждения. † |
| `arg3` | `const: @` | Принятые байты полезных данных пакета для связывания с командой в очереди. † |
| `arg4` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `arg5` | `enet_uint32` | Флаги пакета, описывающие надёжность и обработку фрагментов принятых данных. † |
| `arg6` | `enet_uint32` | Число фрагментов входящей команды или пакета. † |

**Тип результата LMX:** `@ENetIncomingCommand`.

```c
extern ENetIncomingCommand * enet_peer_queue_incoming_command ( ENetPeer * , const ENetProtocol * , const void * , size_t , enet_uint32 , enet_uint32 )
```

**Нативный результат:** `ENetIncomingCommand *`.

**Форма вызова [`enet_peer_queue_incoming_command`](../net.lm2#L9349):**

```lm2
net\enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [peer.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-847)

Источник: [enet.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9333) · [peer.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-847)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:597 (enet: enet_peer_queue_incoming_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9333)


<a id="method-capi_28692119266604f9"></a>
## `enet_peer_queue_outgoing_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `const: @ENetProtocol` | Заголовок команды сетевого протокола и её поля для постановки в очередь или подтверждения. † |
| `arg3` | `@ENetPacket` | Пакет с полезными данными, на которые ссылается исходящая команда. † |
| `arg4` | `enet_uint32` | Байтовое смещение фрагмента команды в полезных данных пакета. † |
| `arg5` | `enet_uint16` | Число байтов полезных данных пакета в этом фрагменте команды. † |

**Тип результата LMX:** `@ENetOutgoingCommand`.

```c
extern ENetOutgoingCommand * enet_peer_queue_outgoing_command ( ENetPeer * , const ENetProtocol * , ENetPacket * , enet_uint32 , enet_uint16 )
```

**Нативный результат:** `ENetOutgoingCommand *`.

**Форма вызова [`enet_peer_queue_outgoing_command`](../net.lm2#L9385):**

```lm2
net\enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [peer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-706)

Источник: [enet.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-596) · [Адаптер LMX: net.lm2:9370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9370) · [peer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-706)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:596 (enet: enet_peer_queue_outgoing_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-596) · [Адаптер LMX: net.lm2:9370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9370)


<a id="method-capi_289a493a5e43989a"></a>
## `enet_peer_receive`

Пытается исключить из очереди любой входящий packet, поставленный в очередь.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для удаления packet из очереди |
| `channelID` | `@enet_uint8` | удерживает канал ID канала, на котором packet был получен в случае успеха |

**Тип результата LMX:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_peer_receive ( ENetPeer * , enet_uint8 * channelID )
```

**Результат:** pointer на packet или NULL, если нет доступных входящих packet в очереди

**Форма вызова [`enet_peer_receive`](../net.lm2#L9399):**

```lm2
net\enet\enet_peer_receive(input_arg1 input_channelID)
```

<a id="worked-capi_289a493a5e43989a"></a>
**Пример на LMX · `enet_peer_receive`**

Сохраним адрес, возвращённый `enet_peer_receive`, и проверим его перед обращением к данным.

```lm2
@net\enet\ENetPacket: address := net\enet\enet_peer_receive(inputENetPeer1 channelID)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [peer.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-230)

Источник: [peer.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-224) · [enet.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-583) · [Адаптер LMX: net.lm2:9390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9390)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:583 (enet: enet_peer_receive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-583) · [Адаптер LMX: net.lm2:9390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9390)


<a id="method-capi_00573c214da3068a"></a>
## `enet_peer_reset`

Принудительно отключает одноранговый узел. Внешний хост, представленный одноранговым узлом, не уведомляется об отключении, и при его подключении к локальному хосту истечет timeout.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для принудительного отключения |

```c
ENET_API void enet_peer_reset ( ENetPeer * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_reset`](../net.lm2#L9673):**

```lm2
net\enet\enet_peer_reset(input_arg1)
```

**Реализация C:** [peer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-382)

Источник: [peer.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-376) · [enet.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-587) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:587 (enet: enet_peer_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-587) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647)


<a id="method-capi_daaa0ba8bd67a553"></a>
## `enet_peer_reset_queues`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |

```c
extern void enet_peer_reset_queues ( ENetPeer * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_reset_queues`](../net.lm2#L9679):**

```lm2
net\enet\enet_peer_reset_queues(input_arg1)
```

**Реализация C:** [peer.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-316)

Источник: [enet.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-593) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647) · [peer.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-316)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:593 (enet: enet_peer_reset_queues)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-593) · [Адаптер LMX: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9647)


<a id="method-capi_f0b12ca441a9b669"></a>
## `enet_peer_send`

Ставит packet в queue на отправку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | пункт назначения для packet |
| `arg2` | `enet_uint8` | канал, по которому можно отправить |
| `arg3` | `@ENetPacket` | packet для отправки |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_peer_send ( ENetPeer * , enet_uint8 , ENetPacket * )
```

**Результат:** 0 в случае успеха < 0 в случае неудачи

**Форма вызова [`enet_peer_send`](../net.lm2#L9293):**

```lm2
net\enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В случае успеха ENet примет на себя владение packet, и поэтому enet_packet_destroy в дальнейшем не следует вызывать к нему. В случае сбоя вызывающая сторона все равно должна уничтожить packet самостоятельно, поскольку ENet не поставила packet в очередь. Вызывающая сторона также может проверить field referenceCount packet после отправки, чтобы проверить, поставил ли ENet packet в очередь и, таким образом, увеличил referenceCount.

</details>

**Реализация C:** [peer.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-107)

Источник: [peer.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-92) · [enet.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-582) · [Адаптер LMX: net.lm2:9282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9282)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:582 (enet: enet_peer_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-582) · [Адаптер LMX: net.lm2:9282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9282)


<a id="method-capi_58e11d7479c3fa9c"></a>
## `enet_peer_setup_outgoing_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `@ENetOutgoingCommand` | Исходящая команда в очереди со смещениями пакета, номерами последовательности и состоянием повторной передачи. † |

```c
extern void enet_peer_setup_outgoing_command ( ENetPeer * , ENetOutgoingCommand * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_setup_outgoing_command`](../net.lm2#L9328):**

```lm2
net\enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
```

**Реализация C:** [peer.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-637)

Источник: [enet.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-595) · [Адаптер LMX: net.lm2:9320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9320) · [peer.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-637)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:595 (enet: enet_peer_setup_outgoing_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-595) · [Адаптер LMX: net.lm2:9320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9320)


<a id="method-capi_4843059d4dc2777a"></a>
## `enet_peer_throttle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `enet_uint32` | Измеренное время кругового обмена для обновления решения об ограничении пакетов участника. † |

**Тип результата LMX:** `int`.

```c
extern int enet_peer_throttle ( ENetPeer * , enet_uint32 )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_peer_throttle`](../net.lm2#L9217):**

```lm2
net\enet\enet_peer_throttle(input_arg1 input_arg2)
```

**Реализация C:** [peer.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-62)

Источник: [enet.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-592) · [Адаптер LMX: net.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9209) · [peer.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:592 (enet: enet_peer_throttle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-592) · [Адаптер LMX: net.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9209)


<a id="method-capi_d8eaace214de8a19"></a>
## `enet_peer_throttle_configure`

Настраивает parameter дроссельной заслонки для узла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для настройки |
| `arg2` | `enet_uint32` | интервал в миллисекундах, в течение которого измеряется наименьшее среднее значение RTT; значение по умолчанию — ENET_PEER_PACKET_THROTTLE_INTERVAL. |
| `arg3` | `enet_uint32` | скорость, с которой увеличивается вероятность дросселирования, поскольку среднее значение RTT снижается |
| `arg4` | `enet_uint32` | скорость уменьшения вероятности дросселирования по мере увеличения среднего значения RTT |

```c
ENET_API void enet_peer_throttle_configure ( ENetPeer * , enet_uint32 , enet_uint32 , enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_throttle_configure`](../net.lm2#L9268):**

```lm2
net\enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ненадежные packet отбрасываются ENet в ответ на изменяющиеся условия интернет-соединения с одноранговым узлом. Регулирование представляет собой вероятность того, что ненадежный packet не будет отброшен и, таким образом, отправлен ENet партнеру. Наименьшее среднее время прохождения туда и обратно от отправки надежного packet до получения его подтверждения измеряется в течение времени, заданного parameter интервала в миллисекундах.

Если измеренное время туда и обратно оказывается значительно меньше среднего времени туда и обратно, измеренного за интервал, то вероятность дросселирования увеличивается, чтобы разрешить больший трафик на величину, указанную в parameter ускорения, который является отношением к константе ENET_PEER_PACKET_THROTTLE_SCALE.

Если измеренное время туда и обратно оказывается значительно больше, чем среднее время туда и обратно, измеренное за интервал, то вероятность дросселирования уменьшается, чтобы ограничить трафик на величину, указанную в parameter замедления, который является отношением к константе ENET_PEER_PACKET_THROTTLE_SCALE. Если дроссель имеет значение ENET_PEER_PACKET_THROTTLE_SCALE, ENet не отбрасывает ненадежные packet, поэтому будет отправлено 100% всех ненадежных packet. Когда дроссель имеет значение 0, все ненадежные packet отбрасываются ENet, и поэтому будет отправлено 0% всех ненадежных packet.

Промежуточные значения дроссельной заслонки представляют собой промежуточные вероятности между 0% и 100% отправки ненадежных packet. Ограничения пропускной способности локальных и зарубежных хостов принимаются во внимание для определения разумного предела вероятности дросселирования, выше которого она не должна подниматься даже в самых лучших условиях.

</details>

**Реализация C:** [peer.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-43)

Источник: [peer.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-13) · [enet.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-591) · [Адаптер LMX: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:591 (enet: enet_peer_throttle_configure)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-591) · [Адаптер LMX: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9258)


<a id="method-capi_dab361d10782627b"></a>
## `enet_peer_timeout`

Устанавливает parameter timeout для однорангового узла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | партнер для корректировки |
| `arg2` | `enet_uint32` | лимит timeout; по умолчанию ENET_PEER_TIMEOUT_LIMIT, если 0 |
| `arg3` | `enet_uint32` | минимальный timeout; по умолчанию ENET_PEER_TIMEOUT_MINIMUM, если 0 |
| `arg4` | `enet_uint32` | максимальный timeout; по умолчанию ENET_PEER_TIMEOUT_MAXIMUM, если 0 |

```c
ENET_API void enet_peer_timeout ( ENetPeer * , enet_uint32 , enet_uint32 , enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_timeout`](../net.lm2#L9277):**

```lm2
net\enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
```

<details>
<summary>Подробности из документации библиотеки</summary>

parameter timeout управляет тем, как и когда партнер истечет по timeout из-за неспособности подтвердить надежный трафик. В значениях timeout используется экспоненциальный механизм отсрочки, при котором, если надежный packet не подтверждается в пределах, кратных среднему значению RTT плюс допуск на отклонение, timeout будет удваиваться, пока не достигнет установленного предела. Если timeout достигает этого предела и надежные packet были отправлены, но не подтверждены в течение определенного минимального периода времени, партнер будет отключен.

Альтернативно, если надежные packet были отправлены, но не подтверждены в течение определенного максимального периода времени, одноранговый узел будет отключен независимо от текущего предельного значения timeout.

</details>

**Реализация C:** [peer.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-492)

Источник: [peer.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-474) · [enet.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-586) · [Адаптер LMX: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:586 (enet: enet_peer_timeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-586) · [Адаптер LMX: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9258)


<a id="method-capi_b5516530af5164eb"></a>
## `enet_protocol_command_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `enet_uint8` | Код команды сетевого протокола ENet, размер кодирования которой запрашивается. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t enet_protocol_command_size ( enet_uint8 )
```

**Нативный результат:** `size_t`.

**Форма вызова [`enet_protocol_command_size`](../net.lm2#L8848):**

```lm2
net\enet\enet_protocol_command_size(input_arg1)
```

<a id="worked-capi_b5516530af5164eb"></a>
**Пример на LMX · `enet_protocol_command_size`**

Сравним результат `enet_protocol_command_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := net\enet\enet_protocol_command_size(inputEnetUint81)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [protocol.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-30)

Источник: [enet.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-609) · [Адаптер LMX: net.lm2:8843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8843) · [protocol.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-30)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:609 (enet: enet_protocol_command_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-609) · [Адаптер LMX: net.lm2:8843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8843)


<a id="method-capi_b2897c3dec76974c"></a>
## `enet_range_coder_compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Состояние диапазонного кодировщика с адаптивными вероятностными моделями и символами. † |
| `arg2` | `const: @ENetBuffer` | Массив исходных диапазонов байтов с данными пакета для сжатия. † |
| `arg3` | `size_t` | Число исходных диапазонов буферов пакета. † |
| `arg4` | `size_t` | Объявленное число входных байтов; данная реализация проверяет его на ненулевое значение, затем использует длины отдельных буферов. † |
| `arg5` | `@enet_uint8` | Целевой байтовый буфер пакета после диапазонного кодирования. † |
| `arg6` | `size_t` | Максимальное число сжатых байтов, помещающихся в выходном буфере. † |

**Тип результата LMX:** `size_t`.

```c
ENET_API size_t enet_range_coder_compress ( void * , const ENetBuffer * , size_t , size_t , enet_uint8 * , size_t )
```

**Нативный результат:** `size_t`.

**Форма вызова [`enet_range_coder_compress`](../net.lm2#L9419):**

```lm2
net\enet\enet_range_coder_compress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [compress.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-247)

Источник: [enet.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-606) · [Адаптер LMX: net.lm2:9404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9404)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:606 (enet: enet_range_coder_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-606) · [Адаптер LMX: net.lm2:9404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9404)


<a id="method-capi_dec1cb83e989efbe"></a>
## `enet_range_coder_create`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
ENET_API void * enet_range_coder_create ( void )
```

**Нативный результат:** `void *`.

**Форма вызова [`enet_range_coder_create`](../net.lm2#L9539):**

```lm2
net\enet\enet_range_coder_create()
```

**Реализация C:** [compress.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-49)

Источник: [enet.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-604) · [Адаптер LMX: net.lm2:9534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9534)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:604 (enet: enet_range_coder_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-604) · [Адаптер LMX: net.lm2:9534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9534)


<a id="method-capi_4d9398543313e134"></a>
## `enet_range_coder_decompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Модель сжатия и рабочее состояние диапазонного кодировщика. † |
| `arg2` | `const: @enet_uint8` | Исходные закодированные или входные байты для операции диапазонного кодировщика. † |
| `arg3` | `size_t` | Максимальное число потребляемых входных байтов. † |
| `arg4` | `@enet_uint8` | Место записи произведённых сжатых или распакованных байтов. † |
| `arg5` | `size_t` | Вместимость целевого буфера в байтах. † |

**Тип результата LMX:** `size_t`.

```c
ENET_API size_t enet_range_coder_decompress ( void * , const enet_uint8 * , size_t , enet_uint8 * , size_t )
```

**Нативный результат:** `size_t`.

**Форма вызова [`enet_range_coder_decompress`](../net.lm2#L9437):**

```lm2
net\enet\enet_range_coder_decompress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [compress.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-499)

Источник: [enet.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:9424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9424) · [compress.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-499)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:607 (enet: enet_range_coder_decompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:9424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9424)


<a id="method-capi_b425c33a8661a454"></a>
## `enet_range_coder_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Модель сжатия и рабочее состояние диапазонного кодировщика. † |

```c
ENET_API void enet_range_coder_destroy ( void * )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_range_coder_destroy`](../net.lm2#L9561):**

```lm2
net\enet\enet_range_coder_destroy(input_arg1)
```

**Реализация C:** [compress.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-59)

Источник: [enet.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9552) · [compress.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-59)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:605 (enet: enet_range_coder_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9552)


<a id="method-capi_2b5a0667c6356a64"></a>
## `enet_socket_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `@ENetAddress` | Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией. † |

**Тип результата LMX:** `ENetSocket`.

```c
ENET_API ENetSocket enet_socket_accept ( ENetSocket , ENetAddress * )
```

**Нативный результат:** `ENetSocket`.

**Форма вызова [`enet_socket_accept`](../net.lm2#L8937):**

```lm2
net\enet\enet_socket_accept(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [unix.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-404) · [win32.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-287)

Источник: [enet.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-503) · [Адаптер LMX: net.lm2:8930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8930) · [unix.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-404)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:503 (enet: enet_socket_accept)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-503) · [Адаптер LMX: net.lm2:8930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8930)


<a id="method-capi_55b4ee12db086ad9"></a>
## `enet_socket_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `const: @ENetAddress` | Локальный адрес для привязки сокета. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_bind ( ENetSocket , const ENetAddress * )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_bind`](../net.lm2#L8992):**

```lm2
net\enet\enet_socket_bind(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [unix.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-248) · [win32.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-143)

Источник: [enet.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-500) · [Адаптер LMX: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8985) · [unix.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:500 (enet: enet_socket_bind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-500) · [Адаптер LMX: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8985)


<a id="method-capi_8bd13727cd9bfd27"></a>
## `enet_socket_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `const: @ENetAddress` | Удалённый адрес для соединения. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_connect ( ENetSocket , const ENetAddress * )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_connect`](../net.lm2#L8998):**

```lm2
net\enet\enet_socket_connect(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [unix.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-385) · [win32.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-268)

Источник: [enet.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-504) · [Адаптер LMX: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8985) · [unix.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-385)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:504 (enet: enet_socket_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-504) · [Адаптер LMX: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8985)


<a id="method-capi_67d12146cf03a855"></a>
## `enet_socket_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocketType` | Тип обмена сокета, например потоковый или датаграммный. † |

**Тип результата LMX:** `ENetSocket`.

```c
ENET_API ENetSocket enet_socket_create ( ENetSocketType )
```

**Нативный результат:** `ENetSocket`.

**Форма вызова [`enet_socket_create`](../net.lm2#L8771):**

```lm2
net\enet\enet_socket_create(input_arg1)
```

**Реализация C — варианты исходников:** [unix.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-294) · [win32.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-189)

Источник: [enet.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-496) · [Адаптер LMX: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8766) · [enet.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-499) · [Адаптер LMX: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8766) · [enet.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-496) · [Адаптер LMX: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8766) · [unix.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:499 (enet: enet_socket_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-499) · [Адаптер LMX: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8766)


<a id="method-capi_459544fb1e50a070"></a>
## `enet_socket_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |

```c
ENET_API void enet_socket_destroy ( ENetSocket )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_socket_destroy`](../net.lm2#L8780):**

```lm2
net\enet\enet_socket_destroy(input_arg1)
```

**Реализация C — варианты исходников:** [unix.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-433) · [win32.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-316)

Источник: [enet.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:8776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8776) · [unix.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-433)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:511 (enet: enet_socket_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:8776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8776)


<a id="method-capi_ce0122f343d445d6"></a>
## `enet_socket_get_address`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `@ENetAddress` | Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_get_address ( ENetSocket , ENetAddress * )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_get_address`](../net.lm2#L8948):**

```lm2
net\enet\enet_socket_get_address(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [unix.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-273) · [win32.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-168)

Источник: [enet.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-501) · [Адаптер LMX: net.lm2:8941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8941) · [unix.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-273)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:501 (enet: enet_socket_get_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-501) · [Адаптер LMX: net.lm2:8941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8941)


<a id="method-capi_8ad77c281a13f935"></a>
## `enet_socket_get_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `ENetSocketOption` | Идентификатор запрашиваемого или настраиваемого параметра сокета. † |
| `arg3` | `@int` | Место записи значения выбранного параметра сокета. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_get_option ( ENetSocket , ENetSocketOption , int * )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_get_option`](../net.lm2#L8901):**

```lm2
net\enet\enet_socket_get_option(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [unix.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-362) · [win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-246)

Источник: [enet.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:8892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8892) · [unix.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-362)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:509 (enet: enet_socket_get_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:8892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8892)


<a id="method-capi_09a81d54f42de622"></a>
## `enet_socket_listen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `int` | Запрошенный предел ожидающих соединений слушающего сокета. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_listen ( ENetSocket , int )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_listen`](../net.lm2#L8925):**

```lm2
net\enet\enet_socket_listen(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [unix.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-288) · [win32.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-183)

Источник: [enet.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:8918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8918) · [unix.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-288)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:502 (enet: enet_socket_listen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:8918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8918)


<a id="method-capi_bddda9c53cbe1a94"></a>
## `enet_socket_receive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `@ENetAddress` | Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией. † |
| `arg3` | `@ENetBuffer` | Целевая память для байтов, принимаемых из сокета; векторная форма содержит целевые участки. † |
| `arg4` | `size_t` | Число участков байтов в переданном массиве буферов. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_receive ( ENetSocket , ENetAddress * , ENetBuffer * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_receive`](../net.lm2#L8965):**

```lm2
net\enet\enet_socket_receive(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C — варианты исходников:** [unix.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-480) · [win32.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-360)

Источник: [enet.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:8953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8953) · [unix.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:506 (enet: enet_socket_receive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:8953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8953)


<a id="method-capi_165657401fb916e2"></a>
## `enet_socket_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `const: @ENetAddress` | Адрес назначения исходящей датаграммы. † |
| `arg3` | `const: @ENetBuffer` | Исходные байты для передачи через сокет; векторная форма содержит исходные участки. † |
| `arg4` | `size_t` | Число участков байтов в переданном массиве буферов. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_send ( ENetSocket , const ENetAddress * , const ENetBuffer * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_send`](../net.lm2#L9015):**

```lm2
net\enet\enet_socket_send(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C — варианты исходников:** [unix.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-440) · [win32.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-323)

Источник: [enet.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:9003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9003) · [unix.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-440)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:505 (enet: enet_socket_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:9003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9003)


<a id="method-capi_0843378ecce8241f"></a>
## `enet_socket_set_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `ENetSocketOption` | Идентификатор запрашиваемого или настраиваемого параметра сокета. † |
| `arg3` | `int` | Новое значение выбранного параметра сокета. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_set_option ( ENetSocket , ENetSocketOption , int )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_set_option`](../net.lm2#L8887):**

```lm2
net\enet\enet_socket_set_option(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [unix.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-300) · [win32.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-195)

Источник: [enet.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:8878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8878) · [unix.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:508 (enet: enet_socket_set_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:8878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8878)


<a id="method-capi_e954a58a9a70648a"></a>
## `enet_socket_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `ENetSocketShutdown` | Отключаемое направление обмена: приём, передача или оба. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_shutdown ( ENetSocket , ENetSocketShutdown )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_shutdown`](../net.lm2#L8913):**

```lm2
net\enet\enet_socket_shutdown(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [unix.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-427) · [win32.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-310)

Источник: [enet.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:8906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8906) · [unix.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-427)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:510 (enet: enet_socket_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:8906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8906)


<a id="method-capi_97a47f0b07fdfda4"></a>
## `enet_socket_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `@enet_uint32` | Запрошенные биты готовности сокета, обновляемые фактически наступившими состояниями готовности. † |
| `arg3` | `enet_uint32` | Максимальное ожидание готовности сокета в миллисекундах. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_wait ( ENetSocket , enet_uint32 * , enet_uint32 )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_wait`](../net.lm2#L9029):**

```lm2
net\enet\enet_socket_wait(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [unix.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-536) · [win32.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-416)

Источник: [enet.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:9020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9020) · [unix.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-536)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:507 (enet: enet_socket_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:9020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9020)


<a id="method-capi_9b0259f2a5e010de"></a>
## `enet_socketset_select`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Наибольший дескриптор сокета, учитываемый при проверке готовности. † |
| `arg2` | `@ENetSocketSet` | Набор сокетов для наблюдения за готовностью чтения или записи, обновляемый готовым подмножеством. † |
| `arg3` | `@ENetSocketSet` | Набор сокетов для наблюдения за готовностью чтения или записи, обновляемый готовым подмножеством. † |
| `arg4` | `enet_uint32` | Максимальное ожидание готовности сокета в миллисекундах. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socketset_select ( ENetSocket , ENetSocketSet * , ENetSocketSet * , enet_uint32 )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socketset_select`](../net.lm2#L8980):**

```lm2
net\enet\enet_socketset_select(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C — варианты исходников:** [unix.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-525) · [win32.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-405)

Источник: [enet.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-512) · [Адаптер LMX: net.lm2:8970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8970) · [unix.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:512 (enet: enet_socketset_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-512) · [Адаптер LMX: net.lm2:8970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8970)


<a id="method-capi_ba04ff619bdb43b3"></a>
## `enet_time_get`

Возвращает время стены в миллисекундах. Его начальное значение не указано, если не установлено иное.

### Аргументы

Без аргументов.

**Тип результата LMX:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_time_get ( void )
```

**Нативный результат:** `enet_uint32`.

**Форма вызова [`enet_time_get`](../net.lm2#L9521):**

```lm2
net\enet\enet_time_get()
```

<a id="worked-capi_ba04ff619bdb43b3"></a>
**Пример на LMX · `enet_time_get`**

Соберём входные данные для `enet_time_get` в одном описании метода.

```lm2
ReadEnetTimeGet:
    return: net\enet\enet_uint32
    run:
        return: net\enet\enet_time_get()
```

При вызове `run` получим значение типа `enet_uint32`. Его можно передать следующему методу с таким же типом входа.

**Реализация C — варианты исходников:** [unix.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-84) · [win32.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-52)

Источник: [enet.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-486) · [Адаптер LMX: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9510) · [enet.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9510)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:490 (enet: enet_time_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-9510)


<a id="method-capi_c7933224b6c69530"></a>
## `enet_time_set`

Устанавливает текущее время стены в миллисекундах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `enet_uint32` | Новое значение времени в миллисекундах, используемое как начало отсчёта ENet. † |

```c
ENET_API void enet_time_set ( enet_uint32 )
```

**Нативный результат:** `void`.

**Форма вызова [`enet_time_set`](../net.lm2#L8826):**

```lm2
net\enet\enet_time_set(input_arg1)
```

**Реализация C — варианты исходников:** [unix.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-94) · [win32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-58)

Источник: [enet.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8821) · [enet.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8821) · [enet.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8821) · [unix.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-94)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Исходник C: enet.h:494 (enet: enet_time_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-8821)
