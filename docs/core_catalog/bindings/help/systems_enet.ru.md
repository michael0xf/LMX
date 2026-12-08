# systems:enet — справка по методам

Закреплённая версия исходников: `v1.3.18`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_19318b3d400c50b3"></a>
## `enet_address_get_host`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@const_ENetAddress` | адрес, используемый для обратного поиска |
| `hostName` | `@char` | место назначения для имени не должно быть NULL |
| `nameLength` | `size_t` | максимальная длина hostName. |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_get_host ( const ENetAddress * address , char * hostName , size_t nameLength )
```

Пытается выполнить обратный поиск field хоста в parameter адреса.

**Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

**Форма вызова [`enet_address_get_host`](../net.lm2#L9129):**

```lm2
net\enet\enet_address_get_host(input_address input_hostName input_nameLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-192) · [win32.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-121)

Источник: [enet.h:550](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L550) · [enet.h:558](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L558)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_address_get_host](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L558)


<a id="method-capi_1eef69c015e6b309"></a>
## `enet_address_get_host_ip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@const_ENetAddress` | адрес напечатан |
| `hostName` | `@char` | место назначения для имени не должно быть NULL |
| `nameLength` | `size_t` | максимальная длина hostName. |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_get_host_ip ( const ENetAddress * address , char * hostName , size_t nameLength )
```

Предоставляет печатную форму адреса IP, указанного в parameter адреса.

**Результат:** имя хоста, заканчивающееся нулем, в hostName в случае успеха 0 в случае успеха < 0 в случае неудачи

**Форма вызова [`enet_address_get_host_ip`](../net.lm2#L9138):**

```lm2
net\enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-172) · [win32.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-105)

Источник: [enet.h:540](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L540) · [enet.h:548](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L548)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_address_get_host_ip](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L548)


<a id="method-capi_d6f0944f0ff4b699"></a>
## `enet_address_set_host`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@ENetAddress` | пункт назначения для сохранения разрешенного адреса |
| `hostName` | `const_char_ptr` | имя хоста для поиска |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_set_host ( ENetAddress * address , const char * hostName )
```

Пытается разрешить хост, указанный в parameter hostName, и в случае успеха устанавливает field хоста в parameter адреса.

**Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

**Форма вызова [`enet_address_set_host`](../net.lm2#L8761):**

```lm2
net\enet\enet_address_set_host(input_address input_hostName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-117) · [win32.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-90)

Источник: [enet.h:530](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L530) · [enet.h:538](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_address_set_host](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L538)


<a id="method-capi_23884bc6b11fd201"></a>
## `enet_address_set_host_ip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `@ENetAddress` | место назначения для хранения проанализированного адреса IP |
| `hostName` | `const_char_ptr` | IP адрес для анализа |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_address_set_host_ip ( ENetAddress * address , const char * hostName )
```

Пытается проанализировать печатную форму адреса IP в parameter hostName и в случае успеха устанавливает field хоста в parameter адреса.

**Результат:** 0 в случае успеха < 0 в случае сбоя адрес данного hostName в адресе в случае успеха

**Форма вызова [`enet_address_set_host_ip`](../net.lm2#L8770):**

```lm2
net\enet\enet_address_set_host_ip(input_address input_hostName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-104) · [win32.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-64)

Источник: [enet.h:520](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L520) · [enet.h:528](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L528)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_address_set_host_ip](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L528)


<a id="method-capi_b3a8b3aa63ccd350"></a>
## `enet_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_ENetBuffer` | Участки байтов, последовательность которых включается в контрольную сумму. † |
| `arg2` | `size_t` | Число участков байтов в переданном массиве буферов. † |

**Тип результата LMX:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_crc32 ( const ENetBuffer * , size_t )
```

**Нативный результат:** `enet_uint32`.

**Форма вызова [`enet_crc32`](../net.lm2#L9174):**

```lm2
net\enet\enet_crc32(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [packet.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-138)

Источник: [enet.h:565](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L565) · [packet.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/packet.c#L138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_crc32](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L565)


<a id="method-capi_d687bcd92a334e83"></a>
## `enet_deinitialize`

### Аргументы

Без аргументов.

```c
ENET_API void enet_deinitialize ( void )
```

Отключает ENet глобально. Должен вызываться при выходе из программы, инициализировавшей ENet.

**Нативный результат:** `void`.

**Форма вызова [`enet_deinitialize`](../net.lm2#L9225):**

```lm2
net\enet\enet_deinitialize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [unix.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-73) · [win32.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-38)

Источник: [enet.h:470](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L470) · [enet.h:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L474)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_deinitialize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L474)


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

**Форма вызова [`enet_free`](../net.lm2#L9234):**

```lm2
net\enet\enet_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [callbacks.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-49)

Источник: [callbacks.h:22](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L22) · [callbacks.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/callbacks.c#L49)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_free](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L22)


<a id="method-capi_66940a52dc133bf4"></a>
## `enet_host_bandwidth_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для настройки |
| `arg2` | `enet_uint32` | новая входящая полоса пропускания |
| `arg3` | `enet_uint32` | новая исходящая полоса пропускания |

```c
ENET_API void enet_host_bandwidth_limit ( ENetHost * , enet_uint32 , enet_uint32 )
```

Регулирует ограничения пропускной способности хоста. parameter входящей и исходящей полосы пропускания идентичны по function parameter, указанным в enet_host_create().

**Нативный результат:** `void`.

**Форма вызова [`enet_host_bandwidth_limit`](../net.lm2#L8785):**

```lm2
net\enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-331)

Источник: [host.c:323](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L323) · [enet.h:577](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_bandwidth_limit](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)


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

**Форма вызова [`enet_host_bandwidth_throttle`](../net.lm2#L9257):**

```lm2
net\enet\enet_host_bandwidth_throttle(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-339)

Источник: [enet.h:578](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578) · [host.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/host.c#L339)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_bandwidth_throttle](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578)


<a id="method-capi_4dcc7ce8c879559e"></a>
## `enet_host_broadcast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост, на который будет транслироваться packet |
| `arg2` | `enet_uint8` | канал, на котором будет транслироваться |
| `arg3` | `@ENetPacket` | packet для трансляции |

```c
ENET_API void enet_host_broadcast ( ENetHost * , enet_uint8 , ENetPacket * )
```

Ставит packet в queue для отправки всем узлам, связанным с хостом.

**Нативный результат:** `void`.

**Форма вызова [`enet_host_broadcast`](../net.lm2#L8799):**

```lm2
net\enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-272)

Источник: [host.c:266](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L266) · [enet.h:573](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_broadcast](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)


<a id="method-capi_031a97569f2c730e"></a>
## `enet_host_channel_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для ограничения |
| `arg2` | `size_t` | максимальное количество разрешенных каналов; если 0, то это эквивалентно ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |

```c
ENET_API void enet_host_channel_limit ( ENetHost * , size_t )
```

Ограничивает максимально разрешенные каналы будущих входящих соединений.

**Нативный результат:** `void`.

**Форма вызова [`enet_host_channel_limit`](../net.lm2#L8874):**

```lm2
net\enet\enet_host_channel_limit(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-311)

Источник: [host.c:306](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L306) · [enet.h:576](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_channel_limit](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)


<a id="method-capi_9231fb418f86124f"></a>
## `enet_host_check_events`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для проверки событий |
| `arg2` | `@ENetEvent` | structure события, в которой будут размещены сведения о событии, если они доступны |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_host_check_events ( ENetHost * , ENetEvent * )
```

Проверяет наличие событий в очереди на хосте и отправляет одно из них, если оно доступно.

**Результат:** > 0, если событие было отправлено. 0, если событий нет. < 0 в случае сбоя.

**Форма вызова [`enet_host_check_events`](../net.lm2#L8813):**

```lm2
net\enet\enet_host_check_events(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [protocol.c:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1769)

Источник: [protocol.c:1759](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1759) · [enet.h:570](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_check_events](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)


<a id="method-capi_07cc1209f93ed7b7"></a>
## `enet_host_compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост, чтобы включить или отключить сжатие для |
| `arg2` | `@const_ENetCompressor` | callback для компрессора packet; если NULL, то сжатие отключено |

```c
ENET_API void enet_host_compress ( ENetHost * , const ENetCompressor * )
```

Устанавливает компрессор packet, который хост должен использовать для сжатия и распаковки packet.

**Нативный результат:** `void`.

**Форма вызова [`enet_host_compress`](../net.lm2#L8861):**

```lm2
net\enet\enet_host_compress(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-295)

Источник: [host.c:290](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L290) · [enet.h:574](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_compress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)


<a id="method-capi_9c5b94a085865ed4"></a>
## `enet_host_compress_with_range_coder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `host` | `@ENetHost` | хост, чтобы включить кодер диапазона для |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_host_compress_with_range_coder ( ENetHost * host )
```

Устанавливает компрессор packet, который должен использовать хост, в кодировщик диапазона по умолчанию.

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_host_compress_with_range_coder`](../net.lm2#L9280):**

```lm2
net\enet\enet_host_compress_with_range_coder(input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-638)

Источник: [compress.c:633](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/compress.c#L633) · [enet.h:575](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_compress_with_range_coder](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)


<a id="method-capi_cc3996afb49ea388"></a>
## `enet_host_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост ищет соединение |
| `arg2` | `@const_ENetAddress` | пункт назначения для связи |
| `arg3` | `size_t` | количество каналов для выделения |
| `arg4` | `enet_uint32` | пользовательские данные, передаваемые принимающему хосту |

**Тип результата LMX:** `@ENetPeer`.

```c
ENET_API ENetPeer * enet_host_connect ( ENetHost * , const ENetAddress * , size_t , enet_uint32 )
```

Инициирует соединение с внешним хостом. Возвращенный узел не завершит соединение до тех пор, пока enet_host_service() не уведомит о событии ENET_EVENT_TYPE_CONNECT для узла.

**Результат:** одноранговый узел, представляющий внешний хост в случае успеха, NULL в случае неудачи

**Форма вызова [`enet_host_connect`](../net.lm2#L8849):**

```lm2
net\enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-184)

Источник: [host.c:174](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L174) · [enet.h:569](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)


<a id="method-capi_d2bf17e64f0360d4"></a>
## `enet_host_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_ENetAddress` | адрес, по которому другие узлы могут подключаться к этому хосту.  Если NULL, ни один одноранговый узел не может подключиться к хосту. |
| `arg2` | `size_t` | максимальное количество пиров, которое должно быть выделено для хоста. |
| `arg3` | `size_t` | максимальное количество разрешенных каналов; если 0, то это эквивалентно ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |
| `arg4` | `enet_uint32` | нисходящая полоса пропускания хоста в byte/секунду; если 0, ENet предполагает неограниченную пропускную способность. |
| `arg5` | `enet_uint32` | восходящая полоса пропускания хоста в byte/секунду; если 0, ENet предполагает неограниченную пропускную способность. |

**Тип результата LMX:** `@ENetHost`.

```c
ENET_API ENetHost * enet_host_create ( const ENetAddress * , size_t , size_t , enet_uint32 , enet_uint32 )
```

Создает хост для общения с одноранговыми узлами.

ENet будет стратегически отбрасывать packet на определенных сторонах соединения между хостами, чтобы гарантировать, что пропускная способность хоста не будет перегружена.  parameter полосы пропускания также определяют размер окна соединения, который ограничивает количество надежных packet, которые могут находиться в пути в любой момент времени.

**Результат:** хост в случае успеха и NULL в случае неудачи

**Форма вызова [`enet_host_create`](../net.lm2#L9162):**

```lm2
net\enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-29)

Источник: [host.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L13) · [enet.h:567](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)


<a id="method-capi_f2a35b058b676fe3"></a>
## `enet_host_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | pointer на хост, который нужно уничтожить |

```c
ENET_API void enet_host_destroy ( ENetHost * )
```

Уничтожает хост и все связанные с ним ресурсы.

**Нативный результат:** `void`.

**Форма вызова [`enet_host_destroy`](../net.lm2#L9263):**

```lm2
net\enet\enet_host_destroy(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-141)

Источник: [host.c:137](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L137) · [enet.h:568](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)


<a id="method-capi_176ee1420728e47a"></a>
## `enet_host_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetHost` | хост для промывки |

```c
ENET_API void enet_host_flush ( ENetHost * )
```

Отправляет все packet, находящиеся в очереди на указанном хосте, назначенным узлам.

эту function необходимо использовать только в случаях, когда необходимо отправить packet в очереди раньше, чем при вызове enet_host_service().

**Нативный результат:** `void`.

**Форма вызова [`enet_host_flush`](../net.lm2#L9269):**

```lm2
net\enet\enet_host_flush(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [protocol.c:1752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1752)

Источник: [protocol.c:1745](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1745) · [enet.h:572](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_flush](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)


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

**Форма вызова [`enet_host_random`](../net.lm2#L9249):**

```lm2
net\enet\enet_host_random(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [host.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=ru#line-165)

Источник: [enet.h:580](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580) · [host.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/host.c#L165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_random](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580)


<a id="method-capi_77aa20150b1ea626"></a>
## `enet_host_random_seed`

### Аргументы

Без аргументов.

**Тип результата LMX:** `enet_uint32`.

```c
extern enet_uint32 enet_host_random_seed ( void )
```

**Нативный результат:** `enet_uint32`.

**Форма вызова [`enet_host_random_seed`](../net.lm2#L9193):**

```lm2
net\enet\enet_host_random_seed()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [unix.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-78) · [win32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-46)

Источник: [enet.h:579](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_random_seed](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)


<a id="method-capi_3153064a9e075cfd"></a>
## `enet_host_service`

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

Ожидает событий на указанном хосте и передает packet между хостом и его узлами.

enet_host_service следует вызывать достаточно регулярно для адекватной производительности.

**Результат:** > 0, если событие произошло в течение указанного периода времени. 0, если событие не произошло. < 0 в случае сбоя.

**Форма вызова [`enet_host_service`](../net.lm2#L8830):**

```lm2
net\enet\enet_host_service(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [protocol.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-1794)

Источник: [protocol.c:1780](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1780) · [enet.h:571](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_host_service](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)


<a id="method-capi_0999b4a7787886f9"></a>
## `enet_initialize`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
ENET_API int enet_initialize ( void )
```

Инициализирует ENet глобально. Должен быть вызван перед использованием любых function в ENet.

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_initialize`](../net.lm2#L9209):**

```lm2
net\enet\enet_initialize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [unix.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-67) · [win32.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-16)

Источник: [enet.h:454](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L454) · [enet.h:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L459)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_initialize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L459)


<a id="method-capi_f2b4f130166b8ba7"></a>
## `enet_initialize_with_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `version` | `ENetVersion` | необходимо указать константу ENET_VERSION, чтобы ENet знал, какую версию структуры ENetCallbacks использовать. |
| `inits` | `@const_ENetCallbacks` | переопределяемые пользователем callback, где любые callback NULL будут использовать значения по умолчанию ENet |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_initialize_with_callbacks ( ENetVersion version , const ENetCallbacks * inits )
```

Инициализирует ENet глобально и предоставляет переопределяемые пользователем callback. Должен быть вызван перед использованием любых function в ENet. Не используйте enet_initialize(), если вы используете этот вариант. Убедитесь, что structure ENetCallbacks обнулена, чтобы любые дополнительные callback, добавленные в будущих версиях, были правильно проигнорированы.

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_initialize_with_callbacks`](../net.lm2#L8729):**

```lm2
net\enet\enet_initialize_with_callbacks(input_version input_inits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [callbacks.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-11)

Источник: [enet.h:461](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L461) · [enet.h:468](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L468)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_initialize_with_callbacks](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L468)


<a id="method-capi_e9f8f3732a9cfb93"></a>
## `enet_linked_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `ENetVersion`.

```c
ENET_API ENetVersion enet_linked_version ( void )
```

Предоставляет связанную версию библиотеки ENet.

**Результат:** номер версии

**Форма вызова [`enet_linked_version`](../net.lm2#L9185):**

```lm2
net\enet\enet_linked_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [callbacks.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-32)

Источник: [enet.h:476](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L476) · [enet.h:480](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_linked_version](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L480)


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

**Форма вызова [`enet_list_clear`](../net.lm2#L9298):**

```lm2
net\enet\enet_list_clear(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [list.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-14)

Источник: [list.h:23](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L23) · [list.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L14)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_list_clear](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L23)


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

**Форма вызова [`enet_list_insert`](../net.lm2#L8543):**

```lm2
net\enet\enet_list_insert(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [list.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-21)

Источник: [list.h:25](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L25) · [list.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L21)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_list_insert](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L25)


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

**Форма вызова [`enet_list_move`](../net.lm2#L8557):**

```lm2
net\enet\enet_list_move(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [list.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-44)

Источник: [list.h:27](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L27) · [list.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_list_move](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L27)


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

**Форма вызова [`enet_list_remove`](../net.lm2#L8312):**

```lm2
net\enet\enet_list_remove(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [list.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-35)

Источник: [list.h:26](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L26) · [list.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L35)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_list_remove](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L26)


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

**Форма вызова [`enet_list_size`](../net.lm2#L9290):**

```lm2
net\enet\enet_list_size(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [list.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=ru#line-62)

Источник: [list.h:29](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L29) · [list.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_list_size](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L29)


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

**Форма вызова [`enet_malloc`](../net.lm2#L9361):**

```lm2
net\enet\enet_malloc(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [callbacks.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=ru#line-38)

Источник: [callbacks.h:17](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L17) · [callbacks.h:21](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L21) · [callbacks.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/include/enet/callbacks.h#L17) · [callbacks.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/callbacks.c#L38)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_malloc](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L21)


<a id="method-capi_fb15a872bee1a47c"></a>
## `enet_packet_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const_void_ptr` | исходное содержимое данных packet; данные packet останутся неинициализированными, если данные имеют вид NULL. |
| `arg2` | `size_t` | размер данных, выделенных для этого packet |
| `arg3` | `enet_uint32` | flag для этого packet, как описано для structure ENetPacket. |

**Тип результата LMX:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_packet_create ( const void * , size_t , enet_uint32 )
```

Создает packet, который может быть отправлен партнеру.

**Результат:** packet в случае успеха, NULL в случае неудачи

**Форма вызова [`enet_packet_create`](../net.lm2#L8746):**

```lm2
net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [packet.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-20)

Источник: [packet.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L13) · [enet.h:562](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_packet_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)


<a id="method-capi_bc4f91bd7cb1a65d"></a>
## `enet_packet_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPacket` | packet, подлежащий уничтожению |

```c
ENET_API void enet_packet_destroy ( ENetPacket * )
```

Уничтожает packet и освобождает его данные.

**Нативный результат:** `void`.

**Форма вызова [`enet_packet_destroy`](../net.lm2#L9308):**

```lm2
net\enet\enet_packet_destroy(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [packet.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-57)

Источник: [packet.c:53](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L53) · [enet.h:563](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_packet_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)


<a id="method-capi_f5b2ccadcaf39144"></a>
## `enet_packet_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPacket` | packet для изменения размера |
| `arg2` | `size_t` | новый размер пакетных данных |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_packet_resize ( ENetPacket * , size_t )
```

Пытается изменить размер данных в packet до длины, указанной в parameter dataLength.

**Результат:** 0 в случае успеха, < 0 в случае неудачи.

**Форма вызова [`enet_packet_resize`](../net.lm2#L8888):**

```lm2
net\enet\enet_packet_resize(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [packet.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=ru#line-77)

Источник: [packet.c:70](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L70) · [enet.h:564](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_packet_resize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)


<a id="method-capi_c325e5a3b04d492e"></a>
## `enet_peer_disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для запроса отключения |
| `arg2` | `enet_uint32` | данные, описывающие отключение |

```c
ENET_API void enet_peer_disconnect ( ENetPeer * , enet_uint32 )
```

Запросите отключение от узла. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_disconnect`](../net.lm2#L8912):**

```lm2
net\enet\enet_peer_disconnect(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-538)

Источник: [peer.c:531](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L531) · [enet.h:588](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_disconnect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)


<a id="method-capi_1950d17151ecb8c9"></a>
## `enet_peer_disconnect_later`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для запроса отключения |
| `arg2` | `enet_uint32` | данные, описывающие отключение |

```c
ENET_API void enet_peer_disconnect_later ( ENetPeer * , enet_uint32 )
```

Запросите отключение от узла, но только после отправки всех стоящих в очереди исходящих packet. Событие ENET_EVENT_DISCONNECT будет сгенерировано функцией enet_host_service() после завершения отключения.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_disconnect_later`](../net.lm2#L8920):**

```lm2
net\enet\enet_peer_disconnect_later(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-592)

Источник: [peer.c:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L585) · [enet.h:590](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_disconnect_later](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)


<a id="method-capi_6060085453caaf07"></a>
## `enet_peer_disconnect_now`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для отключения |
| `arg2` | `enet_uint32` | данные, описывающие отключение |

```c
ENET_API void enet_peer_disconnect_now ( ENetPeer * , enet_uint32 )
```

Принудительно отключиться от узла. Событие ENET_EVENT_DISCONNECT генерироваться не будет. Внешний узел не гарантированно получит уведомление об отключении и сбрасывается сразу после возврата из этой function.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_disconnect_now`](../net.lm2#L8929):**

```lm2
net\enet\enet_peer_disconnect_now(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-507)

Источник: [peer.c:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L499) · [enet.h:589](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_disconnect_now](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)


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

**Форма вызова [`enet_peer_dispatch_incoming_reliable_commands`](../net.lm2#L8991):**

```lm2
net\enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-808)

Источник: [enet.h:600](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600) · [peer.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L808)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_dispatch_incoming_reliable_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600)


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

**Форма вызова [`enet_peer_dispatch_incoming_unreliable_commands`](../net.lm2#L8998):**

```lm2
net\enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-725)

Источник: [enet.h:599](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599) · [peer.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L725)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_dispatch_incoming_unreliable_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599)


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

**Форма вызова [`enet_peer_has_outgoing_commands`](../net.lm2#L9318):**

```lm2
net\enet\enet_peer_has_outgoing_commands(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-575)

Источник: [enet.h:594](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594) · [peer.c:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L575)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_has_outgoing_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594)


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

**Форма вызова [`enet_peer_on_connect`](../net.lm2#L9326):**

```lm2
net\enet\enet_peer_on_connect(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-353)

Источник: [enet.h:601](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601) · [peer.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_on_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601)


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

**Форма вызова [`enet_peer_on_disconnect`](../net.lm2#L9331):**

```lm2
net\enet\enet_peer_on_disconnect(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-365)

Источник: [enet.h:602](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602) · [peer.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L365)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_on_disconnect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602)


<a id="method-capi_5c9e4bc633700f75"></a>
## `enet_peer_ping`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | место назначения для запроса ping |

```c
ENET_API void enet_peer_ping ( ENetPeer * )
```

Отправляет запрос ping партнеру. Запросы ping учитываются в среднем времени прохождения туда и обратно, как указано в field roundTripTime в structure ENetPeer. ENet автоматически проверяет все подключенные узлы через определенные промежутки времени, однако эту function можно вызывать для обеспечения более частых запросов проверки связи.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_ping`](../net.lm2#L9339):**

```lm2
net\enet\enet_peer_ping(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-446)

Источник: [peer.c:438](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L438) · [enet.h:584](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_ping](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)


<a id="method-capi_3c4113e5ab3f07b0"></a>
## `enet_peer_ping_interval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | партнер для корректировки |
| `arg2` | `enet_uint32` | интервал отправки пингов; по умолчанию ENET_PEER_PING_INTERVAL, если 0 |

```c
ENET_API void enet_peer_ping_interval ( ENetPeer * , enet_uint32 )
```

Устанавливает интервал, с которым пинги будут отправляться одноранговому узлу.

Пинги используются как для мониторинга работоспособности соединения, так и для динамической регулировки дроссельной заслонки в периоды низкого трафика, чтобы дроссельная заслонка имела разумную реакцию во время пиков трафика.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_ping_interval`](../net.lm2#L8936):**

```lm2
net\enet\enet_peer_ping_interval(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-469)

Источник: [peer.c:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L459) · [enet.h:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_ping_interval](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)


<a id="method-capi_eb73d3dd42a634a3"></a>
## `enet_peer_queue_acknowledgement`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `@const_ENetProtocol` | Заголовок команды сетевого протокола и её поля для постановки в очередь или подтверждения. † |
| `arg3` | `enet_uint16` | Время передачи из полученной команды, возвращаемое в подтверждении. † |

**Тип результата LMX:** `@ENetAcknowledgement`.

```c
extern ENetAcknowledgement * enet_peer_queue_acknowledgement ( ENetPeer * , const ENetProtocol * , enet_uint16 )
```

**Нативный результат:** `ENetAcknowledgement *`.

**Форма вызова [`enet_peer_queue_acknowledgement`](../net.lm2#L9043):**

```lm2
net\enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-605)

Источник: [enet.h:598](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598) · [peer.c:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L605)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_queue_acknowledgement](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598)


<a id="method-capi_7160313a754e0c09"></a>
## `enet_peer_queue_incoming_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `@const_ENetProtocol` | Заголовок команды сетевого протокола и её поля для постановки в очередь или подтверждения. † |
| `arg3` | `const_void_ptr` | Принятые байты полезных данных пакета для связывания с командой в очереди. † |
| `arg4` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `arg5` | `enet_uint32` | Флаги пакета, описывающие надёжность и обработку фрагментов принятых данных. † |
| `arg6` | `enet_uint32` | Число фрагментов входящей команды или пакета. † |

**Тип результата LMX:** `@ENetIncomingCommand`.

```c
extern ENetIncomingCommand * enet_peer_queue_incoming_command ( ENetPeer * , const ENetProtocol * , const void * , size_t , enet_uint32 , enet_uint32 )
```

**Нативный результат:** `ENetIncomingCommand *`.

**Форма вызова [`enet_peer_queue_incoming_command`](../net.lm2#L9029):**

```lm2
net\enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-847)

Источник: [enet.h:597](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597) · [peer.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L847)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_queue_incoming_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597)


<a id="method-capi_28692119266604f9"></a>
## `enet_peer_queue_outgoing_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена. † |
| `arg2` | `@const_ENetProtocol` | Заголовок команды сетевого протокола и её поля для постановки в очередь или подтверждения. † |
| `arg3` | `@ENetPacket` | Пакет с полезными данными, на которые ссылается исходящая команда. † |
| `arg4` | `enet_uint32` | Байтовое смещение фрагмента команды в полезных данных пакета. † |
| `arg5` | `enet_uint16` | Число байтов полезных данных пакета в этом фрагменте команды. † |

**Тип результата LMX:** `@ENetOutgoingCommand`.

```c
extern ENetOutgoingCommand * enet_peer_queue_outgoing_command ( ENetPeer * , const ENetProtocol * , ENetPacket * , enet_uint32 , enet_uint16 )
```

**Нативный результат:** `ENetOutgoingCommand *`.

**Форма вызова [`enet_peer_queue_outgoing_command`](../net.lm2#L9061):**

```lm2
net\enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-706)

Источник: [enet.h:596](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596) · [peer.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L706)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_queue_outgoing_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596)


<a id="method-capi_289a493a5e43989a"></a>
## `enet_peer_receive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для удаления packet из очереди |
| `channelID` | `@enet_uint8` | удерживает канал ID канала, на котором packet был получен в случае успеха |

**Тип результата LMX:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_peer_receive ( ENetPeer * , enet_uint8 * channelID )
```

Пытается исключить из очереди любой входящий packet, поставленный в очередь.

**Результат:** pointer на packet или NULL, если нет доступных входящих packet в очереди

**Форма вызова [`enet_peer_receive`](../net.lm2#L9075):**

```lm2
net\enet\enet_peer_receive(input_arg1 input_channelID)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-230)

Источник: [peer.c:224](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L224) · [enet.h:583](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_receive](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)


<a id="method-capi_00573c214da3068a"></a>
## `enet_peer_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@ENetPeer` | одноранговый узел для принудительного отключения |

```c
ENET_API void enet_peer_reset ( ENetPeer * )
```

Принудительно отключает одноранговый узел. Внешний хост, представленный одноранговым узлом, не уведомляется об отключении, и при его подключении к локальному хосту истечет timeout.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_reset`](../net.lm2#L9346):**

```lm2
net\enet\enet_peer_reset(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-382)

Источник: [peer.c:376](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L376) · [enet.h:587](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_reset](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)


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

**Форма вызова [`enet_peer_reset_queues`](../net.lm2#L9351):**

```lm2
net\enet\enet_peer_reset_queues(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-316)

Источник: [enet.h:593](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593) · [peer.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L316)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_reset_queues](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593)


<a id="method-capi_f0b12ca441a9b669"></a>
## `enet_peer_send`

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

Ставит packet в queue на отправку.

В случае успеха ENet примет на себя владение packet, и поэтому enet_packet_destroy в дальнейшем не следует вызывать к нему. В случае сбоя вызывающая сторона все равно должна уничтожить packet самостоятельно, поскольку ENet не поставила packet в очередь. Вызывающая сторона также может проверить field referenceCount packet после отправки, чтобы проверить, поставил ли ENet packet в очередь и, таким образом, увеличил referenceCount.

**Результат:** 0 в случае успеха < 0 в случае неудачи

**Форма вызова [`enet_peer_send`](../net.lm2#L8978):**

```lm2
net\enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-107)

Источник: [peer.c:92](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L92) · [enet.h:582](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_send](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)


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

**Форма вызова [`enet_peer_setup_outgoing_command`](../net.lm2#L9009):**

```lm2
net\enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-637)

Источник: [enet.h:595](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595) · [peer.c:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L637)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_setup_outgoing_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595)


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

**Форма вызова [`enet_peer_throttle`](../net.lm2#L8900):**

```lm2
net\enet\enet_peer_throttle(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-62)

Источник: [enet.h:592](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592) · [peer.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_throttle](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592)


<a id="method-capi_d8eaace214de8a19"></a>
## `enet_peer_throttle_configure`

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

Настраивает parameter дроссельной заслонки для узла.

Ненадежные packet отбрасываются ENet в ответ на изменяющиеся условия интернет-соединения с одноранговым узлом.  Регулирование представляет собой вероятность того, что ненадежный packet не будет отброшен и, таким образом, отправлен ENet партнеру.
Наименьшее среднее время прохождения туда и обратно от отправки надежного packet до получения его подтверждения измеряется в течение времени, заданного parameter интервала в миллисекундах.  Если измеренное время туда и обратно оказывается значительно меньше среднего времени туда и обратно, измеренного за интервал, то вероятность дросселирования увеличивается, чтобы разрешить больший трафик на величину, указанную в parameter ускорения, который является отношением к константе ENET_PEER_PACKET_THROTTLE_SCALE.  Если измеренное время туда и обратно оказывается значительно больше, чем среднее время туда и обратно, измеренное за интервал, то вероятность дросселирования уменьшается, чтобы ограничить трафик на величину, указанную в parameter замедления, который является отношением к константе ENET_PEER_PACKET_THROTTLE_SCALE.  Если дроссель имеет значение ENET_PEER_PACKET_THROTTLE_SCALE, ENet не отбрасывает ненадежные packet, поэтому будет отправлено 100% всех ненадежных packet.  Когда дроссель имеет значение 0, все ненадежные packet отбрасываются ENet, и поэтому будет отправлено 0% всех ненадежных packet.  Промежуточные значения дроссельной заслонки представляют собой промежуточные вероятности между 0% и 100% отправки ненадежных packet.  Ограничения пропускной способности локальных и зарубежных хостов принимаются во внимание для определения разумного предела вероятности дросселирования, выше которого она не должна подниматься даже в самых лучших условиях.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_throttle_configure`](../net.lm2#L8953):**

```lm2
net\enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-43)

Источник: [peer.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L13) · [enet.h:591](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_throttle_configure](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)


<a id="method-capi_dab361d10782627b"></a>
## `enet_peer_timeout`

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

Устанавливает parameter timeout для однорангового узла.

parameter timeout управляет тем, как и когда партнер истечет по timeout из-за неспособности подтвердить надежный трафик. В значениях timeout используется экспоненциальный механизм отсрочки, при котором, если надежный packet не подтверждается в пределах, кратных среднему значению RTT плюс допуск на отклонение, timeout будет удваиваться, пока не достигнет установленного предела. Если timeout достигает этого предела и надежные packet были отправлены, но не подтверждены в течение определенного минимального периода времени, партнер будет отключен. Альтернативно, если надежные packet были отправлены, но не подтверждены в течение определенного максимального периода времени, одноранговый узел будет отключен независимо от текущего предельного значения timeout.

**Нативный результат:** `void`.

**Форма вызова [`enet_peer_timeout`](../net.lm2#L8962):**

```lm2
net\enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [peer.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=ru#line-492)

Источник: [peer.c:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L474) · [enet.h:586](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_peer_timeout](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)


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

**Форма вызова [`enet_protocol_command_size`](../net.lm2#L8531):**

```lm2
net\enet\enet_protocol_command_size(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [protocol.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=ru#line-30)

Источник: [enet.h:609](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L609) · [protocol.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/protocol.c#L30)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_protocol_command_size](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L609)


<a id="method-capi_b2897c3dec76974c"></a>
## `enet_range_coder_compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Состояние диапазонного кодировщика с адаптивными вероятностными моделями и символами. † |
| `arg2` | `@const_ENetBuffer` | Массив исходных диапазонов байтов с данными пакета для сжатия. † |
| `arg3` | `size_t` | Число исходных диапазонов буферов пакета. † |
| `arg4` | `size_t` | Объявленное число входных байтов; данная реализация проверяет его на ненулевое значение, затем использует длины отдельных буферов. † |
| `arg5` | `@enet_uint8` | Целевой байтовый буфер пакета после диапазонного кодирования. † |
| `arg6` | `size_t` | Максимальное число сжатых байтов, помещающихся в выходном буфере. † |

**Тип результата LMX:** `size_t`.

```c
ENET_API size_t enet_range_coder_compress ( void * , const ENetBuffer * , size_t , size_t , enet_uint8 * , size_t )
```

**Нативный результат:** `size_t`.

**Форма вызова [`enet_range_coder_compress`](../net.lm2#L9095):**

```lm2
net\enet\enet_range_coder_compress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-247)

Источник: [enet.h:606](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L606)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_range_coder_compress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L606)


<a id="method-capi_dec1cb83e989efbe"></a>
## `enet_range_coder_create`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
ENET_API void * enet_range_coder_create ( void )
```

**Нативный результат:** `void *`.

**Форма вызова [`enet_range_coder_create`](../net.lm2#L9217):**

```lm2
net\enet\enet_range_coder_create()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [compress.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-49)

Источник: [enet.h:604](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L604)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_range_coder_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L604)


<a id="method-capi_4d9398543313e134"></a>
## `enet_range_coder_decompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@` | Модель сжатия и рабочее состояние диапазонного кодировщика. † |
| `arg2` | `@const_enet_uint8` | Исходные закодированные или входные байты для операции диапазонного кодировщика. † |
| `arg3` | `size_t` | Максимальное число потребляемых входных байтов. † |
| `arg4` | `@enet_uint8` | Место записи произведённых сжатых или распакованных байтов. † |
| `arg5` | `size_t` | Вместимость целевого буфера в байтах. † |

**Тип результата LMX:** `size_t`.

```c
ENET_API size_t enet_range_coder_decompress ( void * , const enet_uint8 * , size_t , enet_uint8 * , size_t )
```

**Нативный результат:** `size_t`.

**Форма вызова [`enet_range_coder_decompress`](../net.lm2#L9113):**

```lm2
net\enet\enet_range_coder_decompress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-499)

Источник: [enet.h:607](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L607) · [compress.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/compress.c#L499)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_range_coder_decompress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L607)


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

**Форма вызова [`enet_range_coder_destroy`](../net.lm2#L9239):**

```lm2
net\enet\enet_range_coder_destroy(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [compress.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=ru#line-59)

Источник: [enet.h:605](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L605) · [compress.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/compress.c#L59)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_range_coder_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L605)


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

**Форма вызова [`enet_socket_accept`](../net.lm2#L8621):**

```lm2
net\enet\enet_socket_accept(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-404) · [win32.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-287)

Источник: [enet.h:503](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L503) · [unix.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L404)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_accept](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L503)


<a id="method-capi_55b4ee12db086ad9"></a>
## `enet_socket_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `@const_ENetAddress` | Локальный адрес для привязки сокета. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_bind ( ENetSocket , const ENetAddress * )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_bind`](../net.lm2#L8676):**

```lm2
net\enet\enet_socket_bind(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-248) · [win32.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-143)

Источник: [enet.h:500](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L500) · [unix.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_bind](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L500)


<a id="method-capi_8bd13727cd9bfd27"></a>
## `enet_socket_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `@const_ENetAddress` | Удалённый адрес для соединения. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_connect ( ENetSocket , const ENetAddress * )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_connect`](../net.lm2#L8682):**

```lm2
net\enet\enet_socket_connect(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-385) · [win32.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-268)

Источник: [enet.h:504](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L504) · [unix.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L385)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L504)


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

**Форма вызова [`enet_socket_create`](../net.lm2#L8402):**

```lm2
net\enet\enet_socket_create(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-294) · [win32.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-189)

Источник: [enet.h:496](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L496) · [enet.h:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L499) · [enet.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L496) · [unix.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L499)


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

**Форма вызова [`enet_socket_destroy`](../net.lm2#L8411):**

```lm2
net\enet\enet_socket_destroy(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-433) · [win32.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-316)

Источник: [enet.h:511](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L511) · [unix.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L433)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L511)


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

**Форма вызова [`enet_socket_get_address`](../net.lm2#L8632):**

```lm2
net\enet\enet_socket_get_address(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-273) · [win32.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-168)

Источник: [enet.h:501](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L501) · [unix.c:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L273)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_get_address](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L501)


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

**Форма вызова [`enet_socket_get_option`](../net.lm2#L8585):**

```lm2
net\enet\enet_socket_get_option(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-362) · [win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-246)

Источник: [enet.h:509](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L509) · [unix.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L362)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_get_option](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L509)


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

**Форма вызова [`enet_socket_listen`](../net.lm2#L8609):**

```lm2
net\enet\enet_socket_listen(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-288) · [win32.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-183)

Источник: [enet.h:502](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L502) · [unix.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L288)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_listen](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L502)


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

**Форма вызова [`enet_socket_receive`](../net.lm2#L8648):**

```lm2
net\enet\enet_socket_receive(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-480) · [win32.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-360)

Источник: [enet.h:506](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L506) · [unix.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_receive](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L506)


<a id="method-capi_165657401fb916e2"></a>
## `enet_socket_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `ENetSocket` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `arg2` | `@const_ENetAddress` | Адрес назначения исходящей датаграммы. † |
| `arg3` | `@const_ENetBuffer` | Исходные байты для передачи через сокет; векторная форма содержит исходные участки. † |
| `arg4` | `size_t` | Число участков байтов в переданном массиве буферов. † |

**Тип результата LMX:** `int`.

```c
ENET_API int enet_socket_send ( ENetSocket , const ENetAddress * , const ENetBuffer * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`enet_socket_send`](../net.lm2#L8698):**

```lm2
net\enet\enet_socket_send(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-440) · [win32.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-323)

Источник: [enet.h:505](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L505) · [unix.c:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L440)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_send](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L505)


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

**Форма вызова [`enet_socket_set_option`](../net.lm2#L8571):**

```lm2
net\enet\enet_socket_set_option(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-300) · [win32.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-195)

Источник: [enet.h:508](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L508) · [unix.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_set_option](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L508)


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

**Форма вызова [`enet_socket_shutdown`](../net.lm2#L8597):**

```lm2
net\enet\enet_socket_shutdown(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-427) · [win32.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-310)

Источник: [enet.h:510](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L510) · [unix.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L427)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_shutdown](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L510)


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

**Форма вызова [`enet_socket_wait`](../net.lm2#L8712):**

```lm2
net\enet\enet_socket_wait(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-536) · [win32.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-416)

Источник: [enet.h:507](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L507) · [unix.c:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L536)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socket_wait](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L507)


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

**Форма вызова [`enet_socketset_select`](../net.lm2#L8664):**

```lm2
net\enet\enet_socketset_select(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-525) · [win32.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-405)

Источник: [enet.h:512](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L512) · [unix.c:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_socketset_select](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L512)


<a id="method-capi_ba04ff619bdb43b3"></a>
## `enet_time_get`

### Аргументы

Без аргументов.

**Тип результата LMX:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_time_get ( void )
```

Возвращает время стены в миллисекундах. Его начальное значение не указано, если не установлено иное.

**Нативный результат:** `enet_uint32`.

**Форма вызова [`enet_time_get`](../net.lm2#L9199):**

```lm2
net\enet\enet_time_get()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [unix.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-84) · [win32.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-52)

Источник: [enet.h:486](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L486) · [enet.h:490](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L490)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_time_get](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L490)


<a id="method-capi_c7933224b6c69530"></a>
## `enet_time_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `enet_uint32` | Новое значение времени в миллисекундах, используемое как начало отсчёта ENet. † |

```c
ENET_API void enet_time_set ( enet_uint32 )
```

Устанавливает текущее время стены в миллисекундах.

**Нативный результат:** `void`.

**Форма вызова [`enet_time_set`](../net.lm2#L8511):**

```lm2
net\enet\enet_time_set(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [unix.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=ru#line-94) · [win32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=ru#line-58)

Источник: [enet.h:491](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L491) · [enet.h:494](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L494) · [enet.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L491) · [unix.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L94)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: RUDP](https://ru.wikipedia.org/wiki/RUDP) · [Репозиторий: enet: enet_time_set](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L494)
