# control_extra:lwip — справка по методам

Закреплённая версия исходников: `2.2.2 development snapshot (header 2.2.2, exact commit below)`. Лицензия: BSD-3-Clause; в необходимом ppp_impl.h также сохранено разрешительное уведомление MBSI/Global Election Systems.

<a id="example"></a>
## Пример на LMX · `ip4_addr_netmask_valid`

Проверим маску IPv4 `255.255.255.255`. Все её 32 бита равны единице.

```lm2
SingleAddressMask:
    return: net\lwip\u8_t
    run:
        net\lwip\u32_t: mask := 0xFFFFFFFF
        return: net\lwip\ip4_addr_netmask_valid(mask)
```

Результат 1 означает, что маска допустима. Свободных битов адреса не осталось, поэтому маска выделяет один адрес.

[`ip4_addr_netmask_valid`](#method-capi_d07e10ad3700a329)

## Практические примеры

- [Разобрать IPv4-адрес и проверить маску сети](#scenario-more_systems_lwip_ipv4_text)

## Примеры вызовов

[`altcp_sndqueuelen`](#worked-capi_bad06242905a6e43) · [`dhcp_start`](#worked-capi_6894b861e4d9b024) · [`dns_getserver`](#worked-capi_4e688b14f5cd2869) · [`igmp_lookfor_group`](#worked-capi_54f1c6edf2a1cf79)

[`ip4_reass`](#worked-capi_469e5363547d7fd6) · [`ip4_route`](#worked-capi_16d7d9553fafaa51) · [`ip4addr_ntoa`](#worked-capi_02c15d2561ad512e) · [`ip6addr_ntoa`](#worked-capi_fbb2e1839d1607d5)

[`lwip_htonl`](#worked-capi_d95e7e07688ff430) · [`lwip_stricmp`](#worked-capi_94ca03ca4947524c) · [`mem_calloc`](#worked-capi_c6d6a60caddff84e) · [`nd6_find_route`](#worked-capi_b1a9f029ea1ca89b)

[`sio_open`](#worked-capi_66b15e08bfe085c8) · [`sio_recv`](#worked-capi_979622454bff387d) · [`sys_mbox_valid`](#worked-capi_0d88fc9c0d0eaf71) · [`sys_mutex_new`](#worked-capi_99239eb2c34ee346)

[`tcp_new`](#worked-capi_ed342546807edecb) · [`tcp_output`](#worked-capi_d34d9d4475a2cdf1) · [`tcpip_callbackmsg_trycallback`](#worked-capi_b1664999002c8d07) · [`udp_debug_print`](#worked-capi_2bf2071efba9a608)

[`udp_new`](#worked-capi_2e8dccff359f2ffa)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_907798970a2bc82c"></a>
## `acd_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором запускается клиент acd |
| `acd` | `@struct_acd` | модуль acd, который нужно добавить в список |
| `acd_conflict_callback` | `acd_conflict_callback_t` | callback, который будет вызван, когда доступна информация о конфликте |

**Тип результата LMX:** `err_t`.

```c
err_t acd_add ( struct netif * netif , struct acd * acd , acd_conflict_callback_t acd_conflict_callback )
```

**Нативный результат:** `err_t`.

**Форма вызова [`acd_add`](../net.lm2#L21320):**

```lm2
net\lwip\acd_add(input_netif input_acd input_acd_conflict_callback)
```

**Реализация C:** [acd.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-118)

Источник: [acd.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-107) · [acd.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:21311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21311)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_42f66d3a4f6f2ddd"></a>
## `acd_arp_reply`

Обрабатывает каждый входящий packet ARP, вызываемый etharp_input().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс для обработки переменного тока |
| `hdr` | `@struct_etharp_hdr` | Входящий packet ARP |

```c
void acd_arp_reply ( struct netif * netif , struct etharp_hdr * hdr )
```

**Нативный результат:** `void`.

**Форма вызова [`acd_arp_reply`](../net.lm2#L21379):**

```lm2
net\lwip\acd_arp_reply(input_netif input_hdr)
```

**Реализация C:** [acd.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-376)

Источник: [acd.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-369) · [acd.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:21372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21372)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a0bb2cacd2331a24"></a>
## `acd_netif_ip_addr_changed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором меняется адрес |
| `old_addr` | `const: @ip_addr_t` | старый IP-адрес |
| `new_addr` | `const: @ip_addr_t` | новый IP-адрес |

```c
void acd_netif_ip_addr_changed ( struct netif * netif , const ip_addr_t * old_addr , const ip_addr_t * new_addr )
```

**Нативный результат:** `void`.

**Форма вызова [`acd_netif_ip_addr_changed`](../net.lm2#L21277):**

```lm2
net\lwip\acd_netif_ip_addr_changed(input_netif input_old_addr input_new_addr)
```

**Реализация C:** [acd.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-525)

Источник: [acd.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-516) · [acd.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:21269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21269)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_395fb0360b2dee01"></a>
## `acd_network_changed_link_down`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс для информирования клиентов ACD |

```c
void acd_network_changed_link_down ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`acd_network_changed_link_down`](../net.lm2#L24321):**

```lm2
net\lwip\acd_network_changed_link_down(input_netif)
```

**Реализация C:** [acd.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-227)

Источник: [acd.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-220) · [acd.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2299749bf298ca43"></a>
## `acd_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, из которого нужно удалить клиент acd |
| `acd` | `@struct_acd` | модуль acd нужно удалить из списка |

```c
void acd_remove ( struct netif * netif , struct acd * acd )
```

**Нативный результат:** `void`.

**Форма вызова [`acd_remove`](../net.lm2#L21306):**

```lm2
net\lwip\acd_remove(input_netif input_acd)
```

**Реализация C:** [acd.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-152)

Источник: [acd.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-144) · [acd.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:21300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d3f90e1c08523466"></a>
## `acd_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором запускается клиент acd |
| `acd` | `@struct_acd` | модуль acd для начала |
| `ipaddr` | `ip4_addr_t` | IP-адрес для выполнения acd |

**Тип результата LMX:** `err_t`.

```c
err_t acd_start ( struct netif * netif , struct acd * acd , ip4_addr_t ipaddr )
```

**Нативный результат:** `err_t`.

**Форма вызова [`acd_start`](../net.lm2#L21334):**

```lm2
net\lwip\acd_start(input_netif input_acd input_ipaddr)
```

**Реализация C:** [acd.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-182)

Источник: [acd.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-173) · [acd.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:21325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21325)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2eb24ef827204025"></a>
## `acd_stop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acd` | `@struct_acd` | модуль acd для остановки |

**Тип результата LMX:** `err_t`.

```c
err_t acd_stop ( struct acd * acd )
```

**Нативный результат:** `err_t`.

**Форма вызова [`acd_stop`](../net.lm2#L24048):**

```lm2
net\lwip\acd_stop(input_acd)
```

**Реализация C:** [acd.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-210)

Источник: [acd.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-203) · [acd.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:24043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24043)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e1a2e1ecd5a902fc"></a>
## `acd_tmr`

Должен вызываться в цикле каждые ACD_TMR_INTERVAL миллисекунды.

### Аргументы

Без аргументов.

```c
void acd_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`acd_tmr`](../net.lm2#L23589):**

```lm2
net\lwip\acd_tmr()
```

**Реализация C:** [acd.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-240)

Источник: [acd.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=ru#line-236) · [acd.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_167970078aaf6999"></a>
## `altcp_abort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

```c
void altcp_abort ( struct altcp_pcb * conn )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_abort`](../net.lm2#L24126):**

```lm2
net\lwip\altcp_abort(input_conn)
```

**Реализация C:** [altcp.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-342)

Источник: [altcp.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122) · [altcp.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:113 (lwip: altcp_abort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)


<a id="method-capi_4f020501eaabe05d"></a>
## `altcp_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `accept` | `altcp_accept_fn` | Обработчик вновь принятых входящих соединений. † |

```c
void altcp_accept ( struct altcp_pcb * conn , altcp_accept_fn accept )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_accept`](../net.lm2#L20297):**

```lm2
net\lwip\altcp_accept(input_conn input_accept)
```

**Реализация C:** [altcp.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-225)

Источник: [altcp.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:97 (lwip: altcp_accept)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20291)


<a id="method-capi_0f97c9adcfdb664f"></a>
## `altcp_arg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `arg` | `@` | Контекст соединения приложения для зарегистрированных обработчиков altcp. † |

```c
void altcp_arg ( struct altcp_pcb * conn , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_arg`](../net.lm2#L20424):**

```lm2
net\lwip\altcp_arg(input_conn input_arg)
```

**Реализация C:** [altcp.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-213)

Источник: [altcp.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:20418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:96 (lwip: altcp_arg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:20418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20418)


<a id="method-capi_fdadd654df4e5d43"></a>
## `altcp_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `ipaddr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `u16_t` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_bind ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_bind`](../net.lm2#L20438):**

```lm2
net\lwip\altcp_bind(input_conn input_ipaddr input_port)
```

**Реализация C:** [altcp.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-303)

Источник: [altcp.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:20429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:104 (lwip: altcp_bind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:20429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20429)


<a id="method-capi_2dcb09b6ef6eac08"></a>
## `altcp_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_close ( struct altcp_pcb * conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_close`](../net.lm2#L24076):**

```lm2
net\lwip\altcp_close(input_conn)
```

**Реализация C:** [altcp.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-354)

Источник: [altcp.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:24071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:114 (lwip: altcp_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:24071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)


<a id="method-capi_51a31c8238bd0213"></a>
## `altcp_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `ipaddr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `u16_t` | Номер сетевого порта конечной точки. † |
| `connected` | `altcp_connected_fn` | Обработчик уведомления о завершении исходящего подключения. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_connect ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port , altcp_connected_fn connected )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_connect`](../net.lm2#L20454):**

```lm2
net\lwip\altcp_connect(input_conn input_ipaddr input_port input_connected)
```

**Реализация C:** [altcp.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-316)

Источник: [altcp.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:20443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:105 (lwip: altcp_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:20443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20443)


<a id="method-capi_04a861666ad9b0a6"></a>
## `altcp_dbg_get_tcp_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `enum_tcp_state`.

```c
enum tcp_state altcp_dbg_get_tcp_state ( struct altcp_pcb * conn )
```

**Нативный результат:** `enum tcp_state`.

**Форма вызова [`altcp_dbg_get_tcp_state`](../net.lm2#L24067):**

```lm2
net\lwip\altcp_dbg_get_tcp_state(input_conn)
```

**Реализация C:** [altcp.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-524)

Источник: [altcp.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:24062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24062)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:139 (lwip: altcp_dbg_get_tcp_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:24062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24062)


<a id="method-capi_f16ba25514e1c52c"></a>
## `altcp_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `err` | `altcp_err_fn` | Обработчик уведомления об ошибке или прерывании соединения. † |

```c
void altcp_err ( struct altcp_pcb * conn , altcp_err_fn err )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_err`](../net.lm2#L20308):**

```lm2
net\lwip\altcp_err(input_conn input_err)
```

**Реализация C:** [altcp.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-277)

Источник: [altcp.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:20302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20302)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:101 (lwip: altcp_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:20302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20302)


<a id="method-capi_7c2db486cf08a3d6"></a>
## `altcp_get_ip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `local` | `int` | Признак запроса локального конца соединения вместо удалённого. † |

**Тип результата LMX:** `@ip_addr_t`.

```c
ip_addr_t * altcp_get_ip ( struct altcp_pcb * conn , int local )
```

**Нативный результат:** `ip_addr_t *`.

**Форма вызова [`altcp_get_ip`](../net.lm2#L20372):**

```lm2
net\lwip\altcp_get_ip(input_conn input_local)
```

**Реализация C:** [altcp.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-487)

Источник: [altcp.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:20365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20365)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:130 (lwip: altcp_get_ip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:20365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20365)


<a id="method-capi_8942f3793bee5799"></a>
## `altcp_get_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `local` | `int` | Признак запроса локального конца соединения вместо удалённого. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t altcp_get_port ( struct altcp_pcb * conn , int local )
```

**Нативный результат:** `u16_t`.

**Форма вызова [`altcp_get_port`](../net.lm2#L20383):**

```lm2
net\lwip\altcp_get_port(input_conn input_local)
```

**Реализация C:** [altcp.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-496)

Источник: [altcp.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-131) · [Адаптер LMX: net.lm2:20376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20376)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:131 (lwip: altcp_get_port)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-131) · [Адаптер LMX: net.lm2:20376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20376)


<a id="method-capi_2020d0728e621c37"></a>
## `altcp_get_tcp_addrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `local` | `int` | Признак запроса локального конца соединения вместо удалённого. † |
| `addr` | `@ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `@u16_t` | Принимает запрошенный локальный или удалённый транспортный порт. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_get_tcp_addrinfo ( struct altcp_pcb * conn , int local , ip_addr_t * addr , u16_t * port )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_get_tcp_addrinfo`](../net.lm2#L20413):**

```lm2
net\lwip\altcp_get_tcp_addrinfo(input_conn input_local input_addr input_port)
```

**Реализация C:** [altcp.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-478)

Источник: [altcp.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:20402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20402)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:129 (lwip: altcp_get_tcp_addrinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:20402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20402)


<a id="method-capi_1ba2dc85393650ee"></a>
## `altcp_keepalive_disable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

```c
void altcp_keepalive_disable ( struct altcp_pcb * conn )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_keepalive_disable`](../net.lm2#L24131):**

```lm2
net\lwip\altcp_keepalive_disable(input_conn)
```

**Реализация C:** [altcp.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-506)

Источник: [altcp.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:134 (lwip: altcp_keepalive_disable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)


<a id="method-capi_79dea38efad403ff"></a>
## `altcp_keepalive_enable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `idle` | `u32_t` | Период бездействия в миллисекундах перед началом проверок TCP keepalive. † |
| `intvl` | `u32_t` | Интервал между проверками TCP keepalive в миллисекундах. † |
| `count` | `u32_t` | Допустимое число проверок keepalive без ответа до признания соединения неисправным. † |

```c
void altcp_keepalive_enable ( struct altcp_pcb * conn , u32_t idle , u32_t intvl , u32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_keepalive_enable`](../net.lm2#L20504):**

```lm2
net\lwip\altcp_keepalive_enable(input_conn input_idle input_intvl input_count)
```

**Реализация C:** [altcp.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-514)

Источник: [altcp.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:20494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20494)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:135 (lwip: altcp_keepalive_enable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:20494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20494)


<a id="method-capi_1680056830f5a33b"></a>
## `altcp_listen_with_backlog_and_err`

вернуть conn для совместимости исходного кода только с callback tcp API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `backlog` | `u8_t` | Максимальное число ожидающих входящих TCP-соединений. † |
| `err` | `@err_t` | Принимает причину ошибки перевода соединения в слушающее состояние. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_listen_with_backlog_and_err ( struct altcp_pcb * conn , u8_t backlog , err_t * err )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_listen_with_backlog_and_err`](../net.lm2#L20530):**

```lm2
net\lwip\altcp_listen_with_backlog_and_err(input_conn input_backlog input_err)
```

**Реализация C:** [altcp.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-329)

Источник: [altcp.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:20520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20520) · [altcp.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:20520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20520) · [altcp.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:20520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:108 (lwip: altcp_listen_with_backlog_and_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:20520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20520)


<a id="method-capi_5a1247b9785f4a26"></a>
## `altcp_mss`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t altcp_mss ( struct altcp_pcb * conn )
```

**Нативный результат:** `u16_t`.

**Форма вызова [`altcp_mss`](../net.lm2#L24108):**

```lm2
net\lwip\altcp_mss(input_conn)
```

**Реализация C:** [altcp.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-406)

Источник: [altcp.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:24103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:120 (lwip: altcp_mss)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:24103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)


<a id="method-capi_5d8102c8048c13c5"></a>
## `altcp_nagle_disable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

```c
void altcp_nagle_disable ( struct altcp_pcb * conn )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_nagle_disable`](../net.lm2#L24136):**

```lm2
net\lwip\altcp_nagle_disable(input_conn)
```

**Реализация C:** [altcp.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-441)

Источник: [altcp.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:123 (lwip: altcp_nagle_disable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)


<a id="method-capi_46f0d3c5cfa264c9"></a>
## `altcp_nagle_disabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `int`.

```c
int altcp_nagle_disabled ( struct altcp_pcb * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`altcp_nagle_disabled`](../net.lm2#L24090):**

```lm2
net\lwip\altcp_nagle_disabled(input_conn)
```

**Реализация C:** [altcp.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-457)

Источник: [altcp.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:24085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24085)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:125 (lwip: altcp_nagle_disabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:24085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24085)


<a id="method-capi_c2bc8e6992499cee"></a>
## `altcp_nagle_enable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

```c
void altcp_nagle_enable ( struct altcp_pcb * conn )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_nagle_enable`](../net.lm2#L24141):**

```lm2
net\lwip\altcp_nagle_enable(input_conn)
```

**Реализация C:** [altcp.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-449)

Источник: [altcp.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-124) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:124 (lwip: altcp_nagle_enable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-124) · [Адаптер LMX: net.lm2:24122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24122)


<a id="method-capi_b5bb4ba2351bcba2"></a>
## `altcp_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@altcp_allocator_t` | Обработчик создания соединения altcp и связанный контекст аллокатора. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_new ( altcp_allocator_t * allocator )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_new`](../net.lm2#L23838):**

```lm2
net\lwip\altcp_new(input_allocator)
```

**Реализация C:** [altcp.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-174)

Источник: [altcp.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:23833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:92 (lwip: altcp_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:23833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)


<a id="method-capi_ced041dcf99e7942"></a>
## `altcp_new_ip6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@altcp_allocator_t` | Обработчик создания соединения altcp и связанный контекст аллокатора. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_new_ip6 ( altcp_allocator_t * allocator )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_new_ip6`](../net.lm2#L23843):**

```lm2
net\lwip\altcp_new_ip6(input_allocator)
```

**Реализация C:** [altcp.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-164)

Источник: [altcp.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:23833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:93 (lwip: altcp_new_ip6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:23833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23833)


<a id="method-capi_96829722bed9bbcf"></a>
## `altcp_new_ip_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@altcp_allocator_t` | function распределения и argument |
| `ip_type` | `u8_t` | IP версия печатной платы (`lwip_ip_addr_type`) |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_new_ip_type ( altcp_allocator_t * allocator , u8_t ip_type )
```

**Результат:** новый altcp_pcb или NULL при ошибке

**Форма вызова [`altcp_new_ip_type`](../net.lm2#L19969):**

```lm2
net\lwip\altcp_new_ip_type(input_allocator input_ip_type)
```

**Реализация C:** [altcp.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-189)

Источник: [altcp.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-179) · [altcp.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:19961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19961)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:94 (lwip: altcp_new_ip_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:19961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19961)


<a id="method-capi_b346c0c084de2565"></a>
## `altcp_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_output ( struct altcp_pcb * conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_output`](../net.lm2#L24081):**

```lm2
net\lwip\altcp_output(input_conn)
```

**Реализация C:** [altcp.c:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-393)

Источник: [altcp.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:24071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:118 (lwip: altcp_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:24071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24071)


<a id="method-capi_63952b9367d7a40f"></a>
## `altcp_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `poll` | `altcp_poll_fn` | Обработчик, периодически вызываемый при бездействии TCP-соединения. † |
| `interval` | `u8_t` | Интервал опроса в тактах медленного таймера TCP. † |

```c
void altcp_poll ( struct altcp_pcb * conn , altcp_poll_fn poll , u8_t interval )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_poll`](../net.lm2#L20321):**

```lm2
net\lwip\altcp_poll(input_conn input_poll input_interval)
```

**Реализация C:** [altcp.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-261)

Источник: [altcp.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:20313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20313)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:100 (lwip: altcp_poll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:20313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20313)


<a id="method-capi_e316a7508634b75e"></a>
## `altcp_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `recv` | `altcp_recv_fn` | Обработчик входящих данных в буфере пакета или признака конца потока. † |

```c
void altcp_recv ( struct altcp_pcb * conn , altcp_recv_fn recv )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_recv`](../net.lm2#L20332):**

```lm2
net\lwip\altcp_recv(input_conn input_recv)
```

**Реализация C:** [altcp.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-237)

Источник: [altcp.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:20326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20326)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:98 (lwip: altcp_recv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:20326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20326)


<a id="method-capi_b3f201bac1556e16"></a>
## `altcp_recved`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `len` | `u16_t` | Число принятых байтов, потреблённых приложением и возвращаемых в окно приёма TCP. † |

```c
void altcp_recved ( struct altcp_pcb * conn , u16_t len )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_recved`](../net.lm2#L20489):**

```lm2
net\lwip\altcp_recved(input_conn input_len)
```

**Реализация C:** [altcp.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-291)

Источник: [altcp.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:20483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20483)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:103 (lwip: altcp_recved)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:20483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20483)


<a id="method-capi_dadb840479cc1027"></a>
## `altcp_sent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `sent` | `altcp_sent_fn` | Обработчик уведомления о подтверждении переданных байтов TCP. † |

```c
void altcp_sent ( struct altcp_pcb * conn , altcp_sent_fn sent )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_sent`](../net.lm2#L20343):**

```lm2
net\lwip\altcp_sent(input_conn input_sent)
```

**Реализация C:** [altcp.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-249)

Источник: [altcp.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:20337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20337)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:99 (lwip: altcp_sent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:20337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20337)


<a id="method-capi_9bfef7abf43a54bc"></a>
## `altcp_setprio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `prio` | `u8_t` | Приоритет TCP-соединения, используемый при освобождении ресурсов соединений. † |

```c
void altcp_setprio ( struct altcp_pcb * conn , u8_t prio )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_setprio`](../net.lm2#L20515):**

```lm2
net\lwip\altcp_setprio(input_conn input_prio)
```

**Реализация C:** [altcp.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-470)

Источник: [altcp.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:20509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20509)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:127 (lwip: altcp_setprio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:20509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20509)


<a id="method-capi_cfb052e9019c2c0a"></a>
## `altcp_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `shut_rx` | `int` | Признак прекращения приёма данных этим соединением. † |
| `shut_tx` | `int` | Признак прекращения передачи данных этим соединением. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_shutdown ( struct altcp_pcb * conn , int shut_rx , int shut_tx )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_shutdown`](../net.lm2#L20397):**

```lm2
net\lwip\altcp_shutdown(input_conn input_shut_rx input_shut_tx)
```

**Реализация C:** [altcp.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-367)

Источник: [altcp.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:20388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20388)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:115 (lwip: altcp_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:20388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20388)


<a id="method-capi_1f656585165371d2"></a>
## `altcp_sndbuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t altcp_sndbuf ( struct altcp_pcb * conn )
```

**Нативный результат:** `u16_t`.

**Форма вызова [`altcp_sndbuf`](../net.lm2#L24113):**

```lm2
net\lwip\altcp_sndbuf(input_conn)
```

**Реализация C:** [altcp.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-419)

Источник: [altcp.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:24103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:121 (lwip: altcp_sndbuf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:24103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)


<a id="method-capi_bad06242905a6e43"></a>
## `altcp_sndqueuelen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t altcp_sndqueuelen ( struct altcp_pcb * conn )
```

**Нативный результат:** `u16_t`.

**Форма вызова [`altcp_sndqueuelen`](../net.lm2#L24118):**

```lm2
net\lwip\altcp_sndqueuelen(input_conn)
```

<a id="worked-capi_bad06242905a6e43"></a>
**Пример на LMX · `altcp_sndqueuelen`**

Соберём входные данные для `altcp_sndqueuelen` в одном описании метода.

```lm2
ReadAltcpSndqueuelen:
    @net\lwip\struct_altcp_pcb: conn
    return: net\lwip\u16_t
    run:
        return: net\lwip\altcp_sndqueuelen(conn)
```

При вызове `run` получим значение типа `u16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [altcp.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-432)

Источник: [altcp.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:24103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:122 (lwip: altcp_sndqueuelen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:24103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24103)


<a id="method-capi_a0d65f43bbf912e9"></a>
## `altcp_tcp_alloc`

function allocator altcp_tcp соответствует `altcp_allocator_t` / `altcp_new`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `@` | Неиспользуемое поле контекста аллокатора в обычном TCP-аллокаторе altcp. † |
| `ip_type` | `u8_t` | Режим семейства IP-адресов для создаваемого соединения. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_tcp_alloc ( void * arg , u8_t ip_type )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_tcp_alloc`](../net.lm2#L19949):**

```lm2
net\lwip\altcp_tcp_alloc(input_arg input_ip_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pointer arg не используется для TCP.

</details>

**Реализация C:** [altcp_tcp.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-218)

Источник: [altcp_tcp.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-213) · [altcp_tcp.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:19941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19941) · [altcp_tcp.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-213)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_49cb346d6be17ac1"></a>
## `altcp_tcp_new_ip_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip_type` | `u8_t` | Режим семейства IP-адресов для создаваемого соединения. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_tcp_new_ip_type ( u8_t ip_type )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_tcp_new_ip_type`](../net.lm2#L25463):**

```lm2
net\lwip\altcp_tcp_new_ip_type(input_ip_type)
```

**Реализация C:** [altcp_tcp.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-195)

Источник: [altcp_tcp.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-56) · [Адаптер LMX: net.lm2:25458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25458)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e51a3601d56b689a"></a>
## `altcp_tcp_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tpcb` | `@struct_tcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_tcp_wrap ( struct tcp_pcb * tpcb )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_tcp_wrap`](../net.lm2#L24633):**

```lm2
net\lwip\altcp_tcp_wrap(input_tpcb)
```

**Реализация C:** [altcp_tcp.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=ru#line-225)

Источник: [altcp_tcp.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=ru#line-64) · [Адаптер LMX: net.lm2:24628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24628)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ccbf318900e82b72"></a>
## `altcp_tls_alloc`

altcp_allocator_t / `altcp_new`. 'arg'  должен содержать структуру altcp_tls_config *.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `@` | Настройки TLS, переданные через общий контекст аллокатора altcp. † |
| `ip_type` | `u8_t` | Режим семейства IP-адресов для создаваемого соединения. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_tls_alloc ( void * arg , u8_t ip_type )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_tls_alloc`](../net.lm2#L19956):**

```lm2
net\lwip\altcp_tls_alloc(input_arg input_ip_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта стандартная function allocator создает плату altcp для TLS поверх TCP.

</details>

**Реализация C:** [altcp_alloc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-80)

Источник: [altcp_alloc.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-77) · [altcp_tls.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:19941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19941) · [altcp_tls.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:19941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19941) · [altcp_alloc.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-77) · [altcp_tls.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-139) · [Адаптер LMX: net.lm2:19941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19941)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d6f4dec4153c00cf"></a>
## `altcp_tls_config_server_add_privkey_cert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@struct_altcp_tls_config` | Настройки TLS с учётными данными конца соединения, доверенными сертификатами и настройками согласования протоколов. † |
| `privkey` | `const: @u8_t` | Байты закодированного закрытого ключа идентификации конца TLS-соединения. † |
| `privkey_len` | `size_t` | Длина или размер данных, на которые ссылается `privkey`. † |
| `privkey_pass` | `const: @u8_t` | Байты пароля для расшифровки закодированного закрытого ключа TLS. † |
| `privkey_pass_len` | `size_t` | Длина или размер данных, на которые ссылается `privkey_pass`. † |
| `cert` | `const: @u8_t` | Байты закодированного сертификата либо доверенного CA для этой операции настройки TLS. † |
| `cert_len` | `size_t` | Длина или размер данных, на которые ссылается `cert`. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_tls_config_server_add_privkey_cert ( struct altcp_tls_config * config , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_tls_config_server_add_privkey_cert`](../net.lm2#L20567):**

```lm2
net\lwip\altcp_tls_config_server_add_privkey_cert(input_config input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
```

Источник: [altcp_tls.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:20548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20548) · [altcp_tls.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:20548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20548) · [altcp_tls.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:20548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20548)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1eda2fe7a4e9d468"></a>
## `altcp_tls_configure_alpn_protocols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conf` | `@struct_altcp_tls_config` | Настройки TLS с учётными данными конца соединения, доверенными сертификатами и настройками согласования протоколов. † |
| `protos` | `const: @@char` | Список имён протоколов ALPN, предлагаемых или принимаемых при согласовании TLS. † |

**Тип результата LMX:** `int`.

```c
int altcp_tls_configure_alpn_protocols ( struct altcp_tls_config * conf , const char * * protos )
```

**Нативный результат:** `int`.

**Форма вызова [`altcp_tls_configure_alpn_protocols`](../net.lm2#L20543):**

```lm2
net\lwip\altcp_tls_configure_alpn_protocols(input_conf input_protos)
```

Источник: [altcp_tls.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:20535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20535) · [altcp_tls.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-111) · [Адаптер LMX: net.lm2:20535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20535) · [altcp_tls.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:20535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20535)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d84052a48628292d"></a>
## `altcp_tls_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `@`.

```c
void * altcp_tls_context ( struct altcp_pcb * conn )
```

**Нативный результат:** `void *`.

**Форма вызова [`altcp_tls_context`](../net.lm2#L24099):**

```lm2
net\lwip\altcp_tls_context(input_conn)
```

Источник: [altcp_tls.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-147) · [Адаптер LMX: net.lm2:24094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24094) · [altcp_tls.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-151) · [Адаптер LMX: net.lm2:24094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24094)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fcefb326e4b4cf56"></a>
## `altcp_tls_create_config_client`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cert` | `const: @u8_t` | Байты закодированного сертификата либо доверенного CA для этой операции настройки TLS. † |
| `cert_len` | `size_t` | Длина или размер данных, на которые ссылается `cert`. † |

**Тип результата LMX:** `@struct_altcp_tls_config`.

```c
struct altcp_tls_config * altcp_tls_create_config_client ( const u8_t * cert , size_t cert_len )
```

**Нативный результат:** `struct altcp_tls_config *`.

**Форма вызова [`altcp_tls_create_config_client`](../net.lm2#L20227):**

```lm2
net\lwip\altcp_tls_create_config_client(input_cert input_cert_len)
```

Источник: [altcp_tls.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:20219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20219) · [altcp_tls.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:20219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20219) · [altcp_tls.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:20219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20219)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0829e8439f9b638c"></a>
## `altcp_tls_create_config_client_2wayauth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ca` | `const: @u8_t` | Байты закодированного сертификата либо доверенного CA для этой операции настройки TLS. † |
| `ca_len` | `size_t` | Длина или размер данных, на которые ссылается `ca`. † |
| `privkey` | `const: @u8_t` | Байты закодированного закрытого ключа идентификации конца TLS-соединения. † |
| `privkey_len` | `size_t` | Длина или размер данных, на которые ссылается `privkey`. † |
| `privkey_pass` | `const: @u8_t` | Байты пароля для расшифровки закодированного закрытого ключа TLS. † |
| `privkey_pass_len` | `size_t` | Длина или размер данных, на которые ссылается `privkey_pass`. † |
| `cert` | `const: @u8_t` | Байты закодированного сертификата либо доверенного CA для этой операции настройки TLS. † |
| `cert_len` | `size_t` | Длина или размер данных, на которые ссылается `cert`. † |

**Тип результата LMX:** `@struct_altcp_tls_config`.

```c
struct altcp_tls_config * altcp_tls_create_config_client_2wayauth ( const u8_t * ca , size_t ca_len , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

**Нативный результат:** `struct altcp_tls_config *`.

**Форма вызова [`altcp_tls_create_config_client_2wayauth`](../net.lm2#L20253):**

```lm2
net\lwip\altcp_tls_create_config_client_2wayauth(input_ca input_ca_len input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
```

Источник: [altcp_tls.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20232) · [altcp_tls.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:20232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20232) · [altcp_tls.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b6bf686c183d2aad"></a>
## `altcp_tls_create_config_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cert_count` | `u8_t` | Число пар сертификат/ключ сервера, для которых резервируются настройки. † |

**Тип результата LMX:** `@struct_altcp_tls_config`.

```c
struct altcp_tls_config * altcp_tls_create_config_server ( u8_t cert_count )
```

**Нативный результат:** `struct altcp_tls_config *`.

**Форма вызова [`altcp_tls_create_config_server`](../net.lm2#L25434):**

```lm2
net\lwip\altcp_tls_create_config_server(input_cert_count)
```

Источник: [altcp_tls.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:25429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25429) · [altcp_tls.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:25429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25429) · [altcp_tls.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:25429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_39413472d0a59ea1"></a>
## `altcp_tls_create_config_server_privkey_cert`

altcp_tls_config_server_add_privkey_cert)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `privkey` | `const: @u8_t` | Байты закодированного закрытого ключа идентификации конца TLS-соединения. † |
| `privkey_len` | `size_t` | Длина или размер данных, на которые ссылается `privkey`. † |
| `privkey_pass` | `const: @u8_t` | Байты пароля для расшифровки закодированного закрытого ключа TLS. † |
| `privkey_pass_len` | `size_t` | Длина или размер данных, на которые ссылается `privkey_pass`. † |
| `cert` | `const: @u8_t` | Байты закодированного сертификата либо доверенного CA для этой операции настройки TLS. † |
| `cert_len` | `size_t` | Длина или размер данных, на которые ссылается `cert`. † |

**Тип результата LMX:** `@struct_altcp_tls_config`.

```c
struct altcp_tls_config * altcp_tls_create_config_server_privkey_cert ( const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

**Нативный результат:** `struct altcp_tls_config *`.

**Форма вызова [`altcp_tls_create_config_server_privkey_cert`](../net.lm2#L20275):**

```lm2
net\lwip\altcp_tls_create_config_server_privkey_cert(input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
```

Источник: [altcp_tls.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:20258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20258) · [altcp_tls.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:20258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20258) · [altcp_tls.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:20258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d2c8dc56eaa9a276"></a>
## `altcp_tls_free_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conf` | `@struct_altcp_tls_config` | Настройки TLS с учётными данными конца соединения, доверенными сертификатами и настройками согласования протоколов. † |

```c
void altcp_tls_free_config ( struct altcp_tls_config * conf )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_tls_free_config`](../net.lm2#L24151):**

```lm2
net\lwip\altcp_tls_free_config(input_conf)
```

Источник: [altcp_tls.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24146) · [altcp_tls.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24146) · [altcp_tls.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_761a3fc95ad5e325"></a>
## `altcp_tls_free_entropy`

### Аргументы

Без аргументов.

```c
void altcp_tls_free_entropy ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_tls_free_entropy`](../net.lm2#L23594):**

```lm2
net\lwip\altcp_tls_free_entropy()
```

Источник: [altcp_tls.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [altcp_tls.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f87be717a1d614d2"></a>
## `altcp_tls_free_session`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@struct_altcp_tls_session` | Объект кэша TLS-сеанса, инициализируемый, заполняемый или освобождаемый этой операцией. † |

```c
void altcp_tls_free_session ( struct altcp_tls_session * dest )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_tls_free_session`](../net.lm2#L24161):**

```lm2
net\lwip\altcp_tls_free_session(input_dest)
```

Источник: [altcp_tls.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-184) · [Адаптер LMX: net.lm2:24156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156) · [altcp_tls.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-188) · [Адаптер LMX: net.lm2:24156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156) · [altcp_tls.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-184) · [Адаптер LMX: net.lm2:24156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b1ba81215c310ac0"></a>
## `altcp_tls_get_session`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `dest` | `@struct_altcp_tls_session` | Объект кэша TLS-сеанса, инициализируемый, заполняемый или освобождаемый этой операцией. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_tls_get_session ( struct altcp_pcb * conn , struct altcp_tls_session * dest )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_tls_get_session`](../net.lm2#L20467):**

```lm2
net\lwip\altcp_tls_get_session(input_conn input_dest)
```

Источник: [altcp_tls.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-170) · [Адаптер LMX: net.lm2:20459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20459) · [altcp_tls.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-175) · [Адаптер LMX: net.lm2:20459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20459) · [altcp_tls.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-170) · [Адаптер LMX: net.lm2:20459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20459)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0881a614d35461ad"></a>
## `altcp_tls_init_session`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@struct_altcp_tls_session` | Объект кэша TLS-сеанса, инициализируемый, заполняемый или освобождаемый этой операцией. † |

```c
void altcp_tls_init_session ( struct altcp_tls_session * dest )
```

**Нативный результат:** `void`.

**Форма вызова [`altcp_tls_init_session`](../net.lm2#L24167):**

```lm2
net\lwip\altcp_tls_init_session(input_dest)
```

Источник: [altcp_tls.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-164) · [Адаптер LMX: net.lm2:24156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156) · [altcp_tls.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-168) · [Адаптер LMX: net.lm2:24156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156) · [altcp_tls.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-164) · [Адаптер LMX: net.lm2:24156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f6dab84e2a4e7cda"></a>
## `altcp_tls_new`

Эта стандартная function allocator создает плату altcp для TLS поверх TCP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@struct_altcp_tls_config` | Настройки TLS с учётными данными конца соединения, доверенными сертификатами и настройками согласования протоколов. † |
| `ip_type` | `u8_t` | Режим семейства IP-адресов для создаваемого соединения. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_tls_new ( struct altcp_tls_config * config , u8_t ip_type )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_tls_new`](../net.lm2#L20595):**

```lm2
net\lwip\altcp_tls_new(input_config input_ip_type)
```

**Реализация C:** [altcp_alloc.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-61)

Источник: [altcp_alloc.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-58) · [altcp_tls.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:20586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20586) · [altcp_tls.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:20586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20586) · [altcp_alloc.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=ru#line-58) · [altcp_tls.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:20586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20586)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_bd7fe033d1045c6b"></a>
## `altcp_tls_set_session`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `from` | `@struct_altcp_tls_session` | Сохранённое состояние TLS-сеанса для возобновления. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_tls_set_session ( struct altcp_pcb * conn , struct altcp_tls_session * from )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_tls_set_session`](../net.lm2#L20478):**

```lm2
net\lwip\altcp_tls_set_session(input_conn input_from)
```

Источник: [altcp_tls.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:20471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20471) · [altcp_tls.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-182) · [Адаптер LMX: net.lm2:20471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20471) · [altcp_tls.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:20471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20471)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_feac1cc97b36d2fd"></a>
## `altcp_tls_wrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `@struct_altcp_tls_config` | Настройки TLS с учётными данными конца соединения, доверенными сертификатами и настройками согласования протоколов. † |
| `inner_pcb` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

**Тип результата LMX:** `@struct_altcp_pcb`.

```c
struct altcp_pcb * altcp_tls_wrap ( struct altcp_tls_config * config , struct altcp_pcb * inner_pcb )
```

**Нативный результат:** `struct altcp_pcb *`.

**Форма вызова [`altcp_tls_wrap`](../net.lm2#L20581):**

```lm2
net\lwip\altcp_tls_wrap(input_config input_inner_pcb)
```

Источник: [altcp_tls.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:20572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20572) · [altcp_tls.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-132) · [Адаптер LMX: net.lm2:20572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20572) · [altcp_tls.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:20572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20572)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f11f601de3e57b6c"></a>
## `altcp_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_altcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `dataptr` | `const: @` | Байты приложения для постановки в очередь передачи TCP. † |
| `len` | `u16_t` | Число байтов приложения, предлагаемых для передачи TCP. † |
| `apiflags` | `u8_t` | Флаги записи или приёма lwIP для копирования, продолжения и блокирующего поведения этой операции. † |

**Тип результата LMX:** `err_t`.

```c
err_t altcp_write ( struct altcp_pcb * conn , const void * dataptr , u16_t len , u8_t apiflags )
```

**Нативный результат:** `err_t`.

**Форма вызова [`altcp_write`](../net.lm2#L20360):**

```lm2
net\lwip\altcp_write(input_conn input_dataptr input_len input_apiflags)
```

**Реализация C:** [altcp.c:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=ru#line-380)

Источник: [altcp.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:20348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20348)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: altcp.h:117 (lwip: altcp_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:20348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20348)


<a id="method-capi_f1e41b6874cf469f"></a>
## `autoip_accept_packet`

для внутреннего использования lwIP с помощью ip4.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `addr` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `u8_t`.

```c
u8_t autoip_accept_packet ( struct netif * netif , const ip4_addr_t * addr )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`autoip_accept_packet`](../net.lm2#L20999):**

```lm2
net\lwip\autoip_accept_packet(input_netif input_addr)
```

**Реализация C:** [autoip.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-372)

Источник: [autoip.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:20991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20991) · [autoip.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:20991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20991)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f66c684f6afeff86"></a>
## `autoip_network_changed_link_down`

Обработать возможное изменение конфигурации сети: соединение отключено.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void autoip_network_changed_link_down ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`autoip_network_changed_link_down`](../net.lm2#L24327):**

```lm2
net\lwip\autoip_network_changed_link_down(input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если настроен адрес AutoIP и AutoIP взаимодействует с DHCP, остановите модуль autoip. Когда ссылка поднимается, мы не хотим, чтобы модуль autoip запускался снова. DHCP при необходимости инициирует autoip.

</details>

**Реализация C:** [autoip.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-323)

Источник: [autoip.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-315) · [autoip.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ab92322c56f6b8b1"></a>
## `autoip_network_changed_link_up`

Обработать возможное изменение конфигурации сети: подключиться

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void autoip_network_changed_link_up ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`autoip_network_changed_link_up`](../net.lm2#L24333):**

```lm2
net\lwip\autoip_network_changed_link_up(input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если настроен адрес AutoIP и AutoIP не взаимодействует с DHCP, начните поиск предыдущего адреса.

</details>

**Реализация C:** [autoip.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-302)

Источник: [autoip.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-295) · [autoip.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9f86d64a069be10a"></a>
## `autoip_remove_struct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, для которого нужно установить структуру autoip |

```c
void autoip_remove_struct ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`autoip_remove_struct`](../net.lm2#L24338):**

```lm2
net\lwip\autoip_remove_struct(input_netif)
```

**Реализация C:** [autoip.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-119)

Источник: [autoip.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-112) · [autoip.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2a52ae5f6d71607f"></a>
## `autoip_set_struct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, для которого нужно установить структуру autoip |
| `autoip` | `@struct_autoip` | (неинициализированная) структура autoip, выделенная приложением |

```c
void autoip_set_struct ( struct netif * netif , struct autoip * autoip )
```

**Нативный результат:** `void`.

**Форма вызова [`autoip_set_struct`](../net.lm2#L21345):**

```lm2
net\lwip\autoip_set_struct(input_netif input_autoip)
```

**Реализация C:** [autoip.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-98)

Источник: [autoip.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-89) · [autoip.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:21339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21339)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_118617fdabd5d75e"></a>
## `autoip_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором запускается клиент AutoIP |

**Тип результата LMX:** `err_t`.

```c
err_t autoip_start ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`autoip_start`](../net.lm2#L24253):**

```lm2
net\lwip\autoip_start(input_netif)
```

**Реализация C:** [autoip.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-244)

Источник: [autoip.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-237) · [autoip.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4ef8ea9ffeb8a5cb"></a>
## `autoip_stop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором останавливается клиент AutoIP |

**Тип результата LMX:** `err_t`.

```c
err_t autoip_stop ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`autoip_stop`](../net.lm2#L24258):**

```lm2
net\lwip\autoip_stop(input_netif)
```

**Реализация C:** [autoip.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-341)

Источник: [autoip.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-334) · [autoip.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0973d5e144689de5"></a>
## `autoip_supplied_address`

проверьте, предоставил ли AutoIP netif->ip_addr

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | нетиф для проверки |

**Тип результата LMX:** `u8_t`.

```c
u8_t autoip_supplied_address ( struct netif * netif )
```

**Результат:** 1, если AutoIP предоставил netif->ip_addr (в противном случае укажите BOUND),
0

**Форма вызова [`autoip_supplied_address`](../net.lm2#L24313):**

```lm2
net\lwip\autoip_supplied_address(input_netif)
```

**Реализация C:** [autoip.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-363)

Источник: [autoip.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=ru#line-356) · [autoip.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:24306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24306)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e2da781a28557e8b"></a>
## `dhcp6_cleanup`

Удалите структуру dhcp6, ранее установленную в netif, с помощью dhcp6_set_struct().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, из которого нужно удалить структуру DHCP |

```c
void dhcp6_cleanup ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp6_cleanup`](../net.lm2#L24344):**

```lm2
net\lwip\dhcp6_cleanup(input_netif)
```

**Реализация C:** [dhcp6.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-206)

Источник: [dhcp6.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-197) · [dhcp6.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317) · [dhcp6.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f613129591c2b502"></a>
## `dhcp6_disable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void dhcp6_disable ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp6_disable`](../net.lm2#L24349):**

```lm2
net\lwip\dhcp6_disable(input_netif)
```

**Реализация C:** [dhcp6.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-346)

Источник: [dhcp6.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0a74f7ca5b43eb03"></a>
## `dhcp6_enable_stateful`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t dhcp6_enable_stateful ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`dhcp6_enable_stateful`](../net.lm2#L24263):**

```lm2
net\lwip\dhcp6_enable_stateful(input_netif)
```

**Реализация C:** [dhcp6.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-299)

Источник: [dhcp6.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-287) · [dhcp6.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a796aa71c1db6222"></a>
## `dhcp6_enable_stateless`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t dhcp6_enable_stateless ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`dhcp6_enable_stateless`](../net.lm2#L24268):**

```lm2
net\lwip\dhcp6_enable_stateless(input_netif)
```

**Реализация C:** [dhcp6.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-316)

Источник: [dhcp6.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_46104737c1e4af67"></a>
## `dhcp6_nd6_ra_trigger`

Эта function вызывается из модуля nd6 при получении сообщения RA. Она запускает запросы DHCPv6 (если включено).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `managed_addr_config` | `u8_t` | Флаг управляемой настройки адресов объявления маршрутизатора IPv6, управляющий конфигурацией адреса DHCPv6. † |
| `other_config` | `u8_t` | Флаг прочей конфигурации объявления маршрутизатора IPv6, управляющий запросами настройки DHCPv6. † |

```c
void dhcp6_nd6_ra_trigger ( struct netif * netif , u8_t managed_addr_config , u8_t other_config )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp6_nd6_ra_trigger`](../net.lm2#L21536):**

```lm2
net\lwip\dhcp6_nd6_ra_trigger(input_netif input_managed_addr_config input_other_config)
```

**Реализация C:** [dhcp6.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-586)

Источник: [dhcp6.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-582) · [dhcp6.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:21525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21525) · [dhcp6.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-582)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c68fb5f378c3c7a5"></a>
## `dhcp6_set_ntp_servers`

Эта function должна существовать, иначе говоря, для добавления предлагаемых серверов NTP в движок NTP (или SNTP). См. LWIP_DHCP6_MAX_NTP_SERVERS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_ntp_servers` | `u8_t` | Число адресов серверов NTP, предоставленных DHCP. † |
| `ntp_server_addrs` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |

```c
extern void dhcp6_set_ntp_servers ( u8_t num_ntp_servers , const ip_addr_t * ntp_server_addrs )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp6_set_ntp_servers`](../net.lm2#L23324):**

```lm2
net\lwip\dhcp6_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
```

Источник: [dhcp6.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:23316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23316) · [dhcp6.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:23316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23316) · [dhcp6.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:23316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23316)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6a6878cced9053f1"></a>
## `dhcp6_set_struct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, для которого нужно установить структуру DHCP |
| `dhcp6` | `@struct_dhcp6` | (неинициализированная) структура dhcp6, выделенная приложением |

```c
void dhcp6_set_struct ( struct netif * netif , struct dhcp6 * dhcp6 )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp6_set_struct`](../net.lm2#L21367):**

```lm2
net\lwip\dhcp6_set_struct(input_netif input_dhcp6)
```

**Реализация C:** [dhcp6.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-185)

Источник: [dhcp6.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-176) · [dhcp6.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:21361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21361)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e3c73f8aa70b0479"></a>
## `dhcp6_tmr`

Обработка timeout DHCPv6 (эта function должна вызываться каждые 500 мс, см. `DHCP6_TIMER_MSECS`).

### Аргументы

Без аргументов.

```c
void dhcp6_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp6_tmr`](../net.lm2#L23600):**

```lm2
net\lwip\dhcp6_tmr()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ожидается, что сервер DHCPv6 ответит в течение короткого периода времени.
Этот таймер проверяет, истекло ли время ожидания ожидания запроса DHCPv6.

</details>

**Реализация C:** [dhcp6.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-799)

Источник: [dhcp6.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fdhcp6.c&lang=ru#line-791) · [dhcp6.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp6.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ed5e0240268671df"></a>
## `dhcp_cleanup`

Удалите структуру dhcp, ранее установленную в netif, с помощью dhcp_set_struct().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, из которого нужно удалить структуру DHCP |

```c
void dhcp_cleanup ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_cleanup`](../net.lm2#L24355):**

```lm2
net\lwip\dhcp_cleanup(input_netif)
```

**Реализация C:** [dhcp.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-778)

Источник: [dhcp.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-772) · [dhcp.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317) · [dhcp.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a53b589669814bf8"></a>
## `dhcp_coarse_tmr`

звонить каждую минуту

### Аргументы

Без аргументов.

```c
void dhcp_coarse_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_coarse_tmr`](../net.lm2#L23606):**

```lm2
net\lwip\dhcp_coarse_tmr()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Таймер DHCP, который проверяет timeout продления/перепривязки аренды.
Должен вызываться раз в минуту (см. `DHCP_COARSE_TIMER_SECS`).

</details>

**Реализация C:** [dhcp.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-510)

Источник: [dhcp.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-505) · [dhcp.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [dhcp.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_eacd092dbb91bfee"></a>
## `dhcp_fine_tmr`

звонить каждые полсекунды

### Аргументы

Без аргументов.

```c
void dhcp_fine_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_fine_tmr`](../net.lm2#L23612):**

```lm2
net\lwip\dhcp_fine_tmr()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обработка timeout транзакции DHCP (эта function должна вызываться каждые 500 мс, см. `DHCP_FINE_TIMER_MSECS`).

Ожидается, что сервер DHCP ответит в течение короткого периода времени.
Этот таймер проверяет, истекло ли timeout ожидающего запроса DHCP.

</details>

**Реализация C:** [dhcp.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-548)

Источник: [dhcp.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-540) · [dhcp.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [dhcp.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-138) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fe9b04d40546e076"></a>
## `dhcp_inform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Сетевой интерфейс lwIP |

```c
void dhcp_inform ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_inform`](../net.lm2#L24360):**

```lm2
net\lwip\dhcp_inform(input_netif)
```

**Реализация C:** [dhcp.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-895)

Источник: [dhcp.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-884) · [dhcp.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-131) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f2e1406464ca804f"></a>
## `dhcp_network_changed_link_up`

Обработайте возможные изменения в конфигурации сети.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void dhcp_network_changed_link_up ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_network_changed_link_up`](../net.lm2#L24366):**

```lm2
net\lwip\dhcp_network_changed_link_up(input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При этом происходит переход в состояние REBOOTING, чтобы убедиться, что текущий привязанный адрес все еще действителен.

</details>

**Реализация C:** [dhcp.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-939)

Источник: [dhcp.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-933) · [dhcp.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-132) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3e14345f8bf765d1"></a>
## `dhcp_release`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t dhcp_release ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`dhcp_release`](../net.lm2#L24273):**

```lm2
net\lwip\dhcp_release(input_netif)
```

**Реализация C:** [dhcp.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1401)

Источник: [dhcp.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-128) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_cd411715f7345edd"></a>
## `dhcp_release_and_stop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс |

```c
void dhcp_release_and_stop ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_release_and_stop`](../net.lm2#L24371):**

```lm2
net\lwip\dhcp_release_and_stop(input_netif)
```

**Реализация C:** [dhcp.c:1326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1326)

Источник: [dhcp.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1319) · [dhcp.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2fb3ee10a85a5f64"></a>
## `dhcp_renew`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, который должен продлить аренду |

**Тип результата LMX:** `err_t`.

```c
err_t dhcp_renew ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`dhcp_renew`](../net.lm2#L24278):**

```lm2
net\lwip\dhcp_renew(input_netif)
```

**Реализация C:** [dhcp.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1158)

Источник: [dhcp.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1151) · [dhcp.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_07d1c8f1ff2654e2"></a>
## `dhcp_set_ntp_servers`

Эта function должна существовать, иначе говоря, для добавления предлагаемых серверов NTP в движок NTP (или SNTP). См. LWIP_DHCP_MAX_NTP_SERVERS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_ntp_servers` | `u8_t` | Число адресов серверов NTP, предоставленных DHCP. † |
| `ntp_server_addrs` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

```c
extern void dhcp_set_ntp_servers ( u8_t num_ntp_servers , const ip4_addr_t * ntp_server_addrs )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_set_ntp_servers`](../net.lm2#L23311):**

```lm2
net\lwip\dhcp_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
```

Источник: [dhcp.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:23303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23303) · [dhcp.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:23303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23303) · [dhcp.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:23303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23303)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_60c2f2e62bf4f5a9"></a>
## `dhcp_set_struct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, для которого нужно установить структуру DHCP |
| `dhcp` | `@struct_dhcp` | (неинициализированная) структура DHCP, выделенная приложением |

```c
void dhcp_set_struct ( struct netif * netif , struct dhcp * dhcp )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_set_struct`](../net.lm2#L21356):**

```lm2
net\lwip\dhcp_set_struct(input_netif input_dhcp)
```

**Реализация C:** [dhcp.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-757)

Источник: [dhcp.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-748) · [dhcp.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:21350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21350)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6894b861e4d9b024"></a>
## `dhcp_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Сетевой интерфейс lwIP |

**Тип результата LMX:** `err_t`.

```c
err_t dhcp_start ( struct netif * netif )
```

**Результат:** error code lwIP
- ERR_OK - Нет ошибки
- ERR_MEM - Недостаточно memory

**Форма вызова [`dhcp_start`](../net.lm2#L24284):**

```lm2
net\lwip\dhcp_start(input_netif)
```

<a id="worked-capi_6894b861e4d9b024"></a>
**Пример на LMX · `dhcp_start`**

Вызовем `dhcp_start` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\lwip\err_t: observed := net\lwip\dhcp_start(netif)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [dhcp.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-807)

Источник: [dhcp.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-793) · [dhcp.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_bcf8de7c1f1bd33e"></a>
## `dhcp_stop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс |

```c
void dhcp_stop ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`dhcp_stop`](../net.lm2#L24376):**

```lm2
net\lwip\dhcp_stop(input_netif)
```

**Реализация C:** [dhcp.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1413)

Источник: [dhcp.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317) · [dhcp.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1413) · [dhcp.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1319)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_93dbb5f406e9aa92"></a>
## `dhcp_supplied_address`

проверьте, предоставил ли DHCP netif->ip_addr

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `const: @struct_netif` | нетиф для проверки |

**Тип результата LMX:** `u8_t`.

```c
u8_t dhcp_supplied_address ( const struct netif * netif )
```

**Результат:** 1, если DHCP предоставил netif->ip_addr (в противном случае указывается BOUND или RENEWING),
0

**Форма вызова [`dhcp_supplied_address`](../net.lm2#L24017):**

```lm2
net\lwip\dhcp_supplied_address(input_netif)
```

**Реализация C:** [dhcp.c:2000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-2000)

Источник: [dhcp.c:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=ru#line-1993) · [dhcp.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=ru#line-134) · [Адаптер LMX: net.lm2:24010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24010)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e4f7865d3416b5a8"></a>
## `dns_gethostbyname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hostname` | `const: @char` | имя хоста, которое должно быть запрошено |
| `addr` | `@ip_addr_t` | pointer на ip_addr_t, где хранить адрес, если он уже кэширован в dns_table (действителен только в том случае, если возвращается ERR_OK!) |
| `found` | `dns_found_callback` | callback, которая будет вызываться в случае успеха, сбоя или timeout (только если возвращается ERR_INPROGRESS!) |
| `callback_arg` | `@` | argument для передачи в callback |

**Тип результата LMX:** `err_t`.

```c
err_t dns_gethostbyname ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg )
```

**Результат:** код возврата err_t.

**Форма вызова [`dns_gethostbyname`](../net.lm2#L19325):**

```lm2
net\lwip\dns_gethostbyname(input_hostname input_addr input_found input_callback_arg)
```

**Реализация C:** [dns.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1549)

Источник: [dns.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1528) · [dns.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-109) · [Адаптер LMX: net.lm2:19311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19311)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5cff9e259752b40c"></a>
## `dns_gethostbyname_addrtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hostname` | `const: @char` | имя хоста, которое должно быть запрошено |
| `addr` | `@ip_addr_t` | pointer на ip_addr_t, где хранить адрес, если он уже кэширован в dns_table (действителен только в том случае, если возвращается ERR_OK!) |
| `found` | `dns_found_callback` | callback, которая будет вызываться в случае успеха, сбоя или timeout (только если возвращается ERR_INPROGRESS!) |
| `callback_arg` | `@` | argument для передачи в callback |
| `dns_addrtype` | `u8_t` | - LWIP_DNS_ADDRTYPE_IPV4_IPV6: сначала попробуйте разрешить IPv4, попробуйте IPv6, если не удается только IPv4. - LWIP_DNS_ADDRTYPE_IPV6_IPV4: сначала попробуйте разрешить IPv6, попробуйте IPv4, если не удается, только IPv6. - LWIP_DNS_ADDRTYPE_IPV4: попробуйте разрешить только IPv4. - LWIP_DNS_ADDRTYPE_IPV6: попробуйте разрешить только IPv6. |

**Тип результата LMX:** `err_t`.

```c
err_t dns_gethostbyname_addrtype ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg , u8_t dns_addrtype )
```

**Нативный результат:** `err_t`.

**Форма вызова [`dns_gethostbyname_addrtype`](../net.lm2#L19347):**

```lm2
net\lwip\dns_gethostbyname_addrtype(input_hostname input_addr input_found input_callback_arg input_dns_addrtype)
```

**Реализация C:** [dns.c:1570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1570)

Источник: [dns.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-1555) · [dns.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-111) · [Адаптер LMX: net.lm2:19330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4e688b14f5cd2869"></a>
## `dns_getserver`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numdns` | `u8_t` | index сервера DNS |

**Тип результата LMX:** `const: @ip_addr_t`.

```c
const ip_addr_t * dns_getserver ( u8_t numdns )
```

**Результат:** IP адрес индексируемого сервера DNS или "ip_addr_any", если сервер DNS не настроен.

**Форма вызова [`dns_getserver`](../net.lm2#L25473):**

```lm2
net\lwip\dns_getserver(input_numdns)
```

<a id="worked-capi_4e688b14f5cd2869"></a>
**Пример на LMX · `dns_getserver`**

Сохраним адрес, возвращённый `dns_getserver`, и проверим его перед обращением к данным.

```lm2
const: @net\lwip\ip_addr_t: address := net\lwip\dns_getserver(numdns)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [dns.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-381)

Источник: [dns.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-372) · [dns.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:25467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f83a60215cff8134"></a>
## `dns_init`

Инициализируйте преобразователь: настройте плату UDP и настройте сервер по умолчанию (если установлен DNS_SERVER_ADDRESS).

### Аргументы

Без аргументов.

```c
void dns_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`dns_init`](../net.lm2#L23618):**

```lm2
net\lwip\dns_init()
```

**Реализация C:** [dns.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-315)

Источник: [dns.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-310) · [dns.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c76984ec56aba2ed"></a>
## `dns_local_addhost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hostname` | `const: @char` | имя хоста новой записи |
| `addr` | `const: @ip_addr_t` | IP адрес новой записи |

**Тип результата LMX:** `err_t`.

```c
err_t dns_local_addhost ( const char * hostname , const ip_addr_t * addr )
```

**Результат:** ERR_OK в случае успеха или ERR_MEM в случае ошибки memory.

**Форма вызова [`dns_local_addhost`](../net.lm2#L19239):**

```lm2
net\lwip\dns_local_addhost(input_hostname input_addr)
```

**Реализация C:** [dns.c:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-577)

Источник: [dns.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-567) · [dns.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:19231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19231)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d73eb5cd155531fe"></a>
## `dns_local_iterate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iterator_fn` | `dns_found_callback` | function, которая вызывается для каждой записи в локальном списке хостов |
| `iterator_arg` | `@` | Третий argument передан в iterator_fn |

**Тип результата LMX:** `size_t`.

```c
size_t dns_local_iterate ( dns_found_callback iterator_fn , void * iterator_arg )
```

**Результат:** количество записей в локальном списке хостов

**Форма вызова [`dns_local_iterate`](../net.lm2#L19453):**

```lm2
net\lwip\dns_local_iterate(input_iterator_fn input_iterator_arg)
```

**Реализация C:** [dns.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-440)

Источник: [dns.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-431) · [dns.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:19445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19445)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8a623c2847d3d3d0"></a>
## `dns_local_lookup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hostname` | `const: @char` | Имя хоста для поиска в локальном списке хостов |
| `addr` | `@ip_addr_t` | первый адрес IP для имени хоста в локальном списке хостов или IPADDR_NONE, если он не найден. |
| `dns_addrtype` | `u8_t` | - LWIP_DNS_ADDRTYPE_IPV4_IPV6: попробуйте разрешить IPv4 (внимание: здесь нет резервного варианта!) - LWIP_DNS_ADDRTYPE_IPV6_IPV4: попробуйте разрешить IPv6 (внимание: здесь нет резервного варианта!) - LWIP_DNS_ADDRTYPE_IPV4: попробуйте разрешить только IPv4. - LWIP_DNS_ADDRTYPE_IPV6: попробуйте разрешить только IPv6. |

**Тип результата LMX:** `err_t`.

```c
err_t dns_local_lookup ( const char * hostname , ip_addr_t * addr , u8_t dns_addrtype )
```

**Результат:** ERR_OK, если найден, ERR_ARG, если не найден.

**Форма вызова [`dns_local_lookup`](../net.lm2#L19364):**

```lm2
net\lwip\dns_local_lookup(input_hostname input_addr input_dns_addrtype)
```

**Реализация C:** [dns.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-477)

Источник: [dns.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-463) · [dns.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:19352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_61c881fe49451eb9"></a>
## `dns_local_removehost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hostname` | `const: @char` | имя хоста, записи которого должны быть удалены из локального списка хостов |
| `addr` | `const: @ip_addr_t` | адрес, для которого записи должны быть удалены из локального списка хостов |

**Тип результата LMX:** `int`.

```c
int dns_local_removehost ( const char * hostname , const ip_addr_t * addr )
```

**Результат:** количество удаленных записей

**Форма вызова [`dns_local_removehost`](../net.lm2#L19251):**

```lm2
net\lwip\dns_local_removehost(input_hostname input_addr)
```

**Реализация C:** [dns.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-541)

Источник: [dns.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-530) · [dns.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:19243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19243)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c4338fdbe8a7070d"></a>
## `dns_setserver`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `numdns` | `u8_t` | index устанавливаемого сервера DNS должен быть < DNS_MAX_SERVERS |
| `dnsserver` | `const: @ip_addr_t` | IP адрес сервера DNS для установки |

```c
void dns_setserver ( u8_t numdns , const ip_addr_t * dnsserver )
```

**Нативный результат:** `void`.

**Форма вызова [`dns_setserver`](../net.lm2#L23334):**

```lm2
net\lwip\dns_setserver(input_numdns input_dnsserver)
```

**Реализация C:** [dns.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-361)

Источник: [dns.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-353) · [dns.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:23328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23328)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5c79c682a6d16b91"></a>
## `dns_tmr`

Таймер клиента преобразователя DNS обрабатывает повторные попытки и timeout и должен вызываться каждые миллисекунды DNS_TMR_INTERVAL (по умолчанию каждую секунду).

### Аргументы

Без аргументов.

```c
void dns_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`dns_tmr`](../net.lm2#L23625):**

```lm2
net\lwip\dns_tmr()
```

**Реализация C:** [dns.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-395)

Источник: [dns.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=ru#line-390) · [dns.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3e31f01f279eae09"></a>
## `err_to_errno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `err_t` | Код ошибки lwIP для преобразования в errno либо диагностическую строку. † |

**Тип результата LMX:** `int`.

```c
int err_to_errno ( err_t err )
```

**Нативный результат:** `int`.

**Форма вызова [`err_to_errno`](../net.lm2#L18992):**

```lm2
net\lwip\err_to_errno(input_err)
```

Источник: [err.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ferr.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:18987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18987)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_312aaa78ceaf49e7"></a>
## `etharp_acd_announce`

Отправьте packet запроса ARP, объявляющий ipaddr. Используется для отправки сообщений объявлений для обнаружения конфликта адресов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс lwip, на который следует отправить запрос |
| `ipaddr` | `const: @ip4_addr_t` | адрес IP для объявления |

**Тип результата LMX:** `err_t`.

```c
err_t etharp_acd_announce ( struct netif * netif , const ip4_addr_t * ipaddr )
```

**Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

**Форма вызова [`etharp_acd_announce`](../net.lm2#L21042):**

```lm2
net\lwip\etharp_acd_announce(input_netif input_ipaddr)
```

**Реализация C:** [etharp.c:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1243)

Источник: [etharp.c:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1232) · [etharp.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:21032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c351bfc9cf71538d"></a>
## `etharp_acd_probe`

Отправьте packet запроса ARP для проверки ipaddr. Используется для отправки тестовых сообщений для обнаружения конфликта адресов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс lwip, на который следует отправить запрос |
| `ipaddr` | `const: @ip4_addr_t` | адрес IP для проверки |

**Тип результата LMX:** `err_t`.

```c
err_t etharp_acd_probe ( struct netif * netif , const ip4_addr_t * ipaddr )
```

**Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

**Форма вызова [`etharp_acd_probe`](../net.lm2#L21051):**

```lm2
net\lwip\etharp_acd_probe(input_netif input_ipaddr)
```

**Реализация C:** [etharp.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1225)

Источник: [etharp.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1214) · [etharp.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:21032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8f2d4eb2ab8a59ca"></a>
## `etharp_add_static_entry`

Добавьте новую статическую запись в таблицу ARP. Если запись для указанного адреса IP существует, эта запись перезаписывается. Если packet поставлены в очередь по указанному адресу IP, они отправляются.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipaddr` | `const: @ip4_addr_t` | IP адрес для новой статической записи |
| `ethaddr` | `@struct_eth_addr` | сетевой адрес для новой статической записи |

**Тип результата LMX:** `err_t`.

```c
err_t etharp_add_static_entry ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr )
```

**Результат:** См. return value etharp_add_static_entry.

**Форма вызова [`etharp_add_static_entry`](../net.lm2#L20026):**

```lm2
net\lwip\etharp_add_static_entry(input_ipaddr input_ethaddr)
```

**Реализация C:** [etharp.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-504)

Источник: [etharp.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-495) · [etharp.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:20016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20016)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0ef08da96bd50972"></a>
## `etharp_cleanup_netif`

Для сетевых интерфейсов Ethernet мы можем захотеть отправить "gratuitous ARP"; это packet ARP, отправленный узлом для того, чтобы заставить другие узлы спонтанно обновить запись в своем cache ARP. Из RFC 3220 "IP Mobility Support for IPv4"  раздела 4.6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | указывает на сетевой интерфейс |

```c
void etharp_cleanup_netif ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`etharp_cleanup_netif`](../net.lm2#L24384):**

```lm2
net\lwip\etharp_cleanup_netif(input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Удалите все записи таблицы ARP указанного netif.

</details>

**Реализация C:** [etharp.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-560)

Источник: [etharp.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-554) · [etharp.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317) · [etharp.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-89) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c3f08dbfcdbfa5b9"></a>
## `etharp_find_addr`

Находит (стабильную) пару адресов Ethernet/IP из таблицы ARP, используя интерфейс и index адреса IP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | указывает на index интерфейса |
| `ipaddr` | `const: @ip4_addr_t` | указывает на index адреса (сетевой порядок) IP |
| `eth_ret` | `@@struct_eth_addr` | указывает на возврат pointer |
| `ip_ret` | `const: @@ip4_addr_t` | указывает на возврат pointer |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t etharp_find_addr ( struct netif * netif , const ip4_addr_t * ipaddr , struct eth_addr * * eth_ret , const ip4_addr_t * * ip_ret )
```

**Результат:** index таблицы, если найден, -1 в противном случае

**Форма вызова [`etharp_find_addr`](../net.lm2#L21171):**

```lm2
net\lwip\etharp_find_addr(input_netif input_ipaddr input_eth_ret input_ip_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

обратите внимание: address в таблице ARP указаны в сетевом порядке!

</details>

**Реализация C:** [etharp.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-584)

Источник: [etharp.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-572) · [etharp.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:21158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21158)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_40aea94f9effbf16"></a>
## `etharp_get_entry`

Возможность перебора стабильных записей таблицы ARP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `size_t` | номер записи от 0 до ARP_TABLE_SIZE |
| `ipaddr` | `@@ip4_addr_t` | return value: адрес IP |
| `netif` | `@@struct_netif` | return value: указывает на интерфейс |
| `eth_ret` | `@@struct_eth_addr` | return value: адрес ETH |

**Тип результата LMX:** `int`.

```c
int etharp_get_entry ( size_t i , ip4_addr_t * * ipaddr , struct netif * * netif , struct eth_addr * * eth_ret )
```

**Результат:** 1 для действительного index, 0 в противном случае.

**Форма вызова [`etharp_get_entry`](../net.lm2#L23150):**

```lm2
net\lwip\etharp_get_entry(input_i input_ipaddr input_netif input_eth_ret)
```

**Реализация C:** [etharp.c:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-613)

Источник: [etharp.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-603) · [etharp.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:23137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4e88d873d0be72e8"></a>
## `etharp_input`

Отвечает на запросы ARP к нам. После того как ARP ответит нам, добавьте запись в cache для отправки packet IP, находящихся в очереди. Обновляет cache с помощью отслеживаемых пар адресов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet ARP, пришедший на netif. Освобождается этой function. |
| `netif` | `@struct_netif` | Сетевой интерфейс lwIP, на который прибыл packet pbuf ARP. |

```c
void etharp_input ( struct pbuf * p , struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`etharp_input`](../net.lm2#L22040):**

```lm2
net\lwip\etharp_input(input_p input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Должен вызываться для входящих packet ARP. Эта function освобождает pbuf в argument.

см.: pbuf_free()

</details>

**Реализация C:** [etharp.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-642)

Источник: [etharp.c:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-629) · [etharp.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:22032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9899343a133ddb9c"></a>
## `etharp_output`

Определите и заполните заголовок адреса Ethernet для исходящего packet IP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Сетевой интерфейс lwIP, на который будет отправлен packet IP. |
| `q` | `@struct_pbuf` | Pbuf(ы), содержащие packet IP для отправки. |
| `ipaddr` | `const: @ip4_addr_t` | IP адрес назначения packet. |

**Тип результата LMX:** `err_t`.

```c
err_t etharp_output ( struct netif * netif , struct pbuf * q , const ip4_addr_t * ipaddr )
```

**Результат:** - ERR_RTE Нет маршрута к месту назначения (нет шлюза к внешним сетям) или type возвращаемого значения etharp_query() или ethernet_output().

**Форма вызова [`etharp_output`](../net.lm2#L21409):**

```lm2
net\lwip\etharp_output(input_netif input_q input_ipaddr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для многоадресной и широковещательной рассылки IP выбираются соответствующие address Ethernet, и packet передается по каналу.

Для одноадресных address packet передается в etharp_query(). В случае, если address IP находится за пределами локальной сети, используется address IP шлюза.

</details>

**Реализация C:** [etharp.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-792)

Источник: [etharp.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-773) · [etharp.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:21397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_cc883c437a424632"></a>
## `etharp_query`

Отправьте запрос ARP для данного адреса IP и/или поставьте packet в queue.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Сетевой интерфейс lwIP, на котором необходимо запрашивать ipaddr. |
| `ipaddr` | `const: @ip4_addr_t` | Адрес IP, который необходимо разрешить. |
| `q` | `@struct_pbuf` | Если это не NULL, pbuf должен быть доставлен по адресу IP. q не освобождается этой function. |

**Тип результата LMX:** `err_t`.

```c
err_t etharp_query ( struct netif * netif , const ip4_addr_t * ipaddr , struct pbuf * q )
```

**Результат:** - ERR_BUF Не удалось освободить место для заголовка Ethernet.
- ERR_MEM Аппаратный адрес неизвестен, и больше нет доступных записей ARP для запроса адреса или постановки packet в queue.
- ERR_MEM Не удалось поставить packet в queue из-за нехватки memory.
- ERR_RTE Нет маршрута до пункта назначения (нет шлюза во внешние сети).
- ERR_ARG Указан неодноадресный адрес, он не появится в cache ARP.

**Форма вызова [`etharp_query`](../net.lm2#L21191):**

```lm2
net\lwip\etharp_query(input_netif input_ipaddr input_q)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если адрес IP еще не был в cache, добавляется ожидающая запись в cache ARP и для данного адреса отправляется запрос ARP. packet ставится в очередь на этой записи.

Если адрес IP уже находился в cache, для данного адреса отправляется новый запрос ARP. packet ставится в очередь на этой записи.

Если адрес IP уже был стабилен в cache и передан packet, он отправляется напрямую, а запрос ARP не отправляется.

Если адрес IP уже стабилен в cache и packet не передан, отправляется запрос ARP.

примечание: q должен быть только packet ONE, а не queue packet!

</details>

**Реализация C:** [etharp.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-934)

Источник: [etharp.c:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-900) · [etharp.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:21176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e50fe97fdd682966"></a>
## `etharp_remove_static_entry`

Удалите статическую запись из таблицы ARP, добавленную ранее с помощью вызова etharp_add_static_entry.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipaddr` | `const: @ip4_addr_t` | IP адрес статической записи, которую нужно удалить. |

**Тип результата LMX:** `err_t`.

```c
err_t etharp_remove_static_entry ( const ip4_addr_t * ipaddr )
```

**Результат:** ERR_OK: запись удалена ERR_MEM: запись не найдена ERR_ARG: запись была не статической, а динамической

**Форма вызова [`etharp_remove_static_entry`](../net.lm2#L23898):**

```lm2
net\lwip\etharp_remove_static_entry(input_ipaddr)
```

**Реализация C:** [etharp.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-530)

Источник: [etharp.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-521) · [etharp.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:23891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23891)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_70f8b298ed8e449f"></a>
## `etharp_request`

Отправьте packet запроса ARP с запросом ipaddr.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс lwip, на который следует отправить запрос |
| `ipaddr` | `const: @ip4_addr_t` | адрес IP, по которому можно запросить |

**Тип результата LMX:** `err_t`.

```c
err_t etharp_request ( struct netif * netif , const ip4_addr_t * ipaddr )
```

**Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

**Форма вызова [`etharp_request`](../net.lm2#L21060):**

```lm2
net\lwip\etharp_request(input_netif input_ipaddr)
```

**Реализация C:** [etharp.c:1207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1207)

Источник: [etharp.c:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-1197) · [etharp.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:21032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4f239176f94d27ee"></a>
## `etharp_tmr`

Очищает просроченные записи в таблице ARP.

### Аргументы

Без аргументов.

```c
void etharp_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`etharp_tmr`](../net.lm2#L23631):**

```lm2
net\lwip\etharp_tmr()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эту function следует вызывать каждые миллисекунды ARP_TMR_INTERVAL (секунды 1), чтобы истечь записи в таблице ARP.

</details>

**Реализация C:** [etharp.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-198)

Источник: [etharp.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=ru#line-191) · [etharp.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_29bf98ae91968c32"></a>
## `ethip6_output`

Определите и заполните заголовок адреса Ethernet для исходящего packet IPv6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Сетевой интерфейс lwIP, на который будет отправлен packet IP. |
| `q` | `@struct_pbuf` | Pbuf(ы), содержащие packet IP для отправки. |
| `ip6addr` | `const: @ip6_addr_t` | IP адрес назначения packet. |

**Тип результата LMX:** `err_t`.

```c
err_t ethip6_output ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr )
```

**Результат:** - ERR_OK или return value `nd6_get_next_hop_addr_or_queue`.

**Форма вызова [`ethip6_output`](../net.lm2#L21425):**

```lm2
net\lwip\ethip6_output(input_netif input_q input_ip6addr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для многоадресной рассылки IPv6 выбираются соответствующие address Ethernet, и packet передается по каналу.

Для одноадресных address спросите модуль ND6, что делать. Это либо позволит нам отправить packet сразу, либо поставить его в queue на потом, если не произойдет ошибка.

произвольные address

</details>

**Реализация C:** [ethip6.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fethip6.c&lang=ru#line-79)

Источник: [ethip6.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fethip6.c&lang=ru#line-59) · [ethip6.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fethip6.h&lang=ru#line-60) · [Адаптер LMX: net.lm2:21414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21414)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8008d92d81012e1e"></a>
## `fcntl`

Это помогает анализаторам кода/завершению кода, поскольку у него отсутствуют function COMPAT, как определено

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, флаги которого запрашиваются или изменяются. † |
| `cmd` | `int` | Операция управления дескриптором, например запрос либо изменение неблокирующего режима. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int fcntl ( int s , int cmd , ... )
```

**Нативный результат:** `int`.

**Форма вызова `fcntl`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sockets.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-552) · [Описание LMX: control_extra_lwip.lmx:555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-555) · [sockets.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-588) · [Описание LMX: control_extra_lwip.lmx:555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-555) · [sockets.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-552) · [Описание LMX: control_extra_lwip.lmx:555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-555)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e0f7e133891d07de"></a>
## `icmp6_dest_unreach`

Отправьте packet icmpv6 «пункт назначения недоступен».

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | входной packet, для которого должен быть отправлен 'unreachable', p->payload, указывающая на заголовок IPv6 |
| `c` | `enum_icmp6_dur_code` | Код ICMPv6 для недостижимого type |

```c
void icmp6_dest_unreach ( struct pbuf * p , enum icmp6_dur_code c )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp6_dest_unreach`](../net.lm2#L21581):**

```lm2
net\lwip\icmp6_dest_unreach(input_p input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

</details>

**Реализация C:** [icmp6.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-220)

Источник: [icmp6.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-209) · [icmp6.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-57) · [Адаптер LMX: net.lm2:21573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21573)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1dbae10803df6da4"></a>
## `icmp6_input`

Обработать входное сообщение ICMPv6. Вызывается ip6_input.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet mld, p->payload, указывающая на заголовок icmpv6 |
| `inp` | `@struct_netif` | нетиф, на котором был получен этот packet |

```c
void icmp6_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp6_input`](../net.lm2#L22000):**

```lm2
net\lwip\icmp6_input(input_p input_inp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Будет генерировать ответ на эхо-запросы. Остальные сообщения перенаправляются на nd6_input или mld6_input.

</details>

**Реализация C:** [icmp6.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-83)

Источник: [icmp6.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-73) · [icmp6.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-56) · [Адаптер LMX: net.lm2:21993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6acc2670d11c5589"></a>
## `icmp6_packet_too_big`

Отправьте packet icmpv6 «слишком большой».

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | входной packet, для которого должен быть отправлен «слишком большой packet», p->payload, указывающая на заголовок IPv6 |
| `mtu` | `u32_t` | максимальное значение mtu, которое мы можем принять |

```c
void icmp6_packet_too_big ( struct pbuf * p , u32_t mtu )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp6_packet_too_big`](../net.lm2#L22253):**

```lm2
net\lwip\icmp6_packet_too_big(input_p input_mtu)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

</details>

**Реализация C:** [icmp6.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-236)

Источник: [icmp6.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-225) · [icmp6.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-58) · [Адаптер LMX: net.lm2:22245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22245)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_96278acbbd4cf6d3"></a>
## `icmp6_param_problem`

Отправьте packet icmpv6 «проблема с parameter».

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | входной packet, для которого должна быть отправлена «проблема с параметрами», p->payload, указывающая на заголовок IP |
| `c` | `enum_icmp6_pp_code` | Код ICMPv6 для type проблемы с параметрами |
| `pointer` | `const: @` | pointer на byte, в котором находится parameter |

```c
void icmp6_param_problem ( struct pbuf * p , enum icmp6_pp_code c , const void * pointer )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp6_param_problem`](../net.lm2#L21596):**

```lm2
net\lwip\icmp6_param_problem(input_p input_c input_pointer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны, а вычисленное offset будет неправильным (рассчитано по ip6_current_header()).

</details>

**Реализация C:** [icmp6.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-292)

Источник: [icmp6.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-279) · [icmp6.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:21586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21586)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4cae3309a27a2b12"></a>
## `icmp6_time_exceeded`

Отправьте packet icmpv6 «время превышено».

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | входной packet, для которого должно быть отправлено «превышение времени», p->payload, указывающая на заголовок IPv6 |
| `c` | `enum_icmp6_te_code` | Код ICMPv6 для type превышения времени |

```c
void icmp6_time_exceeded ( struct pbuf * p , enum icmp6_te_code c )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp6_time_exceeded`](../net.lm2#L21609):**

```lm2
net\lwip\icmp6_time_exceeded(input_p input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

</details>

**Реализация C:** [icmp6.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-252)

Источник: [icmp6.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-241) · [icmp6.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-59) · [Адаптер LMX: net.lm2:21601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21601)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_76bca386e9de63b9"></a>
## `icmp6_time_exceeded_with_addrs`

Отправьте packet icmpv6 «превышено время» с явными address источника и назначения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | входной packet, для которого должно быть отправлено «превышение времени», p->payload, указывающая на заголовок IPv6 |
| `c` | `enum_icmp6_te_code` | Код ICMPv6 для type превышения времени |
| `src_addr` | `const: @ip6_addr_t` | исходный адрес исходного packet с информацией о зоне |
| `dest_addr` | `const: @ip6_addr_t` | адрес назначения исходного packet с информацией о зоне |

```c
void icmp6_time_exceeded_with_addrs ( struct pbuf * p , enum icmp6_te_code c , const ip6_addr_t * src_addr , const ip6_addr_t * dest_addr )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp6_time_exceeded_with_addrs`](../net.lm2#L21626):**

```lm2
net\lwip\icmp6_time_exceeded_with_addrs(input_p input_c input_src_addr input_dest_addr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эту function можно использовать для отправки ответа через некоторое время после получения packet, для которого предназначен этот ответ. Предоставленные address источника и назначения используются в первую очередь для сохранения информации об их зоне.

</details>

**Реализация C:** [icmp6.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-273)

Источник: [icmp6.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=ru#line-257) · [icmp6.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=ru#line-60) · [Адаптер LMX: net.lm2:21614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21614)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_69f73d57ce8bb236"></a>
## `icmp_dest_unreach`

Отправьте packet icmp «пункт назначения недоступен», вызываемый из ip_input(), если протокол транспортного уровня неизвестен, и из udp_input(), если локальный порт не привязан.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | входной packet, для которого должен быть отправлен 'unreachable', p->payload, указывающая на заголовок IP |
| `t` | `enum_icmp_dur_type` | type packet 'unreachable' |

```c
void icmp_dest_unreach ( struct pbuf * p , enum icmp_dur_type t )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp_dest_unreach`](../net.lm2#L21640):**

```lm2
net\lwip\icmp_dest_unreach(input_p input_t)
```

**Реализация C:** [icmp.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-309)

Источник: [icmp.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-299) · [icmp.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:21631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21631)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c30869c7733ea0ba"></a>
## `icmp_input`

Обрабатывает входные packet ICMP, вызываемые из ip_input().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet эхо-запроса icmp, p->payload, указывающая на заголовок icmp |
| `inp` | `@struct_netif` | нетиф, на котором был получен этот packet |

```c
void icmp_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp_input`](../net.lm2#L22007):**

```lm2
net\lwip\icmp_input(input_p input_inp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В настоящее время обрабатывает только эхо-запросы icmp и отправляет эхо-ответ.

</details>

**Реализация C:** [icmp.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-80)

Источник: [icmp.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-70) · [icmp.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:21993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_266640a1ab188ae2"></a>
## `icmp_time_exceeded`

Отправьте packet «превышено время», вызываемый из ip_forward(), если TTL равен 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | входной packet, для которого должно быть отправлено «превышение времени», p->payload, указывающая на заголовок IP |
| `t` | `enum_icmp_te_type` | type packet «превышено время» |

```c
void icmp_time_exceeded ( struct pbuf * p , enum icmp_te_type t )
```

**Нативный результат:** `void`.

**Форма вызова [`icmp_time_exceeded`](../net.lm2#L21653):**

```lm2
net\lwip\icmp_time_exceeded(input_p input_t)
```

**Реализация C:** [icmp.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-324)

Источник: [icmp.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=ru#line-316) · [icmp.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:21645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21645)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_28edd3dfacc9e0c6"></a>
## `igmp_init`

Прототипы

### Аргументы

Без аргументов.

```c
void igmp_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`igmp_init`](../net.lm2#L23637):**

```lm2
net\lwip\igmp_init()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализируйте модуль IGMP.

</details>

**Реализация C:** [igmp.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-114)

Источник: [igmp.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-110) · [igmp.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-89) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [igmp.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b2ae3fa1da364186"></a>
## `igmp_input`

Вызывается из ip_input(), если получен новый packet IGMP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | получен packet igmp, p->payload указывает на заголовок igmp |
| `inp` | `@struct_netif` | сетевой интерфейс, на котором был получен packet |
| `dest` | `const: @ip4_addr_t` | IP-адрес назначения packet igmp |

```c
void igmp_input ( struct pbuf * p , struct netif * inp , const ip4_addr_t * dest )
```

**Нативный результат:** `void`.

**Форма вызова [`igmp_input`](../net.lm2#L22068):**

```lm2
net\lwip\igmp_input(input_p input_inp input_dest)
```

**Реализация C:** [igmp.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-323)

Источник: [igmp.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-315) · [igmp.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:22059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22059)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_68f997ba96dc24b0"></a>
## `igmp_joingroup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ifaddr` | `const: @ip4_addr_t` | IP-адрес сетевого интерфейса, который должен присоединиться к новой группе |
| `groupaddr` | `const: @ip4_addr_t` | IP-адрес группы, к которой присоединиться |

**Тип результата LMX:** `err_t`.

```c
err_t igmp_joingroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена к сети, err_t в противном случае.

**Форма вызова [`igmp_joingroup`](../net.lm2#L23880):**

```lm2
net\lwip\igmp_joingroup(input_ifaddr input_groupaddr)
```

**Реализация C:** [igmp.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-449)

Источник: [igmp.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-440) · [igmp.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:23872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23872)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_063946f401726412"></a>
## `igmp_joingroup_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, который должен присоединиться к новой группе |
| `groupaddr` | `const: @ip4_addr_t` | IP-адрес группы, к которой присоединиться |

**Тип результата LMX:** `err_t`.

```c
err_t igmp_joingroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена по сети, err_t в противном случае.

**Форма вызова [`igmp_joingroup_netif`](../net.lm2#L21011):**

```lm2
net\lwip\igmp_joingroup_netif(input_netif input_groupaddr)
```

**Реализация C:** [igmp.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-485)

Источник: [igmp.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-476) · [igmp.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:21003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21003)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1c5b0b76a00cc19a"></a>
## `igmp_leavegroup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ifaddr` | `const: @ip4_addr_t` | ip адрес сетевого интерфейса, который должен выйти из группы |
| `groupaddr` | `const: @ip4_addr_t` | ip адрес группы, которую оставить |

**Тип результата LMX:** `err_t`.

```c
err_t igmp_leavegroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в сети, err_t в противном случае.

**Форма вызова [`igmp_leavegroup`](../net.lm2#L23887):**

```lm2
net\lwip\igmp_leavegroup(input_ifaddr input_groupaddr)
```

**Реализация C:** [igmp.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-546)

Источник: [igmp.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-537) · [igmp.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:23872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23872)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8ad03bc7770b955a"></a>
## `igmp_leavegroup_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, который должен выйти из группы |
| `groupaddr` | `const: @ip4_addr_t` | ip адрес группы, которую оставить |

**Тип результата LMX:** `err_t`.

```c
err_t igmp_leavegroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в нетифе, err_t в противном случае.

**Форма вызова [`igmp_leavegroup_netif`](../net.lm2#L21018):**

```lm2
net\lwip\igmp_leavegroup_netif(input_netif input_groupaddr)
```

**Реализация C:** [igmp.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-581)

Источник: [igmp.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-572) · [igmp.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:21003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21003)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_54f1c6edf2a1cf79"></a>
## `igmp_lookfor_group`

Найдите группу в списке групп igmp netif.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ifp` | `@struct_netif` | сетевой интерфейс, который нужно искать |
| `addr` | `const: @ip4_addr_t` | IP-адрес группы для поиска |

**Тип результата LMX:** `@struct_igmp_group`.

```c
struct igmp_group * igmp_lookfor_group ( struct netif * ifp , const ip4_addr_t * addr )
```

**Результат:** структура igmp_group*, если группа найдена, NULL, если группа не найдена.

**Форма вызова [`igmp_lookfor_group`](../net.lm2#L20987):**

```lm2
net\lwip\igmp_lookfor_group(input_ifp input_addr)
```

<a id="worked-capi_54f1c6edf2a1cf79"></a>
**Пример на LMX · `igmp_lookfor_group`**

Сохраним адрес, возвращённый `igmp_lookfor_group`, и проверим его перед обращением к данным.

```lm2
@net\lwip\struct_igmp_group: address := net\lwip\igmp_lookfor_group(ifp addr)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [igmp.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-218)

Источник: [igmp.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-209) · [igmp.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:20978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20978)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_089bfc5f1e0f49b2"></a>
## `igmp_report_groups`

Сообщить о членстве в IGMP для этого интерфейса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором сообщается о членстве в IGMP |

```c
void igmp_report_groups ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`igmp_report_groups`](../net.lm2#L24390):**

```lm2
net\lwip\igmp_report_groups(input_netif)
```

**Реализация C:** [igmp.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-192)

Источник: [igmp.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-186) · [igmp.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_bc87f0e253f3b8aa"></a>
## `igmp_start`

Запустить обработку IGMP на интерфейсе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором запускается обработка IGMP |

**Тип результата LMX:** `err_t`.

```c
err_t igmp_start ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`igmp_start`](../net.lm2#L24290):**

```lm2
net\lwip\igmp_start(input_netif)
```

**Реализация C:** [igmp.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-128)

Источник: [igmp.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-122) · [igmp.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f602e99b05a8741b"></a>
## `igmp_stop`

Остановить обработку IGMP на интерфейсе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором останавливается обработка IGMP |

**Тип результата LMX:** `err_t`.

```c
err_t igmp_stop ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`igmp_stop`](../net.lm2#L24296):**

```lm2
net\lwip\igmp_stop(input_netif)
```

**Реализация C:** [igmp.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-160)

Источник: [igmp.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-154) · [igmp.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d92ef356058a4a25"></a>
## `igmp_tmr`

function таймера igmp (как для NO_SYS=1 , так и для =0) должна вызываться каждые миллисекунды IGMP_TMR_INTERVAL (по умолчанию 100 мс).

### Аргументы

Без аргументов.

```c
void igmp_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`igmp_tmr`](../net.lm2#L23644):**

```lm2
net\lwip\igmp_tmr()
```

**Реализация C:** [igmp.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-641)

Источник: [igmp.c:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Figmp.c&lang=ru#line-636) · [igmp.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Figmp.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_222715dbd9a83724"></a>
## `inet_chksum`

inet_chksum:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dataptr` | `const: @` | начало buffer для расчета контрольной суммы (alignment не требуется) |
| `len` | `u16_t` | длина buffer для вычисления контрольной суммы |

**Тип результата LMX:** `u16_t`.

```c
u16_t inet_chksum ( const void * dataptr , u16_t len )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`inet_chksum`](../net.lm2#L19440):**

```lm2
net\lwip\inet_chksum(input_dataptr input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет контрольную сумму Интернета по участку memory. Используется в основном для IP и ICMP.

</details>

**Реализация C:** [inet_chksum.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-555)

Источник: [inet_chksum.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-544) · [inet_chksum.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:19431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19431)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4b69b2d2b7f21107"></a>
## `inet_chksum_pbuf`

Вычислить контрольную сумму по цепочке pbufs (без псевдозаголовка, очень похоже на inet_chksum, используются только pbufs).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | цепочка pbuf, над которой должна быть рассчитана контрольная сумма |

**Тип результата LMX:** `u16_t`.

```c
u16_t inet_chksum_pbuf ( struct pbuf * p )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`inet_chksum_pbuf`](../net.lm2#L24534):**

```lm2
net\lwip\inet_chksum_pbuf(input_p)
```

**Реализация C:** [inet_chksum.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-568)

Источник: [inet_chksum.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-560) · [inet_chksum.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:24527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24527)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6821539add3ce2d7"></a>
## `inet_chksum_pseudo`

inet_chksum_pseudo:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `src` | `const: @ip4_addr_t` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t inet_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip4_addr_t * src , const ip4_addr_t * dest )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`inet_chksum_pseudo`](../net.lm2#L22273):**

```lm2
net\lwip\inet_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
Ожидается, что address IP будут располагаться в сетевом byte order.

</details>

**Реализация C:** [inet_chksum.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-310)

Источник: [inet_chksum.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-297) · [inet_chksum.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:22258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9ad56bd0a17e1c4e"></a>
## `inet_chksum_pseudo_partial`

inet_chksum_pseudo_partial:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `chksum_len` | `u16_t` | Число байтов полезных данных, включённых в частичную транспортную контрольную сумму. † |
| `src` | `const: @ip4_addr_t` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t inet_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip4_addr_t * src , const ip4_addr_t * dest )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`inet_chksum_pseudo_partial`](../net.lm2#L22336):**

```lm2
net\lwip\inet_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
Ожидается, что address IP будут располагаться в сетевом byte order.

</details>

**Реализация C:** [inet_chksum.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-456)

Источник: [inet_chksum.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-443) · [inet_chksum.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:22319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22319) · [inet_chksum.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b3727d2e819510fd"></a>
## `ip4_addr_isbroadcast_u32`

Определите, является ли адрес широковещательным адресом на сетевом интерфейсе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `u32_t` | адрес для проверки |
| `netif` | `const: @struct_netif` | сетевой интерфейс, по которому проверяется адрес |

**Тип результата LMX:** `u8_t`.

```c
u8_t ip4_addr_isbroadcast_u32 ( u32_t addr , const struct netif * netif )
```

**Результат:** возвращает ненулевое значение, если адрес является широковещательным адресом

**Форма вызова [`ip4_addr_isbroadcast_u32`](../net.lm2#L23234):**

```lm2
net\lwip\ip4_addr_isbroadcast_u32(input_addr input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в ip4_addr_eq.

</details>

**Реализация C:** [ip4_addr.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-58)

Источник: [ip4_addr.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-50) · [ip4_addr.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:23225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23225) · [ip4_addr.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-160) · [Адаптер LMX: net.lm2:23225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d07e10ad3700a329"></a>
## `ip4_addr_netmask_valid`

Проверяет, действительна ли сетевая маска (начиная с единиц, затем только с нулей)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netmask` | `u32_t` | проверяемая сетевая маска IPv4 (в порядке сетевых byte!) |

**Тип результата LMX:** `u8_t`.

```c
u8_t ip4_addr_netmask_valid ( u32_t netmask )
```

**Результат:** 1, если сетевая маска действительна, 0, если нет.

**Форма вызова [`ip4_addr_netmask_valid`](../net.lm2#L25403):**

```lm2
net\lwip\ip4_addr_netmask_valid(input_netmask)
```

**Реализация C:** [ip4_addr.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-93)

Источник: [ip4_addr.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-87) · [ip4_addr.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-163) · [Адаптер LMX: net.lm2:25396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_db738985f2d4f373"></a>
## `ip4_debug_print`

Распечатайте заголовок IP с помощью LWIP_DEBUGF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet IP, p->payload, указывающая на заголовок IP |

```c
void ip4_debug_print ( struct pbuf * p )
```

**Нативный результат:** `void`.

**Форма вызова [`ip4_debug_print`](../net.lm2#L24554):**

```lm2
net\lwip\ip4_debug_print(input_p)
```

**Реализация C:** [ip4.c:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1137)

Источник: [ip4.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1133) · [ip4.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-98) · [Адаптер LMX: net.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e46bbe349bd69fea"></a>
## `ip4_frag`

Фрагментируйте датаграмму IP, если она слишком велика для netif.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | ip-packet для отправки |
| `netif` | `@struct_netif` | нетиф, на который отправить |
| `dest` | `const: @ip4_addr_t` | IP-адрес назначения, на который отправить |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_frag ( struct pbuf * p , struct netif * netif , const ip4_addr_t * dest )
```

**Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

**Форма вызова [`ip4_frag`](../net.lm2#L22083):**

```lm2
net\lwip\ip4_frag(input_p input_netif input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Разрежьте datagram на куски размером MTU и отправьте их по порядку, указав PBUF_REFs в p.

</details>

**Реализация C:** [ip4_frag.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-742)

Источник: [ip4_frag.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-729) · [ip4_frag.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:22072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22072)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_be0731e205be0833"></a>
## `ip4_input`

Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IP. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере, превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip_forward). Контрольная сумма IP всегда проверяется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | полученный packet IP (p->payload указывает на заголовок IP) |
| `inp` | `@struct_netif` | нетиф, на котором был получен этот packet |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_input ( struct pbuf * p , struct netif * inp )
```

**Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

**Форма вызова [`ip4_input`](../net.lm2#L21960):**

```lm2
net\lwip\ip4_input(input_p input_inp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Наконец, packet отправляется function ввода протокола верхнего уровня.

</details>

**Реализация C:** [ip4.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-460)

Источник: [ip4.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-445) · [ip4.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:21948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c38e663f33522f55"></a>
## `ip4_output`

Простой интерфейс к ip_output_if. Он находит исходящий сетевой интерфейс и вызывает ip_output_if для выполнения фактической работы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IP, а p->payload указывает на этот заголовок IP) |
| `src` | `const: @ip4_addr_t` | адрес источника IP для отправки (если src == IP4_ADDR_ANY, в качестве адреса источника используется адрес IP netif, используемый для отправки) |
| `dest` | `const: @ip4_addr_t` | адрес назначения IP для отправки packet |
| `ttl` | `u8_t` | значение TTL, которое необходимо установить в заголовке IP. |
| `tos` | `u8_t` | значение TOS, которое необходимо установить в заголовке IP. |
| `proto` | `u8_t` | PROTOCOL должен быть установлен в заголовке IP. |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_output ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto )
```

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова [`ip4_output`](../net.lm2#L21801):**

```lm2
net\lwip\ip4_output(input_p input_src input_dest input_ttl input_tos input_proto)
```

**Реализация C:** [ip4.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1072)

Источник: [ip4.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1054) · [ip4.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:21781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21781)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_317a2ab6699536d7"></a>
## `ip4_output_hinted`

Подобен ip_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip_output_if.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IP, а p->payload указывает на этот заголовок IP) |
| `src` | `const: @ip4_addr_t` | адрес источника IP для отправки (если src == IP4_ADDR_ANY, в качестве адреса источника используется адрес IP netif, используемый для отправки) |
| `dest` | `const: @ip4_addr_t` | адрес назначения IP для отправки packet |
| `ttl` | `u8_t` | значение TTL, которое необходимо установить в заголовке IP. |
| `tos` | `u8_t` | значение TOS, которое необходимо установить в заголовке IP. |
| `proto` | `u8_t` | PROTOCOL должен быть установлен в заголовке IP. |
| `netif_hint` | `@struct_netif_hint` | pointer подсказки вывода netif установлен в netif->hint перед вызовом ip_output_if() |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_output_hinted ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif_hint * netif_hint )
```

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова [`ip4_output_hinted`](../net.lm2#L21776):**

```lm2
net\lwip\ip4_output_hinted(input_p input_src input_dest input_ttl input_tos input_proto input_netif_hint)
```

**Реализация C:** [ip4.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1109)

Источник: [ip4.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-1090) · [ip4.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:21754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21754)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8551d02f3f812191"></a>
## `ip4_output_if`

Отправляет packet IP на сетевой интерфейс. Эта function создает заголовок IP и вычисляет контрольную сумму заголовка IP. Если исходный адрес IP равен NULL, то в качестве исходного адреса заполняется адрес IP исходящего сетевого интерфейса. Если адресом назначения IP является LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IP, и p->payload указывает на него вместо данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IP, а p->payload указывает на этот заголовок IP) |
| `src` | `const: @ip4_addr_t` | адрес источника IP для отправки (если src == IP4_ADDR_ANY, в качестве адреса источника используется адрес IP netif, используемый для отправки) |
| `dest` | `const: @ip4_addr_t` | адрес назначения IP для отправки packet |
| `ttl` | `u8_t` | значение TTL, которое необходимо установить в заголовке IP. |
| `tos` | `u8_t` | значение TOS, которое необходимо установить в заголовке IP. |
| `proto` | `u8_t` | PROTOCOL должен быть установлен в заголовке IP. |
| `netif` | `@struct_netif` | netif, на который отправить этот packet |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_output_if ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )
```

**Результат:** ERR_OK, если packet был отправлен OK
ERR_BUF if p недостаточно места для IP/LINK headers возвращает ошибки, возвращаемые netif->output

**Форма вызова [`ip4_output_if`](../net.lm2#L21696):**

```lm2
net\lwip\ip4_output_if(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: ip_id: RFC791  «некоторые хосты могут просто использовать уникальные идентификаторы независимо от места назначения»

</details>

**Реализация C:** [ip4.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-821)

Источник: [ip4.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-795) · [ip4.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:21671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21671)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5d266a91bb1b358f"></a>
## `ip4_output_if_opt`

То же, что ip_output_if(), но с возможностью включения опций IP:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `src` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dest` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `ttl` | `u8_t` | Предел числа переходов IPv4 time-to-live, записываемый в исходящий пакет. † |
| `tos` | `u8_t` | Байт типа обслуживания или класса трафика IPv4 для исходящего пакета. † |
| `proto` | `u8_t` | Номер протокола IPv4, определяющий вложенные транспортные данные. † |
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `ip_options` | `@` | Байты параметров заголовка IPv4 для включения в пакет. † |
| `optlen` | `u16_t` | Длина параметров IPv4 в байтах. † |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_output_if_opt ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )
```

**Нативный результат:** `err_t`.

**Форма вызова [`ip4_output_if_opt`](../net.lm2#L21735):**

```lm2
net\lwip\ip4_output_if_opt(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

@ param ip_options pointer на параметры IP, скопированный в заголовок IP @ param optlen длина ip_options

</details>

**Реализация C:** [ip4.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-836)

Источник: [ip4.c:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-829) · [ip4.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:21713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21713) · [ip4.c:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-829)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_000111d1f01c4315"></a>
## `ip4_output_if_opt_src`

То же, что и ip_output_if_opt(), но адрес 'src' не заменяется адресом netif, если это 'any'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `src` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dest` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `ttl` | `u8_t` | Предел числа переходов IPv4 time-to-live, записываемый в исходящий пакет. † |
| `tos` | `u8_t` | Байт типа обслуживания или класса трафика IPv4 для исходящего пакета. † |
| `proto` | `u8_t` | Номер протокола IPv4, определяющий вложенные транспортные данные. † |
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `ip_options` | `@` | Байты параметров заголовка IPv4 для включения в пакет. † |
| `optlen` | `u16_t` | Длина параметров IPv4 в байтах. † |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_output_if_opt_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )
```

**Нативный результат:** `err_t`.

**Форма вызова [`ip4_output_if_opt_src`](../net.lm2#L21749):**

```lm2
net\lwip\ip4_output_if_opt_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
```

**Реализация C:** [ip4.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-874)

Источник: [ip4.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-869) · [ip4.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-86) · [Адаптер LMX: net.lm2:21713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21713) · [ip4.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-869)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_390703fed9889b96"></a>
## `ip4_output_if_src`

То же, что и ip_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `src` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dest` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `ttl` | `u8_t` | Предел числа переходов IPv4 time-to-live, записываемый в исходящий пакет. † |
| `tos` | `u8_t` | Байт типа обслуживания или класса трафика IPv4 для исходящего пакета. † |
| `proto` | `u8_t` | Номер протокола IPv4, определяющий вложенные транспортные данные. † |
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t ip4_output_if_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`ip4_output_if_src`](../net.lm2#L21708):**

```lm2
net\lwip\ip4_output_if_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
```

**Реализация C:** [ip4.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-861)

Источник: [ip4.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-856) · [ip4.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:21671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21671) · [ip4.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-856)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_469e5363547d7fd6"></a>
## `ip4_reass`

Собирает входящие фрагменты IP в datagram IP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | указывает на цепочку pbuf фрагмента |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * ip4_reass ( struct pbuf * p )
```

**Результат:** NULL, если сборка неполная, ? иначе

**Форма вызова [`ip4_reass`](../net.lm2#L24499):**

```lm2
net\lwip\ip4_reass(input_p)
```

<a id="worked-capi_469e5363547d7fd6"></a>
**Пример на LMX · `ip4_reass`**

Сохраним адрес, возвращённый `ip4_reass`, и проверим его перед обращением к данным.

```lm2
@net\lwip\struct_pbuf: address := net\lwip\ip4_reass(p)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [ip4_frag.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-505)

Источник: [ip4_frag.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-498) · [ip4_frag.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:24492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_16d7d9553fafaa51"></a>
## `ip4_route`

Находит соответствующий сетевой интерфейс для данного адреса IP. Он ищет список сетевых интерфейсов линейно. Соответствие обнаруживается, если замаскированный адрес IP сетевого интерфейса равен замаскированному адресу IP, указанному function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `const: @ip4_addr_t` | адрес назначения IP, по которому найти маршрут |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * ip4_route ( const ip4_addr_t * dest )
```

**Результат:** нетиф, по которому отправить, чтобы достичь места назначения

**Форма вызова [`ip4_route`](../net.lm2#L23868):**

```lm2
net\lwip\ip4_route(input_dest)
```

<a id="worked-capi_16d7d9553fafaa51"></a>
**Пример на LMX · `ip4_route`**

Сохраним адрес, возвращённый `ip4_route`, и проверим его перед обращением к данным.

```lm2
@net\lwip\struct_netif: address := net\lwip\ip4_route(dest)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [ip4.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-152)

Источник: [ip4.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-142) · [ip4.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:23859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23859)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1a66d6533ad6d85b"></a>
## `ip4_route_src`

Маршрутизация IPv4 на основе источника должна быть полностью реализована в LWIP_HOOK_IP4_ROUTE_SRC(). Эта function предоставляет только parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dest` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * ip4_route_src ( const ip4_addr_t * src , const ip4_addr_t * dest )
```

**Нативный результат:** `struct netif *`.

**Форма вызова [`ip4_route_src`](../net.lm2#L23911):**

```lm2
net\lwip\ip4_route_src(input_src input_dest)
```

**Реализация C:** [ip4.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-129)

Источник: [ip4.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-124) · [ip4.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-67) · [Адаптер LMX: net.lm2:23902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_69cefb56b8280869"></a>
## `ip4_set_default_multicast_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `default_multicast_netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void ip4_set_default_multicast_netif ( struct netif * default_multicast_netif )
```

**Нативный результат:** `void`.

**Форма вызова [`ip4_set_default_multicast_netif`](../net.lm2#L24244):**

```lm2
net\lwip\ip4_set_default_multicast_netif(input_default_multicast_netif)
```

**Реализация C:** [ip4.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=ru#line-117)

Источник: [ip4.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:24240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24240)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0810ebfd7bd991e2"></a>
## `ip4addr_aton`

Проверьте, является ли "cp" допустимым ascii-представлением интернет-адреса, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет. Это заменяет inet_addr, return value которого не позволяет отличить ошибку от локального широковещательного адреса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `const: @char` | Адрес IP в представлении ascii (например, "127.0.0.1") |
| `addr` | `@ip4_addr_t` | pointer, для которого следует сохранить IP-адрес в сетевом порядке |

**Тип результата LMX:** `int`.

```c
int ip4addr_aton ( const char * cp , ip4_addr_t * addr )
```

**Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

**Форма вызова [`ip4addr_aton`](../net.lm2#L19267):**

```lm2
net\lwip\ip4addr_aton(input_cp input_addr)
```

**Реализация C:** [ip4_addr.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-145)

Источник: [ip4_addr.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-133) · [ip4_addr.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-214) · [Адаптер LMX: net.lm2:19256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)

<a id="scenario-more_systems_lwip_ipv4_text"></a>
**Разобрать IPv4-адрес и проверить маску сети**

Преобразуем адрес 192.0.2.25 из текста и обратно. Маска IPv4 допустима, когда её единичные биты образуют непрерывный префикс.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"

MoreSystemsLwipIpv4Text:
    return: int
    run:
        net\lwip\ip4_addr_t: address
        net\lwip\ip4_addr_t: mask
        [16]char: text
        Standard\assert(net\lwip\ip4addr_aton("192.0.2.25" @address))
        Standard\assert(net\lwip\ip4addr_ntoa_r(@address @text[0] 16) = @text[0])
        Standard\assert(Standard\strcmp(@text[0] "192.0.2.25") = 0)
        Standard\assert(net\lwip\ip4addr_aton("255.255.255.0" @mask) && net\lwip\ip4_addr_netmask_valid(mask\addr))
        Standard\assert(net\lwip\ip4addr_aton("255.0.255.0" @mask) && net\lwip\ip4_addr_netmask_valid(mask\addr) = 0)
        Standard\assert(net\lwip\ip4addr_aton("300.0.0.1" @address) = 0)
        Standard\puts("IPv4 preserved; /24 mask valid; broken mask rejected")
        return: 0
```

Адрес сохраняется, маска 255.255.255.0 допустима, а 255.0.255.0 — нет. Для этих операций сетевой интерфейс не требуется.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_02c15d2561ad512e"></a>
## `ip4addr_ntoa`

возвращает ptr в статический buffer; не реентерабельный!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `const: @ip4_addr_t` | IP-адрес в сети для конвертации |

**Тип результата LMX:** `@char`.

```c
char * ip4addr_ntoa ( const ip4_addr_t * addr )
```

**Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

**Форма вызова [`ip4addr_ntoa`](../net.lm2#L23855):**

```lm2
net\lwip\ip4addr_ntoa(input_addr)
```

<a id="worked-capi_02c15d2561ad512e"></a>
**Пример на LMX · `ip4addr_ntoa`**

Сохраним адрес, возвращённый `ip4addr_ntoa`, и проверим его перед обращением к данным.

```lm2
@char: address := net\lwip\ip4addr_ntoa(addr)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразуйте числовой адрес IP в десятичное представление ASCII, разделенное точками.
возвращает ptr в статический buffer; не реентерабельный!

</details>

**Реализация C:** [ip4_addr.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-269)

Источник: [ip4_addr.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-260) · [ip4_addr.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-215) · [Адаптер LMX: net.lm2:23848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23848) · [ip4_addr.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-216) · [Адаптер LMX: net.lm2:23848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23848)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_af029e02368b0c3a"></a>
## `ip4addr_ntoa_r`

То же, что ip4addr_ntoa, но реентерабельно, поскольку используется buffer, предоставленный пользователем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `const: @ip4_addr_t` | IP-адрес в сети для конвертации |
| `buf` | `@char` | целевой buffer, в котором хранится string |
| `buflen` | `int` | длина буфа |

**Тип результата LMX:** `@char`.

```c
char * ip4addr_ntoa_r ( const ip4_addr_t * addr , char * buf , int buflen )
```

**Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

**Форма вызова [`ip4addr_ntoa_r`](../net.lm2#L20011):**

```lm2
net\lwip\ip4addr_ntoa_r(input_addr input_buf input_buflen)
```

**Реализация C:** [ip4_addr.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-285)

Источник: [ip4_addr.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-275) · [ip4_addr.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-217) · [Адаптер LMX: net.lm2:20000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20000)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e385a4a49b4694fc"></a>
## `ip6_chksum_pseudo`

Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ipv6/следующий заголовок (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина payload ipv6 (используется для контрольной суммы псевдозаголовка) |
| `src` | `const: @ip6_addr_t` | исходный IPv6-адрес (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const: @ip6_addr_t` | IPv6-адрес назначения (используется для контрольной суммы псевдозаголовка) |

**Тип результата LMX:** `u16_t`.

```c
u16_t ip6_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip6_addr_t * src , const ip6_addr_t * dest )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`ip6_chksum_pseudo`](../net.lm2#L22294):**

```lm2
net\lwip\ip6_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
```

**Реализация C:** [inet_chksum.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-343)

Источник: [inet_chksum.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-331) · [inet_chksum.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:22278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22278)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ed5b1a38749aa87e"></a>
## `ip6_chksum_pseudo_partial`

Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order. Будет вычисляться только для части payload.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ipv6/следующий заголовок (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина payload ipv6 (используется для контрольной суммы псевдозаголовка) |
| `chksum_len` | `u16_t` | количество byte payload, используемых для вычисления контрольной суммы |
| `src` | `const: @ip6_addr_t` | исходный IPv6-адрес (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const: @ip6_addr_t` | IPv6-адрес назначения (используется для контрольной суммы псевдозаголовка) |

**Тип результата LMX:** `u16_t`.

```c
u16_t ip6_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip6_addr_t * src , const ip6_addr_t * dest )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`ip6_chksum_pseudo_partial`](../net.lm2#L22359):**

```lm2
net\lwip\ip6_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
```

**Реализация C:** [inet_chksum.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-491)

Источник: [inet_chksum.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-477) · [inet_chksum.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:22341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22341)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_aba3b774e28f0bb9"></a>
## `ip6_debug_print`

Распечатайте заголовок IPv6, используя LWIP_DEBUGF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet IPv6, p->payload, указывающая на заголовок IPv6 |

```c
void ip6_debug_print ( struct pbuf * p )
```

**Нативный результат:** `void`.

**Форма вызова [`ip6_debug_print`](../net.lm2#L24560):**

```lm2
net\lwip\ip6_debug_print(input_p)
```

**Реализация C:** [ip6.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1454)

Источник: [ip6.c:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1450) · [ip6.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8cd9e199051e4723"></a>
## `ip6_frag`

Фрагментируйте датаграмму IPv6, если она слишком велика для netif или пути MTU.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet ipv6 для отправки |
| `netif` | `@struct_netif` | нетиф, на который отправить |
| `dest` | `const: @ip6_addr_t` | IPv6-адрес назначения, на который отправлять |

**Тип результата LMX:** `err_t`.

```c
err_t ip6_frag ( struct pbuf * p , struct netif * netif , const ip6_addr_t * dest )
```

**Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

**Форма вызова [`ip6_frag`](../net.lm2#L22099):**

```lm2
net\lwip\ip6_frag(input_p input_netif input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Разрежьте datagram на куски размером MTU и отправьте их по порядку, указав PBUF_REFs в p.

</details>

**Реализация C:** [ip6_frag.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-736)

Источник: [ip6_frag.c:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-723) · [ip6_frag.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:22088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22088)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fd1ca293dde9fbe9"></a>
## `ip6_input`

Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IPv6. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip6_forward).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | полученный packet IPv6 (p->payload указывает на заголовок IPv6) |
| `inp` | `@struct_netif` | нетиф, на котором был получен этот packet |

**Тип результата LMX:** `err_t`.

```c
err_t ip6_input ( struct pbuf * p , struct netif * inp )
```

**Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

**Форма вызова [`ip6_input`](../net.lm2#L21971):**

```lm2
net\lwip\ip6_input(input_p input_inp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Наконец, packet отправляется function ввода протокола верхнего уровня.

</details>

**Реализация C:** [ip6.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-509)

Источник: [ip6.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-494) · [ip6.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-62) · [Адаптер LMX: net.lm2:21948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c92bbe67cd0c77ae"></a>
## `ip6_options_add_hbh_ra`

Добавьте заголовок параметров шаг за шагом с опцией оповещения маршрутизатора и дополнением.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet, к которому мы добавим заголовок опций |
| `nexth` | `u8_t` | следующий номер протокола заголовка (например, IP6_NEXTH_ICMP6) |
| `value` | `u8_t` | значение данных опции оповещения маршрутизатора (например, IP6_ROUTER_ALERT_VALUE_MLD) |

**Тип результата LMX:** `err_t`.

```c
err_t ip6_options_add_hbh_ra ( struct pbuf * p , u8_t nexth , u8_t value )
```

**Результат:** ERR_OK, если был добавлен пошаговый заголовок, ERR_* в противном случае.

**Форма вызова [`ip6_options_add_hbh_ra`](../net.lm2#L22397):**

```lm2
net\lwip\ip6_options_add_hbh_ra(input_p input_nexth input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используется MLD при отправке отчета/сообщения о завершении прослушивателя многоадресной рассылки.

</details>

**Реализация C:** [ip6.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1406)

Источник: [ip6.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1395) · [ip6.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:22386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22386)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0593b55f40901873"></a>
## `ip6_output`

Простой интерфейс к ip6_output_if. Он находит исходящий сетевой интерфейс и вызывает ip6_output_if для выполнения фактической работы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IPv6, а p->payload указывает на этот заголовок IPv6) |
| `src` | `const: @ip6_addr_t` | исходный IPv6-адрес для отправки (если src == IP6_ADDR_ANY, адрес IP netif выбирается и используется в качестве исходного адреса. если в качестве источника используется src == NULL, IP6_ADDR_ANY ) |
| `dest` | `const: @ip6_addr_t` | IPv6-адрес назначения для отправки packet |
| `hl` | `u8_t` | значение Hop Limit, которое должно быть установлено в заголовке IPv6 |
| `tc` | `u8_t` | значение class трафика, которое необходимо установить в заголовке IPv6. |
| `nexth` | `u8_t` | Следующий заголовок должен быть установлен в заголовке IPv6. |

**Тип результата LMX:** `err_t`.

```c
err_t ip6_output ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth )
```

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова [`ip6_output`](../net.lm2#L21896):**

```lm2
net\lwip\ip6_output(input_p input_src input_dest input_hl input_tc input_nexth)
```

**Реализация C:** [ip6.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1292)

Источник: [ip6.c:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1273) · [ip6.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-63) · [Адаптер LMX: net.lm2:21876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21876)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d457ca01e73ccf10"></a>
## `ip6_output_hinted`

Подобен ip6_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip6_output_if.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IPv6, а p->payload указывает на этот заголовок IPv6) |
| `src` | `const: @ip6_addr_t` | исходный IPv6-адрес для отправки (если src == IP6_ADDR_ANY, адрес IP netif выбирается и используется в качестве исходного адреса. если в качестве источника используется src == NULL, IP6_ADDR_ANY ) |
| `dest` | `const: @ip6_addr_t` | IPv6-адрес назначения для отправки packet |
| `hl` | `u8_t` | значение Hop Limit, которое должно быть установлено в заголовке IPv6 |
| `tc` | `u8_t` | значение class трафика, которое необходимо установить в заголовке IPv6. |
| `nexth` | `u8_t` | Следующий заголовок должен быть установлен в заголовке IPv6. |
| `netif_hint` | `@struct_netif_hint` | pointer подсказки вывода netif установлен в netif->hint перед вызовом ip_output_if() |

**Тип результата LMX:** `err_t`.

```c
err_t ip6_output_hinted ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif_hint * netif_hint )
```

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова [`ip6_output_hinted`](../net.lm2#L21828):**

```lm2
net\lwip\ip6_output_hinted(input_p input_src input_dest input_hl input_tc input_nexth input_netif_hint)
```

**Реализация C:** [ip6.c:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1351)

Источник: [ip6.c:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1331) · [ip6.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:21806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21806)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1c9e7fb201a0de14"></a>
## `ip6_output_if`

Отправляет packet IPv6 на сетевой интерфейс. Эта function создает заголовок IPv6. Если исходный IPv6-адрес — NULL, в качестве источника используется IPv6-адрес "ANY" (обычно во время запуска сети). Если исходный IPv6-адрес IP6_ADDR_ANY, в качестве исходного адреса заполняется наиболее подходящий IPv6-адрес исходящего сетевого интерфейса. Если IPv6-адрес назначения — LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IPv6, и p->payload указывает на него вместо данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IPv6, а p->payload указывает на этот заголовок IPv6) |
| `src` | `const: @ip6_addr_t` | исходный IPv6-адрес для отправки (если src == IP6_ADDR_ANY, адрес IP netif выбирается и используется в качестве исходного адреса. если в качестве источника используется src == NULL, IP6_ADDR_ANY ) (возможно, src неправильно зонирован) |
| `dest` | `const: @ip6_addr_t` | IPv6-адрес назначения для отправки packet (возможно, неправильно зонирован) |
| `hl` | `u8_t` | значение Hop Limit, которое должно быть установлено в заголовке IPv6 |
| `tc` | `u8_t` | значение class трафика, которое необходимо установить в заголовке IPv6. |
| `nexth` | `u8_t` | Следующий заголовок должен быть установлен в заголовке IPv6. |
| `netif` | `@struct_netif` | netif, на который отправить этот packet |

**Тип результата LMX:** `err_t`.

```c
err_t ip6_output_if ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )
```

**Результат:** ERR_OK, если packet был отправлен OK
ERR_BUF if p недостаточно места для заголовков IPv6/LINK, возвращает ошибки, возвращаемые netif->output_ip6

**Форма вызова [`ip6_output_if`](../net.lm2#L21859):**

```lm2
net\lwip\ip6_output_if(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
```

**Реализация C:** [ip6.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1150)

Источник: [ip6.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1123) · [ip6.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:21833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21833)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_82120e17a4ac46d7"></a>
## `ip6_output_if_src`

То же, что и ip6_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `src` | `const: @ip6_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dest` | `const: @ip6_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `hl` | `u8_t` | Предел числа переходов IPv6 для исходящего пакета. † |
| `tc` | `u8_t` | Поле класса трафика IPv6 для исходящего пакета. † |
| `nexth` | `u8_t` | Номер протокола следующего заголовка IPv6, определяющий полезные данные. † |
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t ip6_output_if_src ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`ip6_output_if_src`](../net.lm2#L21871):**

```lm2
net\lwip\ip6_output_if_src(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
```

**Реализация C:** [ip6.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1174)

Источник: [ip6.c:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1169) · [ip6.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-67) · [Адаптер LMX: net.lm2:21833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21833) · [ip6.c:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-1169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9cff27c3aeb9afe2"></a>
## `ip6_reass`

Собирает входящие фрагменты IPv6 в datagram IPv6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | указывает на заголовок фрагмента IPv6. |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * ip6_reass ( struct pbuf * p )
```

**Результат:** NULL, если сборка не завершена, pbuf указывает на заголовок IPv6, если сборка завершена.

**Форма вызова [`ip6_reass`](../net.lm2#L24506):**

```lm2
net\lwip\ip6_reass(input_p)
```

**Реализация C:** [ip6_frag.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-274)

Источник: [ip6_frag.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-266) · [ip6_frag.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:24492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3fe6644bf6f03c60"></a>
## `ip6_reass_tmr`

### Аргументы

Без аргументов.

```c
void ip6_reass_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ip6_reass_tmr`](../net.lm2#L23649):**

```lm2
net\lwip\ip6_reass_tmr()
```

**Реализация C:** [ip6_frag.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=ru#line-113)

Источник: [ip6_frag.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ad155e1d9b9d3264"></a>
## `ip6_route`

Находит соответствующий сетевой интерфейс для данного адреса IPv6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @ip6_addr_t` | исходный IPv6-адрес, если известен |
| `dest` | `const: @ip6_addr_t` | IPv6-адрес назначения, для которого нужно найти маршрут |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * ip6_route ( const ip6_addr_t * src , const ip6_addr_t * dest )
```

**Результат:** нетиф, по которому отправить, чтобы достичь места назначения

**Форма вызова [`ip6_route`](../net.lm2#L23962):**

```lm2
net\lwip\ip6_route(input_src input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит соответствующий сетевой интерфейс для данного адреса IPv6. Он пытается выбрать netif, следуя последовательности эвристик: 1) если есть только netif 1, вернуть его 2) если пункт назначения является зональным адресом, сопоставить его зону с netif 3), если адрес источника или назначения является адресом с ограниченной областью, сопоставить зону адреса источника (если установлен) или адрес (если нет) в netif 4) пытается сопоставить подсеть назначения с настроенным адресом 5) пытается найти маршрут, объявленный маршрутизатором 6) пытается сопоставить (незаданный) адрес источника с netif 7) возвращает netif по умолчанию, если настроено

Обратите внимание, что каждый из двух указанных address может быть правильно зонирован, а может и не быть.

</details>

**Реализация C:** [ip6.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-86)

Источник: [ip6.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-67) · [ip6.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-60) · [Адаптер LMX: net.lm2:23950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23950)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_30e35ffc503bc459"></a>
## `ip6_select_source_address`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, на который отправить packet |
| `dest` | `const: @ip6_addr_t` | пункт назначения, которого мы пытаемся достичь (возможно, он неправильно зонирован) |

**Тип результата LMX:** `const: @ip_addr_t`.

```c
const ip_addr_t * ip6_select_source_address ( struct netif * netif , const ip6_addr_t * dest )
```

**Результат:** наиболее подходящий адрес источника или NULL, если подходящий адрес источника не найден.

**Форма вызова [`ip6_select_source_address`](../net.lm2#L21217):**

```lm2
net\lwip\ip6_select_source_address(input_netif input_dest)
```

**Реализация C:** [ip6.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-283)

Источник: [ip6.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=ru#line-257) · [ip6.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:21209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ac074ebf4a5a8a4e"></a>
## `ip6addr_aton`

Проверьте, является ли "cp" допустимым ascii-представлением адреса IPv6, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `const: @char` | IPv6-адрес в представлении ascii (например, "FF01::1") |
| `addr` | `@ip6_addr_t` | pointer, для которого следует сохранить IP-адрес в сетевом порядке |

**Тип результата LMX:** `int`.

```c
int ip6addr_aton ( const char * cp , ip6_addr_t * addr )
```

**Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

**Форма вызова [`ip6addr_aton`](../net.lm2#L19282):**

```lm2
net\lwip\ip6addr_aton(input_cp input_addr)
```

**Реализация C:** [ip6_addr.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-72)

Источник: [ip6_addr.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-62) · [ip6_addr.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:19272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19272)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fbb2e1839d1607d5"></a>
## `ip6addr_ntoa`

возвращает ptr в статический buffer; не реентерабельный!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `const: @ip6_addr_t` | ip6 address в network byte order для преобразования. |

**Тип результата LMX:** `@char`.

```c
char * ip6addr_ntoa ( const ip6_addr_t * addr )
```

**Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

**Форма вызова [`ip6addr_ntoa`](../net.lm2#L23923):**

```lm2
net\lwip\ip6addr_ntoa(input_addr)
```

<a id="worked-capi_fbb2e1839d1607d5"></a>
**Пример на LMX · `ip6addr_ntoa`**

Сохраним адрес, возвращённый `ip6addr_ntoa`, и проверим его перед обращением к данным.

```lm2
@char: address := net\lwip\ip6addr_ntoa(addr)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразуйте числовой адрес IPv6 в представление ASCII.
возвращает ptr в статический buffer; не реентерабельный!

</details>

**Реализация C:** [ip6_addr.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-218)

Источник: [ip6_addr.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-209) · [ip6_addr.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:23916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23916) · [ip6_addr.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-361) · [Адаптер LMX: net.lm2:23916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23916)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_592b33c7fe421852"></a>
## `ip6addr_ntoa_r`

То же, что ipaddr_ntoa, но реентерабельно, поскольку используется buffer, предоставляемый пользователем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `const: @ip6_addr_t` | ip6 address в network byte order для преобразования. |
| `buf` | `@char` | целевой buffer, в котором хранится string |
| `buflen` | `int` | длина буфа |

**Тип результата LMX:** `@char`.

```c
char * ip6addr_ntoa_r ( const ip6_addr_t * addr , char * buf , int buflen )
```

**Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

**Форма вызова [`ip6addr_ntoa_r`](../net.lm2#L20056):**

```lm2
net\lwip\ip6addr_ntoa_r(input_addr input_buf input_buflen)
```

**Реализация C:** [ip6_addr.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-234)

Источник: [ip6_addr.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=ru#line-224) · [ip6_addr.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=ru#line-362) · [Адаптер LMX: net.lm2:20045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20045)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7a55dff495418bef"></a>
## `ip_chksum_pseudo`

ip_chksum_pseudo:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `src` | `const: @ip_addr_t` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t ip_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip_addr_t * src , const ip_addr_t * dest )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`ip_chksum_pseudo`](../net.lm2#L22314):**

```lm2
net\lwip\ip_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.
Ожидается, что address IP будут располагаться в сетевом byte order.

</details>

**Реализация C:** [inet_chksum.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-379)

Источник: [inet_chksum.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-366) · [inet_chksum.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:22299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22299)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6955220926bd153e"></a>
## `ip_chksum_pseudo_partial`

ip_chksum_pseudo_partial:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `chksum_len` | `u16_t` | Число байтов полезных данных, включённых в частичную транспортную контрольную сумму. † |
| `src` | `const: @ip_addr_t` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t ip_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip_addr_t * src , const ip_addr_t * dest )
```

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова [`ip_chksum_pseudo_partial`](../net.lm2#L22381):**

```lm2
net\lwip\ip_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.

</details>

**Реализация C:** [inet_chksum.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-526)

Источник: [inet_chksum.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-514) · [inet_chksum.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:22364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22364) · [inet_chksum.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-514)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_45f60131d2b8f63d"></a>
## `ip_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `inp` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t ip_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `err_t`.

**Форма вызова [`ip_input`](../net.lm2#L21977):**

```lm2
net\lwip\ip_input(input_p input_inp)
```

**Реализация C:** [ip.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-154)

Источник: [ip.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:21948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e72cdd4c95e04778"></a>
## `ip_reass_init`

### Аргументы

Без аргументов.

```c
void ip_reass_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ip_reass_init`](../net.lm2#L23654):**

```lm2
net\lwip\ip_reass_init()
```

Источник: [ip4_frag.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_08cd8ecac67f1ac8"></a>
## `ip_reass_tmr`

Соберите базовую function таймера для NO_SYS == 0  и 1 (!).

### Аргументы

Без аргументов.

```c
void ip_reass_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ip_reass_tmr`](../net.lm2#L23660):**

```lm2
net\lwip\ip_reass_tmr()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Должен вызываться каждую 1000 мс (определяется IP_TMR_INTERVAL).

</details>

**Реализация C:** [ip4_frag.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-128)

Источник: [ip4_frag.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=ru#line-121) · [ip4_frag.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8c66d3294d16a594"></a>
## `ipaddr_addr`

Для обратной совместимости

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `const: @char` | Адрес IP в представлении ascii (например, "127.0.0.1") |

**Тип результата LMX:** `u32_t`.

```c
u32_t ipaddr_addr ( const char * cp )
```

**Результат:** IP-адрес в порядке сети

**Форма вызова [`ipaddr_addr`](../net.lm2#L18791):**

```lm2
net\lwip\ipaddr_addr(input_cp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Процедура интерпретации интернет-адресов Ascii.
Возвращаемое значение находится в сетевом порядке.

</details>

**Реализация C:** [ip4_addr.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-123)

Источник: [ip4_addr.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=ru#line-115) · [ip4_addr.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-210) · [Адаптер LMX: net.lm2:18784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18784) · [ip4_addr.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=ru#line-213) · [Адаптер LMX: net.lm2:18784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18784)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9a9dfc7aa76bbcda"></a>
## `ipaddr_aton`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cp` | `const: @char` | string адреса IP для преобразования |
| `addr` | `@ip_addr_t` | результат конвертации сохраняется здесь |

**Тип результата LMX:** `int`.

```c
int ipaddr_aton ( const char * cp , ip_addr_t * addr )
```

**Результат:** 1 в случае успеха, 0 в случае ошибки.

**Форма вызова [`ipaddr_aton`](../net.lm2#L19295):**

```lm2
net\lwip\ipaddr_aton(input_cp input_addr)
```

**Реализация C:** [ip.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-123)

Источник: [ip.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-113) · [ip_addr.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-265) · [Адаптер LMX: net.lm2:19287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19287)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_344b542a49ed64dd"></a>
## `ipaddr_ntoa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `const: @ip_addr_t` | IP-адрес в сети для конвертации |

**Тип результата LMX:** `@char`.

```c
char * ipaddr_ntoa ( const ip_addr_t * addr )
```

**Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

**Форма вызова [`ipaddr_ntoa`](../net.lm2#L23994):**

```lm2
net\lwip\ipaddr_ntoa(input_addr)
```

**Реализация C:** [ip.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-79)

Источник: [ip.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-70) · [ip_addr.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-263) · [Адаптер LMX: net.lm2:23988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23988)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_09f3c6eb32f33055"></a>
## `ipaddr_ntoa_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `const: @ip_addr_t` | IP-адрес в сети для конвертации |
| `buf` | `@char` | целевой buffer, в котором хранится string |
| `buflen` | `int` | длина буфа |

**Тип результата LMX:** `@char`.

```c
char * ipaddr_ntoa_r ( const ip_addr_t * addr , char * buf , int buflen )
```

**Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

**Форма вызова [`ipaddr_ntoa_r`](../net.lm2#L20085):**

```lm2
net\lwip\ipaddr_ntoa_r(input_addr input_buf input_buflen)
```

**Реализация C:** [ip.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-101)

Источник: [ip.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=ru#line-91) · [ip_addr.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=ru#line-264) · [Адаптер LMX: net.lm2:20075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20075)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f74ae4d18f2aadb4"></a>
## `lwip_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `addr` | `@struct_sockaddr` | Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией. † |
| `addrlen` | `@socklen_t` | Длина или размер данных, на которые ссылается `addr`. † |

**Тип результата LMX:** `int`.

```c
int lwip_accept ( int s , struct sockaddr * addr , socklen_t * addrlen )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_accept`](../net.lm2#L19760):**

```lm2
net\lwip\lwip_accept(input_s input_addr input_addrlen)
```

Источник: [sockets.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-595) · [Адаптер LMX: net.lm2:19751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19751)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1c2ebec2a8083ac5"></a>
## `lwip_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `name` | `const: @struct_sockaddr` | Локальный адрес для привязки сокета. † |
| `namelen` | `socklen_t` | Длина или размер данных, на которые ссылается `name`. † |

**Тип результата LMX:** `int`.

```c
int lwip_bind ( int s , const struct sockaddr * name , socklen_t namelen )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_bind`](../net.lm2#L19705):**

```lm2
net\lwip\lwip_bind(input_s input_name input_namelen)
```

Источник: [sockets.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-596) · [Адаптер LMX: net.lm2:19696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1bf8dd8d9281e989"></a>
## `lwip_chksum_copy`

Безопасно, но медленно: сначала позвоните MEMCPY, затем позвоните LWIP_CHKSUM. В архитектурах с большими cache данные могут все еще находиться в cache при формировании контрольной суммы после копирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `src` | `const: @` | Исходные данные операции. † |
| `len` | `u16_t` | Число копируемых байтов с одновременным вычислением контрольной суммы. † |

**Тип результата LMX:** `u16_t`.

```c
u16_t lwip_chksum_copy ( void * dst , const void * src , u16_t len )
```

**Нативный результат:** `u16_t`.

**Форма вызова [`lwip_chksum_copy`](../net.lm2#L19885):**

```lm2
net\lwip\lwip_chksum_copy(input_dst input_src input_len)
```

**Реализация C:** [inet_chksum.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-603)

Источник: [inet_chksum.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-598) · [inet_chksum.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:19874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19874) · [inet_chksum.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=ru#line-598)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2b649d850b1bc8af"></a>
## `lwip_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |

**Тип результата LMX:** `int`.

```c
int lwip_close ( int s )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_close`](../net.lm2#L19025):**

```lm2
net\lwip\lwip_close(input_s)
```

Источник: [sockets.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-602) · [Адаптер LMX: net.lm2:19020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19020)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c775303dc2512711"></a>
## `lwip_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `name` | `const: @struct_sockaddr` | Удалённый адрес для соединения. † |
| `namelen` | `socklen_t` | Длина или размер данных, на которые ссылается `name`. † |

**Тип результата LMX:** `int`.

```c
int lwip_connect ( int s , const struct sockaddr * name , socklen_t namelen )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_connect`](../net.lm2#L19712):**

```lm2
net\lwip\lwip_connect(input_s input_name input_namelen)
```

Источник: [sockets.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-603) · [Адаптер LMX: net.lm2:19696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_928f37af39f05c8d"></a>
## `lwip_cyclic_timer`

callback таймера, которая вызывает cycl->handler() и перепланирует себя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `@` | неиспользованный argument |

```c
void lwip_cyclic_timer ( void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`lwip_cyclic_timer`](../net.lm2#L23811):**

```lm2
net\lwip\lwip_cyclic_timer(input_arg)
```

**Реализация C:** [timeouts.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-232)

Источник: [timeouts.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-223) · [timeouts.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:23806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23806)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_dff443e26cbe27f0"></a>
## `lwip_fcntl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `cmd` | `int` | Операция управления дескриптором, например запрос либо изменение неблокирующего режима. † |
| `val` | `int` | Значение или флаги дескриптора, применяемые согласно команде. † |

**Тип результата LMX:** `int`.

```c
int lwip_fcntl ( int s , int cmd , int val )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_fcntl`](../net.lm2#L19049):**

```lm2
net\lwip\lwip_fcntl(input_s input_cmd input_val)
```

Источник: [sockets.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-626) · [Адаптер LMX: net.lm2:19040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19040)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c9bfdff3aee62e42"></a>
## `lwip_freeaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ai` | `@struct_addrinfo` | Освобождаемый список разрешённых адресов сокетов. † |

```c
void lwip_freeaddrinfo ( struct addrinfo * ai )
```

**Нативный результат:** `void`.

**Форма вызова [`lwip_freeaddrinfo`](../net.lm2#L24057):**

```lm2
net\lwip\lwip_freeaddrinfo(input_ai)
```

Источник: [netdb.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:24053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24053)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9c006489c5b24766"></a>
## `lwip_fuzz_rand`

Использовать специальную воспроизводимую версию rand() для нечетких тестов?

### Аргументы

Без аргументов.

**Тип результата LMX:** `u32_t`.

```c
u32_t lwip_fuzz_rand ( void )
```

**Нативный результат:** `u32_t`.

**Форма вызова [`lwip_fuzz_rand`](../net.lm2#L23556):**

```lm2
net\lwip\lwip_fuzz_rand()
```

Источник: [arch.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Farch.h&lang=ru#line-385) · [Адаптер LMX: net.lm2:23550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550) · [arch.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Farch.h&lang=ru#line-390) · [Адаптер LMX: net.lm2:23550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1ef9855c36a9876f"></a>
## `lwip_getaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nodename` | `const: @char` | Имя узла или текстовый адрес для разрешения. † |
| `servname` | `const: @char` | Имя сервиса или текстовый номер порта для сочетания с разрешённым адресом. † |
| `hints` | `const: @struct_addrinfo` | Ограничения возвращаемых адресов: семейство, тип сокета, протокол и флаги поиска. † |
| `res` | `@@struct_addrinfo` | Принимает связанный список подходящих адресов сокетов и сведений о протоколе. † |

**Тип результата LMX:** `int`.

```c
int lwip_getaddrinfo ( const char * nodename , const char * servname , const struct addrinfo * hints , struct addrinfo * * res )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_getaddrinfo`](../net.lm2#L19171):**

```lm2
net\lwip\lwip_getaddrinfo(input_nodename input_servname input_hints input_res)
```

Источник: [netdb.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:19159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1d8db589e4f5f93e"></a>
## `lwip_gethostbyname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя узла для разрешения в IP-адрес. † |

**Тип результата LMX:** `@struct_hostent`.

```c
struct hostent * lwip_gethostbyname ( const char * name )
```

**Нативный результат:** `struct hostent *`.

**Форма вызова [`lwip_gethostbyname`](../net.lm2#L18809):**

```lm2
net\lwip\lwip_gethostbyname(input_name)
```

Источник: [netdb.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:18804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18804)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a3b7790af57db46f"></a>
## `lwip_gethostbyname_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя узла для разрешения в IP-адрес. † |
| `ret` | `@struct_hostent` | Структура hostent вызывающей стороны для сведений о разрешённом узле. † |
| `buf` | `@char` | Память вызывающей стороны для строк и списков адресов возвращённой hostent. † |
| `buflen` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `result` | `@@struct_hostent` | Принимает указатель результирующей hostent либо признак неудачи. † |
| `h_errnop` | `@int` | Принимает код ошибки разрешения имени узла. † |

**Тип результата LMX:** `int`.

```c
int lwip_gethostbyname_r ( const char * name , struct hostent * ret , char * buf , size_t buflen , struct hostent * * result , int * h_errnop )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_gethostbyname_r`](../net.lm2#L19397):**

```lm2
net\lwip\lwip_gethostbyname_r(input_name input_ret input_buf input_buflen input_result input_h_errnop)
```

Источник: [netdb.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:19382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19382)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2955d42c79e1f5fe"></a>
## `lwip_getpeername`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `name` | `@struct_sockaddr` | Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией. † |
| `namelen` | `@socklen_t` | Длина или размер данных, на которые ссылается `name`. † |

**Тип результата LMX:** `int`.

```c
int lwip_getpeername ( int s , struct sockaddr * name , socklen_t * namelen )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_getpeername`](../net.lm2#L19773):**

```lm2
net\lwip\lwip_getpeername(input_s input_name input_namelen)
```

Источник: [sockets.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-598) · [Адаптер LMX: net.lm2:19764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19764)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4ab31ae92650b714"></a>
## `lwip_getsockname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `name` | `@struct_sockaddr` | Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией. † |
| `namelen` | `@socklen_t` | Длина или размер данных, на которые ссылается `name`. † |

**Тип результата LMX:** `int`.

```c
int lwip_getsockname ( int s , struct sockaddr * name , socklen_t * namelen )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_getsockname`](../net.lm2#L19780):**

```lm2
net\lwip\lwip_getsockname(input_s input_name input_namelen)
```

Источник: [sockets.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:19764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19764)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5b0e353bbd618ef9"></a>
## `lwip_getsockopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `level` | `int` | Уровень протокола, на котором трактуется параметр сокета. † |
| `optname` | `int` | Идентификатор запрашиваемого или настраиваемого параметра сокета. † |
| `optval` | `@` | Место записи значения выбранного параметра сокета. † |
| `optlen` | `@socklen_t` | На входе — вместимость памяти параметра в байтах; принимает длину возвращённого значения. † |

**Тип результата LMX:** `int`.

```c
int lwip_getsockopt ( int s , int level , int optname , void * optval , socklen_t * optlen )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_getsockopt`](../net.lm2#L19585):**

```lm2
net\lwip\lwip_getsockopt(input_s input_level input_optname input_optval input_optlen)
```

Источник: [sockets.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-600) · [Адаптер LMX: net.lm2:19572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19572)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d95e7e07688ff430"></a>
## `lwip_htonl`

Преобразуйте u32_t из хостового в сетевой byte order.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `u32_t` | u32_t в byte order хоста |

**Тип результата LMX:** `u32_t`.

```c
u32_t lwip_htonl ( u32_t x )
```

**Результат:** n в сетевом byte order

**Форма вызова [`lwip_htonl`](../net.lm2#L25414):**

```lm2
net\lwip\lwip_htonl(input_x)
```

<a id="worked-capi_d95e7e07688ff430"></a>
**Пример на LMX · `lwip_htonl`**

Соберём входные данные для `lwip_htonl` в одном описании метода.

```lm2
ReadLwipHtonl:
    net\lwip\u32_t: x
    return: net\lwip\u32_t
    run:
        return: net\lwip\lwip_htonl(x)
```

При вызове `run` получим значение типа `u32_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [def.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-90)

Источник: [def.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-83) · [def.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:25407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25407)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ca767eec311ea079"></a>
## `lwip_htons`

Преобразуйте u16_t из хостового в сетевой byte order.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `u16_t` | u16_t в byte order хоста |

**Тип результата LMX:** `u16_t`.

```c
u16_t lwip_htons ( u16_t x )
```

**Результат:** n в сетевом byte order

**Форма вызова [`lwip_htons`](../net.lm2#L25372):**

```lm2
net\lwip\lwip_htons(input_x)
```

**Реализация C:** [def.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-76)

Источник: [def.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-69) · [def.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:25365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25365)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fe891894cfd73e9e"></a>
## `lwip_if_indextoname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ifindex` | `uint` | Индекс сетевого интерфейса для получения его имени. † |
| `ifname` | `@char` | Целевой буфер для имени сетевого интерфейса. † |

**Тип результата LMX:** `@char`.

```c
char * lwip_if_indextoname ( unsigned int ifindex , char * ifname )
```

**Нативный результат:** `char *`.

**Форма вызова [`lwip_if_indextoname`](../net.lm2#L23375):**

```lm2
net\lwip\lwip_if_indextoname(input_ifindex input_ifname)
```

Источник: [if_api.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fif_api.h&lang=ru#line-56) · [Адаптер LMX: net.lm2:23368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d280d3375f0e4b2d"></a>
## `lwip_if_nametoindex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ifname` | `const: @char` | Имя сетевого интерфейса, индекс которого запрашивается. † |

**Тип результата LMX:** `uint`.

```c
unsigned int lwip_if_nametoindex ( const char * ifname )
```

**Нативный результат:** `unsigned int`.

**Форма вызова [`lwip_if_nametoindex`](../net.lm2#L18800):**

```lm2
net\lwip\lwip_if_nametoindex(input_ifname)
```

Источник: [if_api.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fif_api.h&lang=ru#line-57) · [Адаптер LMX: net.lm2:18795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18795)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b7dca365e3fd5af9"></a>
## `lwip_inet_ntop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, определяющее представление IPv4 или IPv6. † |
| `src` | `const: @` | Двоичный сетевой адрес для текстового форматирования. † |
| `dst` | `@char` | Целевой буфер для текстового сетевого адреса. † |
| `size` | `socklen_t` | Вместимость целевого буфера текстового адреса в байтах. † |

**Тип результата LMX:** `const: @char`.

```c
const char * lwip_inet_ntop ( int af , const void * src , char * dst , socklen_t size )
```

**Нативный результат:** `const char *`.

**Форма вызова [`lwip_inet_ntop`](../net.lm2#L19497):**

```lm2
net\lwip\lwip_inet_ntop(input_af input_src input_dst input_size)
```

Источник: [sockets.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-627) · [Адаптер LMX: net.lm2:19486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a77c357e5dea907a"></a>
## `lwip_inet_pton`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, определяющее представление IPv4 или IPv6. † |
| `src` | `const: @char` | Текстовый адрес IPv4/IPv6 для разбора. † |
| `dst` | `@` | Место записи разобранного двоичного IP-адреса. † |

**Тип результата LMX:** `int`.

```c
int lwip_inet_pton ( int af , const char * src , void * dst )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_inet_pton`](../net.lm2#L19481):**

```lm2
net\lwip\lwip_inet_pton(input_af input_src input_dst)
```

Источник: [sockets.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-628) · [Адаптер LMX: net.lm2:19472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19472)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7a3848ee657db89c"></a>
## `lwip_init`

Инициализация модулей

### Аргументы

Без аргументов.

```c
void lwip_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`lwip_init`](../net.lm2#L23666):**

```lm2
net\lwip\lwip_init()
```

**Реализация C:** [init.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finit.c&lang=ru#line-342)

Источник: [init.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finit.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [init.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finit.h&lang=ru#line-94) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_bd13573fb483e6c3"></a>
## `lwip_ioctl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `cmd` | `long` | Запрос управления вводом-выводом сокета, выбирающий запрашиваемое либо изменяемое свойство. † |
| `argp` | `@` | Память данных управления конкретным запросом, читаемая либо записываемая согласно cmd. † |

**Тип результата LMX:** `int`.

```c
int lwip_ioctl ( int s , long cmd , void * argp )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_ioctl`](../net.lm2#L19599):**

```lm2
net\lwip\lwip_ioctl(input_s input_cmd input_argp)
```

Источник: [sockets.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-625) · [Адаптер LMX: net.lm2:19590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19590)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a5ff621174d189d5"></a>
## `lwip_itoa`

Это может быть #определено для itoa() или snprintf(result, bufsize, "%d", Number) в зависимости от вашей платформы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@char` | Место записи десятичного текста целого. † |
| `bufsize` | `size_t` | Вместимость места результата в байтах. † |
| `number` | `int` | Знаковое целое для форматирования в текст. † |

```c
void lwip_itoa ( char * result , size_t bufsize , int number )
```

**Нативный результат:** `void`.

**Форма вызова [`lwip_itoa`](../net.lm2#L19983):**

```lm2
net\lwip\lwip_itoa(input_result input_bufsize input_number)
```

**Реализация C:** [def.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-222)

Источник: [def.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-132) · [Адаптер LMX: net.lm2:19974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19974) · [def.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-133) · [Адаптер LMX: net.lm2:19974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19974) · [def.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-132) · [Адаптер LMX: net.lm2:19974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19974)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_63393506bf59c0f3"></a>
## `lwip_listen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `backlog` | `int` | Запрошенный предел ожидающих соединений слушающего сокета. † |

**Тип результата LMX:** `int`.

```c
int lwip_listen ( int s , int backlog )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_listen`](../net.lm2#L19036):**

```lm2
net\lwip\lwip_listen(input_s input_backlog)
```

Источник: [sockets.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-604) · [Адаптер LMX: net.lm2:19029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5225f3cc3b280df5"></a>
## `lwip_memcmp_consttime`

Это может быть #определено для чего-то, существующего на вашей платформе. Цель этой function — сравнить memory с постоянным временем выполнения, чтобы предотвратить атаки по времени на различные части stack. Для этого, в отличие от memcmp(), она возвращает только: 0: равно!= 0: не равно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @` | Одна из двух последовательностей байтов для сравнения без зависящего от данных раннего завершения. † |
| `s2` | `const: @` | Одна из двух последовательностей байтов для сравнения без зависящего от данных раннего завершения. † |
| `len` | `size_t` | Число сравниваемых байтов каждой последовательности. † |

**Тип результата LMX:** `int`.

```c
int lwip_memcmp_consttime ( const void * s1 , const void * s2 , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_memcmp_consttime`](../net.lm2#L19426):**

```lm2
net\lwip\lwip_memcmp_consttime(input_s1 input_s2 input_len)
```

**Реализация C:** [def.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-274)

Источник: [def.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-152) · [Адаптер LMX: net.lm2:19414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19414) · [def.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-159) · [Адаптер LMX: net.lm2:19414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19414) · [def.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-152) · [Адаптер LMX: net.lm2:19414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19414)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_78cb9f398c26a8e3"></a>
## `lwip_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fds` | `@struct_pollfd` | Массив дескрипторов сокетов с запрошенными событиями и возвращаемыми флагами готовности. † |
| `nfds` | `nfds_t` | Количество элементов `fds`. † |
| `timeout` | `int` | Предельное ожидание опроса в миллисекундах; отрицательное значение платформы задаёт бесконечное ожидание. † |

**Тип результата LMX:** `int`.

```c
int lwip_poll ( struct pollfd * fds , nfds_t nfds , int timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_poll`](../net.lm2#L22411):**

```lm2
net\lwip\lwip_poll(input_fds input_nfds input_timeout)
```

Источник: [sockets.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-623) · [Адаптер LMX: net.lm2:22402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22402)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b3fce336ac426bf1"></a>
## `lwip_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `mem` | `@` | Целевая память для байтов, принимаемых из сокета; векторная форма содержит целевые участки. † |
| `len` | `size_t` | Максимальное число принимаемых байтов для записи в целевой буфер. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_read ( int s , void * mem , size_t len )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_read`](../net.lm2#L19614):**

```lm2
net\lwip\lwip_read(input_s input_mem input_len)
```

Источник: [sockets.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-606) · [Адаптер LMX: net.lm2:19604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19604)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ed9b23111ed86056"></a>
## `lwip_readv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `iov` | `const: @struct_iovec` | Вектор целевых буферов приёма данных сокета. † |
| `iovcnt` | `int` | Число участков буфера в векторе разнесённого ввода-вывода. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_readv ( int s , const struct iovec * iov , int iovcnt )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_readv`](../net.lm2#L19668):**

```lm2
net\lwip\lwip_readv(input_s input_iov input_iovcnt)
```

Источник: [sockets.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:19659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19659)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_de7570fa72eff904"></a>
## `lwip_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `mem` | `@` | Целевая память для байтов, принимаемых из сокета; векторная форма содержит целевые участки. † |
| `len` | `size_t` | Максимальное число принимаемых байтов для записи в целевой буфер. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_recv ( int s , void * mem , size_t len , int flags )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_recv`](../net.lm2#L19632):**

```lm2
net\lwip\lwip_recv(input_s input_mem input_len input_flags)
```

Источник: [sockets.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:19619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_60f403675a93888a"></a>
## `lwip_recvfrom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `mem` | `@` | Целевая память для байтов, принимаемых из сокета; векторная форма содержит целевые участки. † |
| `len` | `size_t` | Максимальное число принимаемых байтов для записи в целевой буфер. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |
| `from` | `@struct_sockaddr` | Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией. † |
| `fromlen` | `@socklen_t` | Длина или размер данных, на которые ссылается `from`. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_recvfrom ( int s , void * mem , size_t len , int flags , struct sockaddr * from , socklen_t * fromlen )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_recvfrom`](../net.lm2#L19654):**

```lm2
net\lwip\lwip_recvfrom(input_s input_mem input_len input_flags input_from input_fromlen)
```

Источник: [sockets.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-608) · [Адаптер LMX: net.lm2:19637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19637)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_cd5858bfadb63fd2"></a>
## `lwip_recvmsg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `message` | `@struct_msghdr` | Дескриптор принимаемого сообщения с целевыми буферами, местом адреса собеседника и служебных данных. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_recvmsg ( int s , struct msghdr * message , int flags )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_recvmsg`](../net.lm2#L19746):**

```lm2
net\lwip\lwip_recvmsg(input_s input_message input_flags)
```

Источник: [sockets.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-610) · [Адаптер LMX: net.lm2:19735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19735)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7a5a65fc1c4b021d"></a>
## `lwip_select`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `maxfdp1` | `int` | Число на единицу больше максимального дескриптора, проверяемого select. † |
| `readset` | `@fd_set` | Набор сокетов для проверки готовности чтения, заменяемый готовым подмножеством. † |
| `writeset` | `@fd_set` | Набор сокетов для проверки готовности записи, заменяемый готовым подмножеством. † |
| `exceptset` | `@fd_set` | Набор сокетов для проверки исключительных условий, заменяемый готовым подмножеством. † |
| `timeout` | `@struct_timeval` | Предельное ожидание select, выраженное в секундах и микросекундах. † |

**Тип результата LMX:** `int`.

```c
int lwip_select ( int maxfdp1 , fd_set * readset , fd_set * writeset , fd_set * exceptset , struct timeval * timeout )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_select`](../net.lm2#L19730):**

```lm2
net\lwip\lwip_select(input_maxfdp1 input_readset input_writeset input_exceptset input_timeout)
```

Источник: [sockets.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-619) · [Адаптер LMX: net.lm2:19717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19717)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_504f36a5299bb072"></a>
## `lwip_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `dataptr` | `const: @` | Исходные байты для передачи через сокет; векторная форма содержит исходные участки. † |
| `size` | `size_t` | Число исходных байтов для передачи. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_send ( int s , const void * dataptr , size_t size , int flags )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_send`](../net.lm2#L19528):**

```lm2
net\lwip\lwip_send(input_s input_dataptr input_size input_flags)
```

Источник: [sockets.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-611) · [Адаптер LMX: net.lm2:19516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f502b3f3d3b12b87"></a>
## `lwip_sendmsg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `message` | `const: @struct_msghdr` | Дескриптор отправляемого сообщения с исходными буферами, адресом назначения и служебными данными. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_sendmsg ( int s , const struct msghdr * message , int flags )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_sendmsg`](../net.lm2#L19691):**

```lm2
net\lwip\lwip_sendmsg(input_s input_message input_flags)
```

Источник: [sockets.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-612) · [Адаптер LMX: net.lm2:19680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19680)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_06429e1c8fe0a337"></a>
## `lwip_sendto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `dataptr` | `const: @` | Исходные байты для передачи через сокет; векторная форма содержит исходные участки. † |
| `size` | `size_t` | Число исходных байтов для передачи. † |
| `flags` | `int` | Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны. † |
| `to` | `const: @struct_sockaddr` | Адрес назначения исходящей датаграммы. † |
| `tolen` | `socklen_t` | Длина или размер данных, на которые ссылается `to`. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_sendto ( int s , const void * dataptr , size_t size , int flags , const struct sockaddr * to , socklen_t tolen )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_sendto`](../net.lm2#L19549):**

```lm2
net\lwip\lwip_sendto(input_s input_dataptr input_size input_flags input_to input_tolen)
```

Источник: [sockets.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-613) · [Адаптер LMX: net.lm2:19533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19533)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ae3b5af86fc8cb70"></a>
## `lwip_setsockopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `level` | `int` | Уровень протокола, на котором трактуется параметр сокета. † |
| `optname` | `int` | Идентификатор запрашиваемого или настраиваемого параметра сокета. † |
| `optval` | `const: @` | Новое значение выбранного параметра сокета. † |
| `optlen` | `socklen_t` | Размер переданного значения параметра сокета в байтах. † |

**Тип результата LMX:** `int`.

```c
int lwip_setsockopt ( int s , int level , int optname , const void * optval , socklen_t optlen )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_setsockopt`](../net.lm2#L19567):**

```lm2
net\lwip\lwip_setsockopt(input_s input_level input_optname input_optval input_optlen)
```

Источник: [sockets.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-601) · [Адаптер LMX: net.lm2:19554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19554)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4258e281f542a082"></a>
## `lwip_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `how` | `int` | Отключаемое направление обмена: приём, передача или оба. † |

**Тип результата LMX:** `int`.

```c
int lwip_shutdown ( int s , int how )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_shutdown`](../net.lm2#L19060):**

```lm2
net\lwip\lwip_shutdown(input_s input_how)
```

Источник: [sockets.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:19053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19053)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_076d648319c28b5f"></a>
## `lwip_socket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `domain` | `int` | Семейство адресов нового сокета, например IPv4 или IPv6. † |
| `type` | `int` | Тип обмена сокета, например потоковый или датаграммный. † |
| `protocol` | `int` | Номер протокола, выбирающий транспорт в выбранном семействе и типе сокета. † |

**Тип результата LMX:** `int`.

```c
int lwip_socket ( int domain , int type , int protocol )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_socket`](../net.lm2#L19016):**

```lm2
net\lwip\lwip_socket(input_domain input_type input_protocol)
```

Источник: [sockets.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-615) · [Адаптер LMX: net.lm2:19007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19007)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_8ef6492aa7989f4b"></a>
## `lwip_socket_thread_cleanup`

LWIP_NETCONN_SEM_PER_THREAD==1: уничтожить локальный semaphore thread

### Аргументы

Без аргументов.

```c
void lwip_socket_thread_cleanup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`lwip_socket_thread_cleanup`](../net.lm2#L23672):**

```lm2
net\lwip\lwip_socket_thread_cleanup()
```

Источник: [sockets.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-549) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_22a2ca29edd13188"></a>
## `lwip_socket_thread_init`

LWIP_NETCONN_SEM_PER_THREAD==1: Инициализация локального semaphore thread

### Аргументы

Без аргументов.

```c
void lwip_socket_thread_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`lwip_socket_thread_init`](../net.lm2#L23678):**

```lm2
net\lwip\lwip_socket_thread_init()
```

Источник: [sockets.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1e67ba3633783fca"></a>
## `lwip_strerr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `err_t` | Код ошибки lwIP для преобразования в errno либо диагностическую строку. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * lwip_strerr ( err_t err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`lwip_strerr`](../net.lm2#L18983):**

```lm2
net\lwip\lwip_strerr(input_err)
```

Источник: [err.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ferr.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:18978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18978)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_94ca03ca4947524c"></a>
## `lwip_stricmp`

Это может быть #определено для stricmp() или strcasecmp() в зависимости от вашей платформы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const: @char` | Одна из двух строк, сравниваемых без учёта регистра. † |
| `str2` | `const: @char` | Одна из двух строк, сравниваемых без учёта регистра. † |

**Тип результата LMX:** `int`.

```c
int lwip_stricmp ( const char * str1 , const char * str2 )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_stricmp`](../net.lm2#L18842):**

```lm2
net\lwip\lwip_stricmp(input_str1 input_str2)
```

<a id="worked-capi_94ca03ca4947524c"></a>
**Пример на LMX · `lwip_stricmp`**

Сравним имена узлов Example.ORG и example.org без учёта регистра латинских букв.

```lm2
int: order := net\lwip\lwip_stricmp(host canonical)
int: sameHost := order = 0
```

При разном регистре букв имена всё равно совпадают.

**Реализация C:** [def.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-151)

Источник: [def.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-140) · [Адаптер LMX: net.lm2:18834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18834) · [def.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:18834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18834) · [def.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-140) · [Адаптер LMX: net.lm2:18834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18834)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_77649a155705ca9a"></a>
## `lwip_strnicmp`

Это может быть #определено для strnicmp() или strncasecmp() в зависимости от вашей платформы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const: @char` | Одна из двух строк, сравниваемых без учёта регистра. † |
| `str2` | `const: @char` | Одна из двух строк, сравниваемых без учёта регистра. † |
| `len` | `size_t` | Максимальное число сравниваемых байтов строк. † |

**Тип результата LMX:** `int`.

```c
int lwip_strnicmp ( const char * str1 , const char * str2 , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`lwip_strnicmp`](../net.lm2#L19208):**

```lm2
net\lwip\lwip_strnicmp(input_str1 input_str2 input_len)
```

**Реализация C:** [def.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-186)

Источник: [def.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:19198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19198) · [def.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:19198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19198) · [def.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:19198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19198)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b7f012a70b2ead63"></a>
## `lwip_strnistr`

Это может быть #определено для strnistr() в зависимости от вашей платформы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Текстовый буфер для поиска подстроки. † |
| `token` | `const: @char` | Подстрока для поиска в ограниченном тексте. † |
| `n` | `size_t` | Максимальное число проверяемых байтов исходного буфера. † |

**Тип результата LMX:** `@char`.

```c
char * lwip_strnistr ( const char * buffer , const char * token , size_t n )
```

**Нативный результат:** `char *`.

**Форма вызова [`lwip_strnistr`](../net.lm2#L19186):**

```lm2
net\lwip\lwip_strnistr(input_buffer input_token input_n)
```

**Реализация C:** [def.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-128)

Источник: [def.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-148) · [Адаптер LMX: net.lm2:19176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176) · [def.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-149) · [Адаптер LMX: net.lm2:19176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176) · [def.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-148) · [Адаптер LMX: net.lm2:19176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_53dca5ee3d28554f"></a>
## `lwip_strnstr`

Это может быть #определено для strnstr() в зависимости от вашей платформы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @char` | Текстовый буфер для поиска подстроки. † |
| `token` | `const: @char` | Подстрока для поиска в ограниченном тексте. † |
| `n` | `size_t` | Максимальное число проверяемых байтов исходного буфера. † |

**Тип результата LMX:** `@char`.

```c
char * lwip_strnstr ( const char * buffer , const char * token , size_t n )
```

**Нативный результат:** `char *`.

**Форма вызова [`lwip_strnstr`](../net.lm2#L19194):**

```lm2
net\lwip\lwip_strnstr(input_buffer input_token input_n)
```

**Реализация C:** [def.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=ru#line-105)

Источник: [def.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:19176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176) · [def.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:19176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176) · [def.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:19176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9706fc665dbc48fd"></a>
## `lwip_tcp_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `@` | Прикладной контекст обработчика, связанный с управляющим блоком TCP. † |
| `pcb` | `@struct_tcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `arg3` | `enum_lwip_event` | Вид события TCP, определяющий смысл события обработчика. † |
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `size` | `u16_t` | Число байтов, связанных с событием TCP, например подтверждённых отправленных данных. † |
| `err` | `err_t` | Состояние или ошибка lwIP, связанные с данным событием TCP. † |

**Тип результата LMX:** `err_t`.

```c
err_t lwip_tcp_event ( void * arg , struct tcp_pcb * pcb , enum lwip_event , struct pbuf * p , u16_t size , err_t err )
```

**Нативный результат:** `err_t`.

**Форма вызова [`lwip_tcp_event`](../net.lm2#L19917):**

```lm2
net\lwip\lwip_tcp_event(input_arg input_pcb input_arg3 input_p input_size input_err)
```

Источник: [tcp.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-402) · [Адаптер LMX: net.lm2:19902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19902)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fe2da290ed32a205"></a>
## `lwip_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `dataptr` | `const: @` | Исходные байты для передачи через сокет; векторная форма содержит исходные участки. † |
| `size` | `size_t` | Число исходных байтов для передачи. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_write ( int s , const void * dataptr , size_t size )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_write`](../net.lm2#L19511):**

```lm2
net\lwip\lwip_write(input_s input_dataptr input_size)
```

Источник: [sockets.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-616) · [Адаптер LMX: net.lm2:19502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19502)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_631f8ea62e29d528"></a>
## `lwip_writev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `int` | Дескриптор сокета, над которым выполняется сетевая операция. † |
| `iov` | `const: @struct_iovec` | Вектор исходных буферов данных сокета для отправки. † |
| `iovcnt` | `int` | Число участков буфера в векторе разнесённого ввода-вывода. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t lwip_writev ( int s , const struct iovec * iov , int iovcnt )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`lwip_writev`](../net.lm2#L19675):**

```lm2
net\lwip\lwip_writev(input_s input_iov input_iovcnt)
```

Источник: [sockets.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=ru#line-617) · [Адаптер LMX: net.lm2:19659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19659)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c6d6a60caddff84e"></a>
## `mem_calloc`

Непрерывно выделяет достаточно места для object-счетчиков, размер каждого из которых составляет byte memory, и возвращает pointer на выделенную memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `mem_size_t` | количество object для размещения |
| `size` | `mem_size_t` | размер object для выделения |

**Тип результата LMX:** `@`.

```c
void * mem_calloc ( mem_size_t count , mem_size_t size )
```

**Результат:** pointer на выделенную memory/pointer NULL в случае ошибки

**Форма вызова [`mem_calloc`](../net.lm2#L19125):**

```lm2
net\lwip\mem_calloc(input_count input_size)
```

<a id="worked-capi_c6d6a60caddff84e"></a>
**Пример на LMX · `mem_calloc`**

Сохраним адрес, возвращённый `mem_calloc`, и проверим его перед обращением к данным.

```lm2
@: address := net\lwip\mem_calloc(count size)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Выделенная memory заполняется byte нулевого значения.

</details>

**Реализация C — варианты исходников:** [mem.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-969) · [mem.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-986)

Источник: [mem.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-975) · [mem.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:19115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19115)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_439a7381a42e9d3b"></a>
## `mem_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@` | Pointer, полученный от предыдущего вызова mem_malloc(). |

```c
void mem_free ( void * mem )
```

**Нативный результат:** `void`.

**Форма вызова [`mem_free`](../net.lm2#L23828):**

```lm2
net\lwip\mem_free(input_mem)
```

**Реализация C — варианты исходников:** [mem.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-215) · [mem.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-295) · [mem.c:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-604)

Источник: [mem.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:23824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23824) · [mem.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-212)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e4f0f881c014efef"></a>
## `mem_free_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@` | Выделение кучи для освобождения через механизм обработчиков потока TCP/IP. † |

**Тип результата LMX:** `err_t`.

```c
err_t mem_free_callback ( void * m )
```

**Нативный результат:** `err_t`.

**Форма вызова [`mem_free_callback`](../net.lm2#L23820):**

```lm2
net\lwip\mem_free_callback(input_m)
```

Источник: [tcpip.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-97) · [Адаптер LMX: net.lm2:23815](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23815)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a865ab7c4b82827b"></a>
## `mem_init`

### Аргументы

Без аргументов.

```c
void mem_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`mem_init`](../net.lm2#L23683):**

```lm2
net\lwip\mem_init()
```

**Реализация C — варианты исходников:** [mem.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-161) · [mem.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-503)

Источник: [mem.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_cbe7736a80237456"></a>
## `mem_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `mem_size_t` | Минимальный размер запрашиваемого block, в байтах. |

**Тип результата LMX:** `@`.

```c
void * mem_malloc ( mem_size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`mem_malloc`](../net.lm2#L19134):**

```lm2
net\lwip\mem_malloc(input_size)
```

**Реализация C — варианты исходников:** [mem.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-194) · [mem.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-238) · [mem.c:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-818)

Источник: [mem.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:19129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19129) · [mem.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-188)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1643c0af6b43b612"></a>
## `mem_trim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@` | Pointer на memory, выделенную mem_malloc, размер которой требуется уменьшить. |
| `size` | `mem_size_t` | Требуемый размер после уменьшения; не должен превышать прежний размер. |

**Тип результата LMX:** `@`.

```c
void * mem_trim ( void * mem , mem_size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`mem_trim`](../net.lm2#L19897):**

```lm2
net\lwip\mem_trim(input_mem input_size)
```

**Реализация C — варианты исходников:** [mem.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-170) · [mem.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-686)

Источник: [mem.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmem.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:19890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19890) · [mem.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-678) · [mem.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmem.c&lang=ru#line-679)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1ee5a71cf5d3ada7"></a>
## `memp_free`

Поместите элемент обратно в его пул.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `memp_t` | бассейн, куда положить память |
| `mem` | `@` | элемент memp для освобождения |

```c
void memp_free ( memp_t type , void * mem )
```

**Нативный результат:** `void`.

**Форма вызова [`memp_free`](../net.lm2#L19806):**

```lm2
net\lwip\memp_free(input_type input_mem)
```

**Реализация C:** [memp.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-420)

Источник: [memp.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-413) · [memp.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-149) · [Адаптер LMX: net.lm2:19799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19799)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0752c30bcd369819"></a>
## `memp_init`

Инициализирует встроенные пулы lwIP. Связанные function: memp_malloc, memp_free

### Аргументы

Без аргументов.

```c
void memp_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`memp_init`](../net.lm2#L23689):**

```lm2
net\lwip\memp_init()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вырезает memp_memory в связанные списки для каждого type пула.

</details>

**Реализация C:** [memp.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-224)

Источник: [memp.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-217) · [memp.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3c6ce8233a3e4a1c"></a>
## `memp_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `memp_t` | Категория пула lwIP с фиксированным размером, из которого выделяется элемент. † |

**Тип результата LMX:** `@`.

```c
void * memp_malloc ( memp_t type )
```

**Нативный результат:** `void *`.

**Форма вызова [`memp_malloc`](../net.lm2#L19154):**

```lm2
net\lwip\memp_malloc(input_type)
```

Источник: [memp.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-147) · [Адаптер LMX: net.lm2:19149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19149)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c34b2a1a395fafed"></a>
## `memp_malloc_fn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `memp_t` | Категория пула lwIP с фиксированным размером, из которого выделяется элемент. † |
| `file` | `const: @char` | Имя исходного файла, записываемое для диагностики выделения памяти. † |
| `line` | `const: int` | Номер строки исходника, записываемый для диагностики выделения памяти. † |

**Тип результата LMX:** `@`.

```c
void * memp_malloc_fn ( memp_t type , const char * file , const int line )
```

**Нативный результат:** `void *`.

**Форма вызова [`memp_malloc_fn`](../net.lm2#L19794):**

```lm2
net\lwip\memp_malloc_fn(input_type input_file input_line)
```

**Реализация C:** [memp.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fmemp.c&lang=ru#line-339)

Источник: [memp.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmemp.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:19785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19785)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_aa863d246e086e7f"></a>
## `mib2_add_arp_entry`

ARP (для atTable и ipNetToMediaTable)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `ip` | `@ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

```c
void mib2_add_arp_entry ( struct netif * ni , ip4_addr_t * ip )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_add_arp_entry`](../net.lm2#L21289):**

```lm2
net\lwip\mib2_add_arp_entry(input_ni input_ip)
```

Источник: [snmp.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:21282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21282) · [snmp.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-151) · [Адаптер LMX: net.lm2:21282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21282)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5203b0521c95e3d5"></a>
## `mib2_add_ip4`

IP

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void mib2_add_ip4 ( struct netif * ni )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_add_ip4`](../net.lm2#L24455):**

```lm2
net\lwip\mib2_add_ip4(input_ni)
```

Источник: [snmp.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-158) · [Адаптер LMX: net.lm2:24450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24450) · [snmp.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-160) · [Адаптер LMX: net.lm2:24450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e6d254a3a5081903"></a>
## `mib2_add_route_ip4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dflt` | `u8_t` | Признак представления маршрута IPv4 по умолчанию записью MIB-II. † |
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void mib2_add_route_ip4 ( u8_t dflt , struct netif * ni )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_add_route_ip4`](../net.lm2#L23345):**

```lm2
net\lwip\mib2_add_route_ip4(input_dflt input_ni)
```

Источник: [snmp.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:23339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23339)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_90ed24bc31f6ab2f"></a>
## `mib2_netif_added`

сетевой интерфейс

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void mib2_netif_added ( struct netif * ni )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_netif_added`](../net.lm2#L24461):**

```lm2
net\lwip\mib2_netif_added(input_ni)
```

Источник: [snmp.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:24450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24450) · [snmp.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-146) · [Адаптер LMX: net.lm2:24450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fc288ed8a8dcc284"></a>
## `mib2_netif_removed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void mib2_netif_removed ( struct netif * ni )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_netif_removed`](../net.lm2#L24466):**

```lm2
net\lwip\mib2_netif_removed(input_ni)
```

Источник: [snmp.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-147) · [Адаптер LMX: net.lm2:24450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c3224574f1cf001d"></a>
## `mib2_remove_arp_entry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `ip` | `@ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

```c
void mib2_remove_arp_entry ( struct netif * ni , ip4_addr_t * ip )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_remove_arp_entry`](../net.lm2#L21295):**

```lm2
net\lwip\mib2_remove_arp_entry(input_ni input_ip)
```

Источник: [snmp.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-152) · [Адаптер LMX: net.lm2:21282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21282)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5933a92fa3dff48f"></a>
## `mib2_remove_ip4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void mib2_remove_ip4 ( struct netif * ni )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_remove_ip4`](../net.lm2#L24471):**

```lm2
net\lwip\mib2_remove_ip4(input_ni)
```

Источник: [snmp.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-161) · [Адаптер LMX: net.lm2:24450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5d64d18566764310"></a>
## `mib2_remove_route_ip4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dflt` | `u8_t` | Признак представления маршрута IPv4 по умолчанию записью MIB-II. † |
| `ni` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void mib2_remove_route_ip4 ( u8_t dflt , struct netif * ni )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_remove_route_ip4`](../net.lm2#L23351):**

```lm2
net\lwip\mib2_remove_route_ip4(input_dflt input_ni)
```

Источник: [snmp.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-163) · [Адаптер LMX: net.lm2:23339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23339)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f3cb358d030f7da6"></a>
## `mib2_udp_bind`

UDP

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

```c
void mib2_udp_bind ( struct udp_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_udp_bind`](../net.lm2#L24679):**

```lm2
net\lwip\mib2_udp_bind(input_pcb)
```

Источник: [snmp.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-166) · [Адаптер LMX: net.lm2:24674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24674) · [snmp.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-168) · [Адаптер LMX: net.lm2:24674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24674)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_28ae781bea111340"></a>
## `mib2_udp_unbind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |

```c
void mib2_udp_unbind ( struct udp_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`mib2_udp_unbind`](../net.lm2#L24684):**

```lm2
net\lwip\mib2_udp_unbind(input_pcb)
```

Источник: [snmp.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsnmp.h&lang=ru#line-169) · [Адаптер LMX: net.lm2:24674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24674)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_33f510e43b8bd59b"></a>
## `mld6_input`

Обработать входное сообщение MLD. Вызывается icmp6_input.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | packet mld, p->payload, указывающая на заголовок icmpv6 |
| `inp` | `@struct_netif` | нетиф, на котором был получен этот packet |

```c
void mld6_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`mld6_input`](../net.lm2#L22014):**

```lm2
net\lwip\mld6_input(input_p input_inp)
```

**Реализация C:** [mld6.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-227)

Источник: [mld6.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-220) · [mld6.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:21993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_25a4cb7da8e8634f"></a>
## `mld6_joingroup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `srcaddr` | `const: @ip6_addr_t` | ipv6-адрес (зонированный) сетевого интерфейса, который должен присоединиться к новой группе. Если IP6_ADDR_ANY6, присоединяйтесь ко всем нетифам. |
| `groupaddr` | `const: @ip6_addr_t` | IPv6-адрес группы, к которой нужно присоединиться (возможно, но не обязательно зонированной) |

**Тип результата LMX:** `err_t`.

```c
err_t mld6_joingroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена к сети, err_t в противном случае.

**Форма вызова [`mld6_joingroup`](../net.lm2#L23975):**

```lm2
net\lwip\mld6_joingroup(input_srcaddr input_groupaddr)
```

**Реализация C:** [mld6.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-315)

Источник: [mld6.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-299) · [mld6.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:23966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23966)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3f07cbc5eea1ae07"></a>
## `mld6_joingroup_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, который должен присоединиться к новой группе. |
| `groupaddr` | `const: @ip6_addr_t` | IPv6-адрес группы, к которой нужно присоединиться (возможно, но не обязательно зонированной) |

**Тип результата LMX:** `err_t`.

```c
err_t mld6_joingroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена по сети, err_t в противном случае.

**Форма вызова [`mld6_joingroup_netif`](../net.lm2#L21229):**

```lm2
net\lwip\mld6_joingroup_netif(input_netif input_groupaddr)
```

**Реализация C:** [mld6.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-347)

Источник: [mld6.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-337) · [mld6.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-81) · [Адаптер LMX: net.lm2:21221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2e7a79f70ca23a16"></a>
## `mld6_leavegroup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `srcaddr` | `const: @ip6_addr_t` | ipv6-адрес (зонированный) сетевого интерфейса, который должен выйти из группы. Если IP6_ADDR_ANY6, оставить на всех нетифах |
| `groupaddr` | `const: @ip6_addr_t` | ipv6-адрес группы, которую нужно покинуть (возможно, но не обязательно зонированной) |

**Тип результата LMX:** `err_t`.

```c
err_t mld6_leavegroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в сети, err_t в противном случае.

**Форма вызова [`mld6_leavegroup`](../net.lm2#L23983):**

```lm2
net\lwip\mld6_leavegroup(input_srcaddr input_groupaddr)
```

**Реализация C:** [mld6.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-404)

Источник: [mld6.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-391) · [mld6.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:23966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23966)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d8fc0866c21dde92"></a>
## `mld6_leavegroup_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, который должен выйти из группы. |
| `groupaddr` | `const: @ip6_addr_t` | ipv6-адрес группы, которую нужно покинуть (возможно, но не обязательно зонированной) |

**Тип результата LMX:** `err_t`.

```c
err_t mld6_leavegroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в нетифе, err_t в противном случае.

**Форма вызова [`mld6_leavegroup_netif`](../net.lm2#L21236):**

```lm2
net\lwip\mld6_leavegroup_netif(input_netif input_groupaddr)
```

**Реализация C:** [mld6.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-437)

Источник: [mld6.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-427) · [mld6.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:21221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_cae7d0d9a52cc2b7"></a>
## `mld6_lookfor_group`

Найдите группу, к которой присоединились в нетифе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ifp` | `@struct_netif` | сетевой интерфейс, который нужно искать |
| `addr` | `const: @ip6_addr_t` | групповой IPv6-адрес для поиска |

**Тип результата LMX:** `@struct_mld_group`.

```c
struct mld_group * mld6_lookfor_group ( struct netif * ifp , const ip6_addr_t * addr )
```

**Результат:** структура mld_group*, если группа найдена, NULL, если группа не найдена.

**Форма вызова [`mld6_lookfor_group`](../net.lm2#L21205):**

```lm2
net\lwip\mld6_lookfor_group(input_ifp input_addr)
```

**Реализация C:** [mld6.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-144)

Источник: [mld6.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-135) · [mld6.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:21196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ba9da664485343fd"></a>
## `mld6_report_groups`

Сообщить о членстве в MLD для этого интерфейса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором сообщается о членстве в MLD |

```c
void mld6_report_groups ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`mld6_report_groups`](../net.lm2#L24396):**

```lm2
net\lwip\mld6_report_groups(input_netif)
```

**Реализация C:** [mld6.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-125)

Источник: [mld6.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-119) · [mld6.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f7fe6660942bc19f"></a>
## `mld6_stop`

Остановить обработку MLD на интерфейсе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, на котором останавливается обработка MLD |

**Тип результата LMX:** `err_t`.

```c
err_t mld6_stop ( struct netif * netif )
```

**Нативный результат:** `err_t`.

**Форма вызова [`mld6_stop`](../net.lm2#L24302):**

```lm2
net\lwip\mld6_stop(input_netif)
```

**Реализация C:** [mld6.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-96)

Источник: [mld6.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-90) · [mld6.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:24248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_960fc2472e5436cd"></a>
## `mld6_tmr`

Периодический таймер для обработки MLD. Должен вызываться каждые MLD6_TMR_INTERVAL миллисекунды (100).

### Аргументы

Без аргументов.

```c
void mld6_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`mld6_tmr`](../net.lm2#L23695):**

```lm2
net\lwip\mld6_tmr()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Когда срок действия member, задерживающего членство, истекает, отправляется отчет о членстве.

</details>

**Реализация C:** [mld6.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-496)

Источник: [mld6.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fmld6.c&lang=ru#line-489) · [mld6.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fmld6.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0077a721975b5bef"></a>
## `nd6_adjust_mld_membership`

Состояние записи локального адреса IPv6 скоро изменится. При необходимости присоединитесь к группе многоадресной рассылки запрошенного узла для данного адреса или покиньте ее.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Нетиф, которому принадлежит адрес. |
| `addr_idx` | `s8_t` | index адреса. |
| `new_state` | `u8_t` | Новое состояние адреса (IP6_ADDR_). |

```c
void nd6_adjust_mld_membership ( struct netif * netif , s8_t addr_idx , u8_t new_state )
```

**Нативный результат:** `void`.

**Форма вызова [`nd6_adjust_mld_membership`](../net.lm2#L21496):**

```lm2
net\lwip\nd6_adjust_mld_membership(input_netif input_addr_idx input_new_state)
```

**Реализация C:** [nd6.c:2455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2455)

Источник: [nd6.c:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2446) · [nd6.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:21486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_de31049dae22e6e2"></a>
## `nd6_cleanup_netif`

Удалите все префиксы, neighbor_cache и записи маршрутизатора указанного netif.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | указывает на сетевой интерфейс |

```c
void nd6_cleanup_netif ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`nd6_cleanup_netif`](../net.lm2#L24402):**

```lm2
net\lwip\nd6_cleanup_netif(input_netif)
```

**Реализация C:** [nd6.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2418)

Источник: [nd6.c:2412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2412) · [nd6.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b4a0d16f3bf0ad06"></a>
## `nd6_clear_destination_cache`

Очистите cache назначения.

### Аргументы

Без аргументов.

```c
void nd6_clear_destination_cache ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`nd6_clear_destination_cache`](../net.lm2#L23701):**

```lm2
net\lwip\nd6_clear_destination_cache()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта операция может потребоваться для обеспечения согласованности в свете изменения локальных address и/или использования перехватчика шлюза.

</details>

**Реализация C:** [nd6.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1654)

Источник: [nd6.c:1647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1647) · [nd6.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b1a9f029ea1ca89b"></a>
## `nd6_find_route`

Найдите объявленный маршрутизатором маршрут до заданного пункта назначения. Этот маршрут может основываться на префиксе on-link или маршрутизаторе по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip6addr` | `const: @ip6_addr_t` | IPv6-адрес назначения |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * nd6_find_route ( const ip6_addr_t * ip6addr )
```

**Результат:** netif, который будет использоваться для назначения, или NULL, если ничего не найдено.

**Форма вызова [`nd6_find_route`](../net.lm2#L23935):**

```lm2
net\lwip\nd6_find_route(input_ip6addr)
```

<a id="worked-capi_b1a9f029ea1ca89b"></a>
**Пример на LMX · `nd6_find_route`**

Сохраним адрес, возвращённый `nd6_find_route`, и проверим его перед обращением к данным.

```lm2
@net\lwip\struct_netif: address := net\lwip\nd6_find_route(ip6addr)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Если подходящий маршрут найден, возвращаемый netif гарантированно будет в подходящем состоянии (работает, установлено соединение) для использования для передачи packet.

</details>

**Реализация C:** [nd6.c:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1783)

Источник: [nd6.c:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-1772) · [nd6.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:23927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23927)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_dfdea0c0b621b850"></a>
## `nd6_get_destination_mtu`

Получите путь MTU для пункта назначения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip6addr` | `const: @ip6_addr_t` | адрес назначения |
| `netif` | `@struct_netif` | netif, на который будет отправлен packet |

**Тип результата LMX:** `u16_t`.

```c
u16_t nd6_get_destination_mtu ( const ip6_addr_t * ip6addr , struct netif * netif )
```

**Результат:** Путь MTU, если он известен, или MTU по умолчанию для netif.

**Форма вызова [`nd6_get_destination_mtu`](../net.lm2#L20070):**

```lm2
net\lwip\nd6_get_destination_mtu(input_ip6addr input_netif)
```

**Реализация C:** [nd6.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2340)

Источник: [nd6.c:2332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2332) · [nd6.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:20061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20061)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7f5410867428691d"></a>
## `nd6_get_next_hop_addr_or_queue`

packet должен быть передан в определенный пункт назначения IPv6 на определенном интерфейсе. Проверьте, сможем ли мы найти аппаратный адрес следующего перехода, который будет использоваться для packet. Если да, сообщите аппаратный адрес вызывающему абоненту, который должен использовать его для немедленной отправки packet. В противном случае поставьте packet в очередь для последующей передачи, проверяя аппаратный адрес, если это возможно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Сетевой интерфейс lwIP, на который будет отправлен packet IP. |
| `q` | `@struct_pbuf` | Pbuf(ы), содержащие packet IP для отправки. |
| `ip6addr` | `const: @ip6_addr_t` | IPv6-адрес назначения packet. |
| `hwaddrp` | `const: @@u8_t` | В случае успеха заполняется pointer на адрес HW или NULL (это означает, что packet помещен в очередь). |

**Тип результата LMX:** `err_t`.

```c
err_t nd6_get_next_hop_addr_or_queue ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr , const u8_t * * hwaddrp )
```

**Результат:** - ERR_OK в случае успеха, ERR_RTE, если для packet не найден маршрут, или ERR_MEM, если нехватка memory вообще запрещает отправку packet.

**Форма вызова [`nd6_get_next_hop_addr_or_queue`](../net.lm2#L21448):**

```lm2
net\lwip\nd6_get_next_hop_addr_or_queue(input_netif input_q input_ip6addr input_hwaddrp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Таким образом, эта function возвращает один из трех возможных результатов:

- ERR_OK с кодом, отличным от NULL 'hwaddrp': , вызывающий абонент должен отправить packet сейчас.
- ERR_OK с NULL 'hwaddrp':  — packet поставлен в очередь на позднее время.
- не ERR_OK: что-то пошло не так; переслать ошибку вверх по stack.

</details>

**Реализация C:** [nd6.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2299)

Источник: [nd6.c:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2276) · [nd6.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:21430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21430)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c243659f5a6a242d"></a>
## `nd6_input`

Обработать входящее сообщение об обнаружении соседа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | nd packet, p->payload, указывающая на заголовок icmpv6 |
| `inp` | `@struct_netif` | нетиф, на котором был получен этот packet |

```c
void nd6_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`nd6_input`](../net.lm2#L22021):**

```lm2
net\lwip\nd6_input(input_p input_inp)
```

**Реализация C:** [nd6.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-342)

Источник: [nd6.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-335) · [nd6.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-70) · [Адаптер LMX: net.lm2:21993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c9410607e4a10e11"></a>
## `nd6_reachability_hint`

Предоставьте процессу обнаружения соседей подсказку о том, что пункт назначения доступен. Вызывается tcp_receive при получении или отправке ACK (согласно RFC). Это полезно, чтобы избежать отправки сообщений NS каждые 30 секунд.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip6addr` | `const: @ip6_addr_t` | адрес назначения, который, как известно, доступен по протоколу верхнего уровня (TCP) |

```c
void nd6_reachability_hint ( const ip6_addr_t * ip6addr )
```

**Нативный результат:** `void`.

**Форма вызова [`nd6_reachability_hint`](../net.lm2#L23946):**

```lm2
net\lwip\nd6_reachability_hint(input_ip6addr)
```

**Реализация C:** [nd6.c:2372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2372)

Источник: [nd6.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2362) · [nd6.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:23939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23939)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_42ce915fb24ba7f1"></a>
## `nd6_restart_netif`

Netif был добавлен, настроен или повторно подключен (подключение)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void nd6_restart_netif ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`nd6_restart_netif`](../net.lm2#L24408):**

```lm2
net\lwip\nd6_restart_netif(input_netif)
```

**Реализация C:** [nd6.c:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2482)

Источник: [nd6.c:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-2480) · [nd6.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_db79dd845028272f"></a>
## `nd6_tmr`

Периодический таймер для function обнаружения соседей:

### Аргументы

Без аргументов.

```c
void nd6_tmr ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`nd6_tmr`](../net.lm2#L23707):**

```lm2
net\lwip\nd6_tmr()
```

<details>
<summary>Подробности из документации библиотеки</summary>

- Обновление состояний доступности соседей.
- Обновление возраста записей cache назначения.
- Обновление таймеров аннулирования маршрутизаторов по умолчанию и префиксов каналов.
- Обновление lifetime наших address
- Выполните обнаружение дубликатов address (DAD) для наших address.
- Отправка запросов маршрутизатора

</details>

**Реализация C:** [nd6.c:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-988)

Источник: [nd6.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=ru#line-977) · [nd6.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7bd11d13b0541704"></a>
## `netbuf_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |
| `size` | `u16_t` | Вместимость полезных данных сетевого буфера в байтах для выделения. † |

**Тип результата LMX:** `@`.

```c
void * netbuf_alloc ( struct netbuf * buf , u16_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`netbuf_alloc`](../net.lm2#L20635):**

```lm2
net\lwip\netbuf_alloc(input_buf input_size)
```

Источник: [netbuf.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:20628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20628)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_eca6672811c8f4e1"></a>
## `netbuf_chain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `head` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |
| `tail` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

```c
void netbuf_chain ( struct netbuf * head , struct netbuf * tail )
```

**Нативный результат:** `void`.

**Форма вызова [`netbuf_chain`](../net.lm2#L24205):**

```lm2
net\lwip\netbuf_chain(input_head input_tail)
```

Источник: [netbuf.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:24199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24199)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_962fee5476d1c7ff"></a>
## `netbuf_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |
| `dataptr` | `@@` | Принимает адрес текущего участка полезных данных сетевого буфера. † |
| `len` | `@u16_t` | Принимает длину текущего участка полезных данных сетевого буфера в байтах. † |

**Тип результата LMX:** `err_t`.

```c
err_t netbuf_data ( struct netbuf * buf , void * * dataptr , u16_t * len )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netbuf_data`](../net.lm2#L20623):**

```lm2
net\lwip\netbuf_data(input_buf input_dataptr input_len)
```

Источник: [netbuf.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:20614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20614)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b6580e29311a747d"></a>
## `netbuf_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

```c
void netbuf_delete ( struct netbuf * buf )
```

**Нативный результат:** `void`.

**Форма вызова [`netbuf_delete`](../net.lm2#L24185):**

```lm2
net\lwip\netbuf_delete(input_buf)
```

Источник: [netbuf.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-75) · [Адаптер LMX: net.lm2:24181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24181)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_075ad22dedd9fce6"></a>
## `netbuf_first`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

```c
void netbuf_first ( struct netbuf * buf )
```

**Нативный результат:** `void`.

**Форма вызова [`netbuf_first`](../net.lm2#L24190):**

```lm2
net\lwip\netbuf_first(input_buf)
```

Источник: [netbuf.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:24181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24181)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3d15ad666277e384"></a>
## `netbuf_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

```c
void netbuf_free ( struct netbuf * buf )
```

**Нативный результат:** `void`.

**Форма вызова [`netbuf_free`](../net.lm2#L24195):**

```lm2
net\lwip\netbuf_free(input_buf)
```

Источник: [netbuf.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:24181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24181)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f21d2c06975cb73a"></a>
## `netbuf_new`

function сетевого buffer:

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_netbuf`.

```c
struct netbuf * netbuf_new ( void )
```

**Нативный результат:** `struct netbuf *`.

**Форма вызова [`netbuf_new`](../net.lm2#L23511):**

```lm2
net\lwip\netbuf_new()
```

Источник: [netbuf.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:23505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23505) · [netbuf.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-74) · [Адаптер LMX: net.lm2:23505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23505)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ec275e8d8faa3d80"></a>
## `netbuf_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

**Тип результата LMX:** `s8_t`.

```c
s8_t netbuf_next ( struct netbuf * buf )
```

**Нативный результат:** `s8_t`.

**Форма вызова [`netbuf_next`](../net.lm2#L24177):**

```lm2
net\lwip\netbuf_next(input_buf)
```

Источник: [netbuf.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:24172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f685b13f3d0e5a82"></a>
## `netbuf_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |
| `dataptr` | `const: @` | Внешние байты полезных данных, на которые ссылается сетевой буфер. † |
| `size` | `u16_t` | Длина указанных полезных данных сети в байтах. † |

**Тип результата LMX:** `err_t`.

```c
err_t netbuf_ref ( struct netbuf * buf , const void * dataptr , u16_t size )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netbuf_ref`](../net.lm2#L20609):**

```lm2
net\lwip\netbuf_ref(input_buf input_dataptr input_size)
```

Источник: [netbuf.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetbuf.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:20600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20600)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6bee189543bb6e9f"></a>
## `netconn_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `new_conn` | `@@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_accept ( struct netconn * conn , struct netconn * * new_conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_accept`](../net.lm2#L20769):**

```lm2
net\lwip\netconn_accept(input_conn input_new_conn)
```

Источник: [api.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-331) · [Адаптер LMX: net.lm2:20762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20762) · [api.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:20762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7cf620e70e3c3413"></a>
## `netconn_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `addr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `u16_t` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_bind ( struct netconn * conn , const ip_addr_t * addr , u16_t port )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_bind`](../net.lm2#L20684):**

```lm2
net\lwip\netconn_bind(input_conn input_addr input_port)
```

Источник: [api.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-323) · [Адаптер LMX: net.lm2:20675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20675) · [api.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-326) · [Адаптер LMX: net.lm2:20675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20675)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2557aa88f6fe24b4"></a>
## `netconn_bind_if`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `if_idx` | `u8_t` | Индекс сетевого интерфейса, выбирающий интерфейс операции соединения или группы. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_bind_if ( struct netconn * conn , u8_t if_idx )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_bind_if`](../net.lm2#L20878):**

```lm2
net\lwip\netconn_bind_if(input_conn input_if_idx)
```

Источник: [api.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:20871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20871)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a97db2c5dcda569d"></a>
## `netconn_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_close ( struct netconn * conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_close`](../net.lm2#L24215):**

```lm2
net\lwip\netconn_close(input_conn)
```

Источник: [api.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:24210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_59adbfc8da68fca5"></a>
## `netconn_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `addr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `u16_t` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_connect ( struct netconn * conn , const ip_addr_t * addr , u16_t port )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_connect`](../net.lm2#L20691):**

```lm2
net\lwip\netconn_connect(input_conn input_addr input_port)
```

Источник: [api.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-328) · [Адаптер LMX: net.lm2:20675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20675)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_caf2e1fc791cd7dd"></a>
## `netconn_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_delete ( struct netconn * conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_delete`](../net.lm2#L24220):**

```lm2
net\lwip\netconn_delete(input_conn)
```

Источник: [api.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:24210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b6977505c64c211c"></a>
## `netconn_disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_disconnect ( struct netconn * conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_disconnect`](../net.lm2#L24225):**

```lm2
net\lwip\netconn_disconnect(input_conn)
```

Источник: [api.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-329) · [Адаптер LMX: net.lm2:24210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_014e3fec705d434c"></a>
## `netconn_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_err ( struct netconn * conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_err`](../net.lm2#L24230):**

```lm2
net\lwip\netconn_err(input_conn)
```

Источник: [api.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-369) · [Адаптер LMX: net.lm2:24210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ec0679517a7e4df3"></a>
## `netconn_getaddr`

Получите type сетевого подключения (в виде перечисления netconn_type).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `addr` | `@ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `@u16_t` | Принимает запрошенный локальный или удалённый транспортный порт. † |
| `local` | `u8_t` | Признак запроса локального конца соединения вместо удалённого. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_getaddr ( struct netconn * conn , ip_addr_t * addr , u16_t * port , u8_t local )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_getaddr`](../net.lm2#L20724):**

```lm2
net\lwip\netconn_getaddr(input_conn input_addr input_port input_local)
```

Источник: [api.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:20712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20712) · [api.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:20712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20712) · [api.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:20712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20712)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_339aae79c03bb8cd"></a>
## `netconn_gethostbyname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя узла для разрешения в IP-адрес. † |
| `addr` | `@ip_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_gethostbyname ( const char * name , ip_addr_t * addr )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_gethostbyname`](../net.lm2#L19306):**

```lm2
net\lwip\netconn_gethostbyname(input_name input_addr)
```

Источник: [api.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-364) · [Адаптер LMX: net.lm2:19299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19299)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_eaa14f0b84bae02e"></a>
## `netconn_gethostbyname_addrtype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя узла для разрешения в IP-адрес. † |
| `addr` | `@ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dns_addrtype` | `u8_t` | Предпочтение поиска IPv4/IPv6 для DNS-результата. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_gethostbyname_addrtype ( const char * name , ip_addr_t * addr , u8_t dns_addrtype )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_gethostbyname_addrtype`](../net.lm2#L19377):**

```lm2
net\lwip\netconn_gethostbyname_addrtype(input_name input_addr input_dns_addrtype)
```

Источник: [api.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-361) · [Адаптер LMX: net.lm2:19368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_077b6ee95632a86f"></a>
## `netconn_join_leave_group`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `multiaddr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `netif_addr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `join_or_leave` | `enum_netconn_igmp` | Признак присоединения к выбранной multicast-группе или выхода из неё. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_join_leave_group ( struct netconn * conn , const ip_addr_t * multiaddr , const ip_addr_t * netif_addr , enum netconn_igmp join_or_leave )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_join_leave_group`](../net.lm2#L20670):**

```lm2
net\lwip\netconn_join_leave_group(input_conn input_multiaddr input_netif_addr input_join_or_leave)
```

Источник: [api.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-354) · [Адаптер LMX: net.lm2:20659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20659)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5ff804526499c886"></a>
## `netconn_join_leave_group_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `multiaddr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `if_idx` | `u8_t` | Индекс сетевого интерфейса, выбирающий интерфейс операции соединения или группы. † |
| `join_or_leave` | `enum_netconn_igmp` | Признак присоединения к выбранной multicast-группе или выхода из неё. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_join_leave_group_netif ( struct netconn * conn , const ip_addr_t * multiaddr , u8_t if_idx , enum netconn_igmp join_or_leave )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_join_leave_group_netif`](../net.lm2#L20707):**

```lm2
net\lwip\netconn_join_leave_group_netif(input_conn input_multiaddr input_if_idx input_join_or_leave)
```

Источник: [api.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:20696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e56c5cb0804e786a"></a>
## `netconn_listen_with_backlog`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `backlog` | `u8_t` | Максимальное число ожидающих входящих TCP-соединений. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_listen_with_backlog ( struct netconn * conn , u8_t backlog )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_listen_with_backlog`](../net.lm2#L20867):**

```lm2
net\lwip\netconn_listen_with_backlog(input_conn input_backlog)
```

Источник: [api.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:20860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20860)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d4040f04438be836"></a>
## `netconn_new_with_proto_and_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `enum_netconn_type` | `netconn_type` |
| `proto` | `u8_t` | Номер IP-протокола нового сырого или сетевого соединения. † |
| `callback` | `netconn_callback` | Обработчик уведомлений о готовности соединения к передаче или приёму и об ошибках. † |

**Тип результата LMX:** `@struct_netconn`.

```c
struct netconn * netconn_new_with_proto_and_callback ( enum netconn_type t , u8_t proto , netconn_callback callback )
```

**Нативный результат:** `struct netconn *`.

**Форма вызова [`netconn_new_with_proto_and_callback`](../net.lm2#L19467):**

```lm2
net\lwip\netconn_new_with_proto_and_callback(input_t input_proto input_callback)
```

Источник: [api.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-307) · [Адаптер LMX: net.lm2:19458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19458) · [api.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-312) · [Адаптер LMX: net.lm2:19458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19458) · [api.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-307) · [Адаптер LMX: net.lm2:19458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19458)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e4fcdbfbfd42f9ed"></a>
## `netconn_prepare_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_prepare_delete ( struct netconn * conn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_prepare_delete`](../net.lm2#L24235):**

```lm2
net\lwip\netconn_prepare_delete(input_conn)
```

Источник: [api.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:24210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24210)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d8c71afae4c71ef4"></a>
## `netconn_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `new_buf` | `@@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_recv ( struct netconn * conn , struct netbuf * * new_buf )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_recv`](../net.lm2#L20736):**

```lm2
net\lwip\netconn_recv(input_conn input_new_buf)
```

Источник: [api.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:20729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20729)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4f6ff7b02de6fbe5"></a>
## `netconn_recv_tcp_pbuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `new_buf` | `@@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_recv_tcp_pbuf ( struct netconn * conn , struct pbuf * * new_buf )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_recv_tcp_pbuf`](../net.lm2#L20781):**

```lm2
net\lwip\netconn_recv_tcp_pbuf(input_conn input_new_buf)
```

Источник: [api.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-337) · [Адаптер LMX: net.lm2:20774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20774)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_45187cd402e08852"></a>
## `netconn_recv_tcp_pbuf_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `new_buf` | `@@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `apiflags` | `u8_t` | Флаги записи или приёма lwIP для копирования, продолжения и блокирующего поведения этой операции. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_recv_tcp_pbuf_flags ( struct netconn * conn , struct pbuf * * new_buf , u8_t apiflags )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_recv_tcp_pbuf_flags`](../net.lm2#L20796):**

```lm2
net\lwip\netconn_recv_tcp_pbuf_flags(input_conn input_new_buf input_apiflags)
```

Источник: [api.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-338) · [Адаптер LMX: net.lm2:20786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20786)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6728fa767630c70f"></a>
## `netconn_recv_udp_raw_netbuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `new_buf` | `@@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_recv_udp_raw_netbuf ( struct netconn * conn , struct netbuf * * new_buf )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_recv_udp_raw_netbuf`](../net.lm2#L20742):**

```lm2
net\lwip\netconn_recv_udp_raw_netbuf(input_conn input_new_buf)
```

Источник: [api.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-335) · [Адаптер LMX: net.lm2:20729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20729)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_39fa1bc4a67904cf"></a>
## `netconn_recv_udp_raw_netbuf_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `new_buf` | `@@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |
| `apiflags` | `u8_t` | Флаги записи или приёма lwIP для копирования, продолжения и блокирующего поведения этой операции. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_recv_udp_raw_netbuf_flags ( struct netconn * conn , struct netbuf * * new_buf , u8_t apiflags )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_recv_udp_raw_netbuf_flags`](../net.lm2#L20757):**

```lm2
net\lwip\netconn_recv_udp_raw_netbuf_flags(input_conn input_new_buf input_apiflags)
```

Источник: [api.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:20747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20747)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_270de1054b4c21a2"></a>
## `netconn_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_send ( struct netconn * conn , struct netbuf * buf )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_send`](../net.lm2#L20808):**

```lm2
net\lwip\netconn_send(input_conn input_buf)
```

Источник: [api.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-342) · [Адаптер LMX: net.lm2:20801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20801)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a7ebeb83699684f2"></a>
## `netconn_sendto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `buf` | `@struct_netbuf` | Буфер сетевых данных для последовательного API lwIP. † |
| `addr` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `u16_t` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_sendto ( struct netconn * conn , struct netbuf * buf , const ip_addr_t * addr , u16_t port )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_sendto`](../net.lm2#L20824):**

```lm2
net\lwip\netconn_sendto(input_conn input_buf input_addr input_port)
```

Источник: [api.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-340) · [Адаптер LMX: net.lm2:20813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c40cf28fc55ce46a"></a>
## `netconn_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `shut_rx` | `u8_t` | Признак прекращения приёма данных этим соединением. † |
| `shut_tx` | `u8_t` | Признак прекращения передачи данных этим соединением. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_shutdown ( struct netconn * conn , u8_t shut_rx , u8_t shut_tx )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_shutdown`](../net.lm2#L20892):**

```lm2
net\lwip\netconn_shutdown(input_conn input_shut_rx input_shut_tx)
```

Источник: [api.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-351) · [Адаптер LMX: net.lm2:20883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20883)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_41efdedaa1c19776"></a>
## `netconn_tcp_recvd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `len` | `size_t` | Число принятых байтов, потреблённых приложением и возвращаемых в окно приёма TCP. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_tcp_recvd ( struct netconn * conn , size_t len )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_tcp_recvd`](../net.lm2#L20855):**

```lm2
net\lwip\netconn_tcp_recvd(input_conn input_len)
```

Источник: [api.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:20848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20848)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_17a2a5153f434b06"></a>
## `netconn_thread_cleanup`

### Аргументы

Без аргументов.

```c
void netconn_thread_cleanup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`netconn_thread_cleanup`](../net.lm2#L23712):**

```lm2
net\lwip\netconn_thread_cleanup()
```

Источник: [api.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-422) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_153192d86c52bb8e"></a>
## `netconn_thread_init`

### Аргументы

Без аргументов.

```c
void netconn_thread_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`netconn_thread_init`](../net.lm2#L23717):**

```lm2
net\lwip\netconn_thread_init()
```

Источник: [api.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-421) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d1460d09a8475405"></a>
## `netconn_write_partly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `dataptr` | `const: @` | Байты приложения для постановки в очередь передачи TCP. † |
| `size` | `size_t` | Число байтов приложения, предлагаемых для передачи TCP. † |
| `apiflags` | `u8_t` | Флаги записи или приёма lwIP для копирования, продолжения и блокирующего поведения этой операции. † |
| `bytes_written` | `@size_t` | Принимает число входных байтов, принятых для передачи. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_write_partly ( struct netconn * conn , const void * dataptr , size_t size , u8_t apiflags , size_t * bytes_written )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_write_partly`](../net.lm2#L20654):**

```lm2
net\lwip\netconn_write_partly(input_conn input_dataptr input_size input_apiflags input_bytes_written)
```

Источник: [api.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-343) · [Адаптер LMX: net.lm2:20640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20640)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7677eb51815eb520"></a>
## `netconn_write_vectors_partly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@struct_netconn` | Объект соединения lwIP для последовательного сетевого API. † |
| `vectors` | `@struct_netvector` | Массив исходных участков байтов для постановки в очередь записи TCP. † |
| `vectorcnt` | `u16_t` | Число исходных участков байтов в массиве vectors. † |
| `apiflags` | `u8_t` | Флаги записи или приёма lwIP для копирования, продолжения и блокирующего поведения этой операции. † |
| `bytes_written` | `@size_t` | Принимает число входных байтов, принятых для передачи. † |

**Тип результата LMX:** `err_t`.

```c
err_t netconn_write_vectors_partly ( struct netconn * conn , struct netvector * vectors , u16_t vectorcnt , u8_t apiflags , size_t * bytes_written )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netconn_write_vectors_partly`](../net.lm2#L20843):**

```lm2
net\lwip\netconn_write_vectors_partly(input_conn input_vectors input_vectorcnt input_apiflags input_bytes_written)
```

Источник: [api.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=ru#line-345) · [Адаптер LMX: net.lm2:20829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20829)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_35529b994836cf07"></a>
## `netif_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `ipaddr` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `netmask` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `gw` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `state` | `@` | Состояние драйвера сетевого интерфейса, сохраняемое объектом netif. † |
| `init` | `netif_init_fn` | Обработчик инициализации драйвера сетевого интерфейса и параметров канального уровня. † |
| `input` | `netif_input_fn` | Обработчик передачи принятых буферов пакетов с интерфейса в IP-стек. † |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )
```

**Нативный результат:** `struct netif *`.

**Форма вызова [`netif_add`](../net.lm2#L21102):**

```lm2
net\lwip\netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
```

**Реализация C:** [netif.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-287)

Источник: [netif.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-434) · [Адаптер LMX: net.lm2:21085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21085)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:434 (lwip: netif_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-434) · [Адаптер LMX: net.lm2:21085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21085)


<a id="method-capi_a204c6682593bc24"></a>
## `netif_add_ext_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `callback` | `@netif_ext_callback_t` | pointer на structure прослушивателя |
| `fn` | `netif_ext_callback_fn` | callback |

```c
void netif_add_ext_callback ( netif_ext_callback_t * callback , netif_ext_callback_fn fn )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_add_ext_callback`](../net.lm2#L20286):**

```lm2
net\lwip\netif_add_ext_callback(input_callback input_fn)
```

**Реализация C:** [netif.c:1797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1797)

Источник: [netif.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1790) · [netif.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-679) · [Адаптер LMX: net.lm2:20280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:679 (lwip: netif_add_ext_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-679) · [Адаптер LMX: net.lm2:20280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20280)


<a id="method-capi_158dcf23e8be74fe"></a>
## `netif_add_ip6_address`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, чтобы добавить адрес |
| `ip6addr` | `const: @ip6_addr_t` | адрес для добавления |
| `chosen_idx` | `@s8_t` | если != NULL, здесь будет сохранен выбранный index IPv6-адреса. |

**Тип результата LMX:** `err_t`.

```c
err_t netif_add_ip6_address ( struct netif * netif , const ip6_addr_t * ip6addr , s8_t * chosen_idx )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netif_add_ip6_address`](../net.lm2#L21264):**

```lm2
net\lwip\netif_add_ip6_address(input_netif input_ip6addr input_chosen_idx)
```

**Реализация C:** [netif.c:1621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1621)

Источник: [netif.c:1610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1610) · [netif.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-542) · [Адаптер LMX: net.lm2:21255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21255)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:542 (lwip: netif_add_ip6_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-542) · [Адаптер LMX: net.lm2:21255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21255)


<a id="method-capi_8f38614b7a99fd66"></a>
## `netif_add_noaddr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `state` | `@` | Состояние драйвера сетевого интерфейса, сохраняемое объектом netif. † |
| `init` | `netif_init_fn` | Обработчик инициализации драйвера сетевого интерфейса и параметров канального уровня. † |
| `input` | `netif_input_fn` | Обработчик передачи принятых буферов пакетов с интерфейса в IP-стек. † |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * netif_add_noaddr ( struct netif * netif , void * state , netif_init_fn init , netif_input_fn input )
```

**Нативный результат:** `struct netif *`.

**Форма вызова [`netif_add_noaddr`](../net.lm2#L20973):**

```lm2
net\lwip\netif_add_noaddr(input_netif input_state input_init input_input)
```

**Реализация C:** [netif.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-250)

Источник: [netif.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-431) · [Адаптер LMX: net.lm2:20962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20962)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:431 (lwip: netif_add_noaddr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-431) · [Адаптер LMX: net.lm2:20962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20962)


<a id="method-capi_03593eb47009e65d"></a>
## `netif_alloc_client_data_id`

### Аргументы

Без аргументов.

**Тип результата LMX:** `u8_t`.

```c
u8_t netif_alloc_client_data_id ( void )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`netif_alloc_client_data_id`](../net.lm2#L23575):**

```lm2
net\lwip\netif_alloc_client_data_id()
```

**Реализация C:** [netif.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1343)

Источник: [netif.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-231) · [Адаптер LMX: net.lm2:23570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23570)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:231 (lwip: netif_alloc_client_data_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-231) · [Адаптер LMX: net.lm2:23570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23570)


<a id="method-capi_9d7272d93c0cf265"></a>
## `netif_create_ip6_linklocal_address`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif для создания адреса |
| `from_mac_48bit` | `u8_t` | if != 0, предположим, что hwadr представляет собой 48-битный адрес MAC (стандартное преобразование). if == 0, используйте hwaddr непосредственно как интерфейс ID. |

```c
void netif_create_ip6_linklocal_address ( struct netif * netif , u8_t from_mac_48bit )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_create_ip6_linklocal_address`](../net.lm2#L21520):**

```lm2
net\lwip\netif_create_ip6_linklocal_address(input_netif input_from_mac_48bit)
```

**Реализация C:** [netif.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1553)

Источник: [netif.c:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1544) · [netif.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-541) · [Адаптер LMX: net.lm2:21513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21513)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:541 (lwip: netif_create_ip6_linklocal_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-541) · [Адаптер LMX: net.lm2:21513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21513)


<a id="method-capi_f4b723c11549279b"></a>
## `netif_find`

Возвращает сетевой интерфейс по его имени. Имя имеет вид "et0", где первые две буквы — это field "name" в structure netif, а цифра — в field num в той же structure.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | имя netif (например, netif->name) плюс объединенное число в представлении ascii (например, 'en0') |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * netif_find ( const char * name )
```

**Нативный результат:** `struct netif *`.

**Форма вызова [`netif_find`](../net.lm2#L18821):**

```lm2
net\lwip\netif_find(input_name)
```

**Реализация C:** [netif.c:1757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1757)

Источник: [netif.c:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1749) · [netif.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-444) · [Адаптер LMX: net.lm2:18813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18813) · [netif.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-448) · [Адаптер LMX: net.lm2:18813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:448 (lwip: netif_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-448) · [Адаптер LMX: net.lm2:18813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18813)


<a id="method-capi_a0295b7154379415"></a>
## `netif_get_by_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idx` | `u8_t` | index netif, чтобы найти |

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * netif_get_by_index ( u8_t idx )
```

**Нативный результат:** `struct netif *`.

**Форма вызова [`netif_get_by_index`](../net.lm2#L25454):**

```lm2
net\lwip\netif_get_by_index(input_idx)
```

**Реализация C:** [netif.c:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1732)

Источник: [netif.c:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1725) · [netif.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:25449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25449)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:575 (lwip: netif_get_by_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:25449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25449)


<a id="method-capi_7b60527f0073ecca"></a>
## `netif_get_ip6_addr_match`

Проверяет, присутствует ли конкретный локальный адрес в netif, и возвращает его index. В зависимости от его состояния он может быть назначен или не назначен интерфейсу (согласно терминологии RFC).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | нетиф для проверки |
| `ip6addr` | `const: @ip6_addr_t` | IPv6-адрес, чтобы найти |

**Тип результата LMX:** `s8_t`.

```c
s8_t netif_get_ip6_addr_match ( struct netif * netif , const ip6_addr_t * ip6addr )
```

**Результат:** >= 0: адрес найден, это его index -1: адрес не найден в этом нетифе

**Форма вызова [`netif_get_ip6_addr_match`](../net.lm2#L21250):**

```lm2
net\lwip\netif_get_ip6_addr_match(input_netif input_ip6addr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Данный адрес может быть зонирован или не зонирован (т. е. иметь index зоны, отличный от IP6_NO_ZONE). Если адрес зонирован, он должен иметь правильную зону для данного нетифа, иначе совпадение не будет найдено.

</details>

**Реализация C:** [netif.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1520)

Источник: [netif.c:1505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1505) · [netif.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:21240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21240)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:540 (lwip: netif_get_ip6_addr_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:21240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21240)


<a id="method-capi_feefafc097b56ff4"></a>
## `netif_get_loopif`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_netif`.

```c
struct netif * netif_get_loopif ( void )
```

**Нативный результат:** `struct netif *`.

**Форма вызова [`netif_get_loopif`](../net.lm2#L23519):**

```lm2
net\lwip\netif_get_loopif()
```

**Реализация C:** [netif.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-147)

Источник: [netif.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-690) · [Адаптер LMX: net.lm2:23514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23514)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:690 (lwip: netif_get_loopif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-690) · [Адаптер LMX: net.lm2:23514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23514)


<a id="method-capi_4c979b25e57cf4bb"></a>
## `netif_index_to_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `idx` | `u8_t` | index интерфейса netif |
| `name` | `@char` | buffer char размером не менее NETIF_NAMESIZE byte. |

**Тип результата LMX:** `@char`.

```c
char * netif_index_to_name ( u8_t idx , char * name )
```

**Нативный результат:** `char *`.

**Форма вызова [`netif_index_to_name`](../net.lm2#L23287):**

```lm2
net\lwip\netif_index_to_name(input_idx input_name)
```

**Реализация C:** [netif.c:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1712)

Источник: [netif.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1703) · [netif.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-574) · [Адаптер LMX: net.lm2:23280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:574 (lwip: netif_index_to_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-574) · [Адаптер LMX: net.lm2:23280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23280)


<a id="method-capi_5d18722e49727f89"></a>
## `netif_init`

### Аргументы

Без аргументов.

```c
void netif_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_init`](../net.lm2#L23722):**

```lm2
net\lwip\netif_init()
```

**Реализация C:** [netif.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-188)

Источник: [netif.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-429) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:429 (lwip: netif_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-429) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)


<a id="method-capi_abd89e473fe62380"></a>
## `netif_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `inp` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t netif_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netif_input`](../net.lm2#L21983):**

```lm2
net\lwip\netif_input(input_p input_inp)
```

**Реализация C:** [netif.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-228)

Источник: [netif.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:21948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:529 (lwip: netif_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:21948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)


<a id="method-capi_c8642f30d3661118"></a>
## `netif_invoke_ext_callback`

Вызвать расширенное событие состояния netif

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | netif, на который влияют изменения |
| `reason` | `netif_nsc_reason_t` | изменить причину |
| `args` | `const: @netif_ext_callback_args_t` | зависит от причины, см. описание причины |

```c
void netif_invoke_ext_callback ( struct netif * netif , netif_nsc_reason_t reason , const netif_ext_callback_args_t * args )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_invoke_ext_callback`](../net.lm2#L20906):**

```lm2
net\lwip\netif_invoke_ext_callback(input_netif input_reason input_args)
```

**Реализация C:** [netif.c:1847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1847)

Источник: [netif.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1840) · [netif.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-681) · [Адаптер LMX: net.lm2:20897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20897)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:681 (lwip: netif_invoke_ext_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-681) · [Адаптер LMX: net.lm2:20897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20897)


<a id="method-capi_83bfd2befb82d702"></a>
## `netif_ip6_addr_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс изменить |
| `addr_idx` | `s8_t` | index IPv6-адреса |
| `addr6` | `const: @ip6_addr_t` | новый IPv6-адрес |

```c
void netif_ip6_addr_set ( struct netif * netif , s8_t addr_idx , const ip6_addr_t * addr6 )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_ip6_addr_set`](../net.lm2#L21461):**

```lm2
net\lwip\netif_ip6_addr_set(input_netif input_addr_idx input_addr6)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: вызовите netif_ip6_addr_set_state(), чтобы установить действительный/желательный адрес.

</details>

**Реализация C:** [netif.c:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1370)

Источник: [netif.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1359) · [netif.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-534) · [Адаптер LMX: net.lm2:21453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21453) · [netif.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-536) · [Адаптер LMX: net.lm2:21453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21453)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:536 (lwip: netif_ip6_addr_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-536) · [Адаптер LMX: net.lm2:21453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21453)


<a id="method-capi_f165209ce296f021"></a>
## `netif_ip6_addr_set_parts`

Измените IPv6-адрес сетевого интерфейса (внутренняя версия 4 * u32_t)).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс изменить |
| `addr_idx` | `s8_t` | index IPv6-адреса |
| `i0` | `u32_t` | word0 нового IPv6-адреса |
| `i1` | `u32_t` | word1 нового IPv6-адреса |
| `i2` | `u32_t` | word2 нового IPv6-адреса |
| `i3` | `u32_t` | word3 нового IPv6-адреса |

```c
void netif_ip6_addr_set_parts ( struct netif * netif , s8_t addr_idx , u32_t i0 , u32_t i1 , u32_t i2 , u32_t i3 )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_ip6_addr_set_parts`](../net.lm2#L21481):**

```lm2
net\lwip\netif_ip6_addr_set_parts(input_netif input_addr_idx input_i0 input_i1 input_i2 input_i3)
```

**Реализация C:** [netif.c:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1392)

Источник: [netif.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1381) · [netif.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:21466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21466)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:537 (lwip: netif_ip6_addr_set_parts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:21466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21466)


<a id="method-capi_8a800cd23640b783"></a>
## `netif_ip6_addr_set_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс изменить |
| `addr_idx` | `s8_t` | index IPv6-адреса |
| `state` | `u8_t` | новое состояние адреса IPv6 |

```c
void netif_ip6_addr_set_state ( struct netif * netif , s8_t addr_idx , u8_t state )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_ip6_addr_set_state`](../net.lm2#L21508):**

```lm2
net\lwip\netif_ip6_addr_set_state(input_netif input_addr_idx input_state)
```

**Реализация C:** [netif.c:1449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1449)

Источник: [netif.c:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1438) · [netif.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-539) · [Адаптер LMX: net.lm2:21500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21500)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:539 (lwip: netif_ip6_addr_set_state)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-539) · [Адаптер LMX: net.lm2:21500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21500)


<a id="method-capi_ffc15dab90e065ea"></a>
## `netif_loop_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | structure сетевого интерфейса lwip |
| `p` | `@struct_pbuf` | packet (IP) на 'send' |

**Тип результата LMX:** `err_t`.

```c
err_t netif_loop_output ( struct netif * netif , struct pbuf * p )
```

**Результат:** ERR_OK, если packet отправлен. ERR_MEM, если не удалось выделить pbuf, используемый для копирования packet.

**Форма вызова [`netif_loop_output`](../net.lm2#L21392):**

```lm2
net\lwip\netif_loop_output(input_netif input_p)
```

**Реализация C:** [netif.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1123)

Источник: [netif.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1107) · [netif.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-522) · [Адаптер LMX: net.lm2:21384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21384)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:522 (lwip: netif_loop_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-522) · [Адаптер LMX: net.lm2:21384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21384)


<a id="method-capi_1d0923af3de69e40"></a>
## `netif_name_to_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | имя нетифа |

**Тип результата LMX:** `u8_t`.

```c
u8_t netif_name_to_index ( const char * name )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`netif_name_to_index`](../net.lm2#L18830):**

```lm2
net\lwip\netif_name_to_index(input_name)
```

**Реализация C:** [netif.c:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1693)

Источник: [netif.c:1685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1685) · [netif.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-573) · [Адаптер LMX: net.lm2:18825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18825)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:573 (lwip: netif_name_to_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-573) · [Адаптер LMX: net.lm2:18825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18825)


<a id="method-capi_f575f96bfec1aa93"></a>
## `netif_poll`

Вызовите netif_poll() в основном цикле вашего приложения. Это сделано для предотвращения повторного входа в нереентерабельные function, такие как tcp_input(). packet, переданные в netif_loop_output(), помещаются в список, который передается в netif->input() с помощью netif_poll().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void netif_poll ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_poll`](../net.lm2#L24416):**

```lm2
net\lwip\netif_poll(input_netif)
```

**Реализация C:** [netif.c:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1254)

Источник: [netif.c:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1247) · [netif.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-523) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:523 (lwip: netif_poll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-523) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)


<a id="method-capi_522e0a31b7c9120b"></a>
## `netif_poll_all`

Вызывает netif_poll() для каждого нетифа в netif_list.

### Аргументы

Без аргументов.

```c
void netif_poll_all ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_poll_all`](../net.lm2#L23728):**

```lm2
net\lwip\netif_poll_all()
```

**Реализация C:** [netif.c:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1324)

Источник: [netif.c:1320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1320) · [netif.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-525) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:525 (lwip: netif_poll_all)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-525) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)


<a id="method-capi_04871a337bcf44d4"></a>
## `netif_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс, который нужно удалить |

```c
void netif_remove ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_remove`](../net.lm2#L24421):**

```lm2
net\lwip\netif_remove(input_netif)
```

**Реализация C:** [netif.c:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-766)

Источник: [netif.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-759) · [netif.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-442) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:442 (lwip: netif_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-442) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)


<a id="method-capi_e8d72d0d47d1d530"></a>
## `netif_remove_ext_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `callback` | `@netif_ext_callback_t` | pointer на structure прослушивателя |

```c
void netif_remove_ext_callback ( netif_ext_callback_t * callback )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_remove_ext_callback`](../net.lm2#L24038):**

```lm2
net\lwip\netif_remove_ext_callback(input_callback)
```

**Реализация C:** [netif.c:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1814)

Источник: [netif.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1808) · [netif.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-680) · [Адаптер LMX: net.lm2:24034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:680 (lwip: netif_remove_ext_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-680) · [Адаптер LMX: net.lm2:24034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24034)


<a id="method-capi_f65d1973a0cb9b82"></a>
## `netif_set_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс изменить |
| `ipaddr` | `const: @ip4_addr_t` | новый адрес IP |
| `netmask` | `const: @ip4_addr_t` | новая сетевая маска |
| `gw` | `const: @ip4_addr_t` | новый шлюз по умолчанию |

```c
void netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_addr`](../net.lm2#L21153):**

```lm2
net\lwip\netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
```

**Реализация C:** [netif.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-681)

Источник: [netif.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-670) · [netif.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-437) · [Адаптер LMX: net.lm2:21143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21143)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:437 (lwip: netif_set_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-437) · [Адаптер LMX: net.lm2:21143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21143)


<a id="method-capi_b269b28cb5e4ff12"></a>
## `netif_set_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс по умолчанию |

```c
void netif_set_default ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_default`](../net.lm2#L24426):**

```lm2
net\lwip\netif_set_default(input_netif)
```

**Реализация C:** [netif.c:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-851)

Источник: [netif.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-843) · [netif.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-450) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:450 (lwip: netif_set_default)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-450) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)


<a id="method-capi_16635fd59f351bde"></a>
## `netif_set_down`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void netif_set_down ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_down`](../net.lm2#L24431):**

```lm2
net\lwip\netif_set_down(input_netif)
```

**Реализация C:** [netif.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-951)

Источник: [netif.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:475 (lwip: netif_set_down)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)


<a id="method-capi_0cebaa745abd6dc5"></a>
## `netif_set_gw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс изменить |
| `gw` | `const: @ip4_addr_t` | новый шлюз по умолчанию |

```c
void netif_set_gw ( struct netif * netif , const ip4_addr_t * gw )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_gw`](../net.lm2#L21028):**

```lm2
net\lwip\netif_set_gw(input_netif input_gw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: вызовите netif_set_addr(), если вы также хотите изменить IP-адрес и маску сети.

</details>

**Реализация C:** [netif.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-644)

Источник: [netif.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-634) · [netif.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-455) · [Адаптер LMX: net.lm2:21022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21022)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:455 (lwip: netif_set_gw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-455) · [Адаптер LMX: net.lm2:21022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21022)


<a id="method-capi_9269998fdd5a4e05"></a>
## `netif_set_ipaddr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс изменить |
| `ipaddr` | `const: @ip4_addr_t` | новый адрес IP |

```c
void netif_set_ipaddr ( struct netif * netif , const ip4_addr_t * ipaddr )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_ipaddr`](../net.lm2#L21070):**

```lm2
net\lwip\netif_set_ipaddr(input_netif input_ipaddr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: вызовите netif_set_addr(), если вы также хотите изменить маску сети и шлюз по умолчанию.

</details>

**Реализация C:** [netif.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-523)

Источник: [netif.c:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-512) · [netif.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-453) · [Адаптер LMX: net.lm2:21064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21064)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:453 (lwip: netif_set_ipaddr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-453) · [Адаптер LMX: net.lm2:21064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21064)


<a id="method-capi_fe218f40c8657c6c"></a>
## `netif_set_link_callback`

Спросить, активна ли ссылка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `link_callback` | `netif_status_callback_fn` | Обработчик уведомления об изменении выбранного состояния канала, удалении или состоянии интерфейса. † |

```c
void netif_set_link_callback ( struct netif * netif , netif_status_callback_fn link_callback )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_link_callback`](../net.lm2#L20919):**

```lm2
net\lwip\netif_set_link_callback(input_netif input_link_callback)
```

**Реализация C:** [netif.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1096)

Источник: [netif.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:20911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20911) · [netif.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:20911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20911) · [netif.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:20911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20911)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:494 (lwip: netif_set_link_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-494) · [Адаптер LMX: net.lm2:20911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20911)


<a id="method-capi_4a43a6c6f8c6acc2"></a>
## `netif_set_link_down`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void netif_set_link_down ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_link_down`](../net.lm2#L24436):**

```lm2
net\lwip\netif_set_link_down(input_netif)
```

**Реализация C:** [netif.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1058)

Источник: [netif.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-489) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:489 (lwip: netif_set_link_down)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-489) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)


<a id="method-capi_00d2eb4c22c1f45a"></a>
## `netif_set_link_up`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void netif_set_link_up ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_link_up`](../net.lm2#L24441):**

```lm2
net\lwip\netif_set_link_up(input_netif)
```

**Реализация C:** [netif.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1020)

Источник: [netif.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-488) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:488 (lwip: netif_set_link_up)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-488) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)


<a id="method-capi_44ce142747b79a91"></a>
## `netif_set_netmask`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | сетевой интерфейс изменить |
| `netmask` | `const: @ip4_addr_t` | новая сетевая маска |

```c
void netif_set_netmask ( struct netif * netif , const ip4_addr_t * netmask )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_netmask`](../net.lm2#L21080):**

```lm2
net\lwip\netif_set_netmask(input_netif input_netmask)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: вызовите netif_set_addr(), если вы также хотите изменить IP-адрес и шлюз по умолчанию.

</details>

**Реализация C:** [netif.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-583)

Источник: [netif.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-572) · [netif.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:21074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21074)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:454 (lwip: netif_set_netmask)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:21074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21074)


<a id="method-capi_7673b90c0527cf01"></a>
## `netif_set_remove_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `remove_callback` | `netif_status_callback_fn` | Обработчик уведомления об изменении выбранного состояния канала, удалении или состоянии интерфейса. † |

```c
void netif_set_remove_callback ( struct netif * netif , netif_status_callback_fn remove_callback )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_remove_callback`](../net.lm2#L20930):**

```lm2
net\lwip\netif_set_remove_callback(input_netif input_remove_callback)
```

**Реализация C:** [netif.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-1005)

Источник: [netif.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-485) · [Адаптер LMX: net.lm2:20923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20923)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:485 (lwip: netif_set_remove_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-485) · [Адаптер LMX: net.lm2:20923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20923)


<a id="method-capi_83f5b2991594798d"></a>
## `netif_set_status_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `status_callback` | `netif_status_callback_fn` | Обработчик уведомления об изменении выбранного состояния канала, удалении или состоянии интерфейса. † |

```c
void netif_set_status_callback ( struct netif * netif , netif_status_callback_fn status_callback )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_status_callback`](../net.lm2#L20941):**

```lm2
net\lwip\netif_set_status_callback(input_netif input_status_callback)
```

**Реализация C:** [netif.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-989)

Источник: [netif.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:20934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20934) · [netif.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-482) · [Адаптер LMX: net.lm2:20934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20934) · [netif.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:20934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20934)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:482 (lwip: netif_set_status_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-482) · [Адаптер LMX: net.lm2:20934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20934)


<a id="method-capi_21727c4f53e30489"></a>
## `netif_set_up`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

```c
void netif_set_up ( struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`netif_set_up`](../net.lm2#L24446):**

```lm2
net\lwip\netif_set_up(input_netif)
```

**Реализация C:** [netif.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=ru#line-873)

Источник: [netif.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-474) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: netif.h:474 (lwip: netif_set_up)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=ru#line-474) · [Адаптер LMX: net.lm2:24317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24317)


<a id="method-capi_df342eb4b91db5a3"></a>
## `netifapi_arp_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipaddr` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `ethaddr` | `@struct_eth_addr` | Аппаратный Ethernet-адрес для связывания с IP-адресом в ARP. † |
| `type` | `enum_netifapi_arp_entry` | Вид ARP-записи, управляющий постоянством и обработкой соответствия. † |

**Тип результата LMX:** `err_t`.

```c
err_t netifapi_arp_add ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr , enum netifapi_arp_entry type )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netifapi_arp_add`](../net.lm2#L20040):**

```lm2
net\lwip\netifapi_arp_add(input_ipaddr input_ethaddr input_type)
```

Источник: [netifapi.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:20031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20031) · [netifapi.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-66) · [Адаптер LMX: net.lm2:20031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20031) · [netifapi.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:20031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20031)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c1812061a00274e2"></a>
## `netifapi_arp_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipaddr` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `type` | `enum_netifapi_arp_entry` | Вид ARP-записи, управляющий постоянством и обработкой соответствия. † |

**Тип результата LMX:** `err_t`.

```c
err_t netifapi_arp_remove ( const ip4_addr_t * ipaddr , enum netifapi_arp_entry type )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netifapi_arp_remove`](../net.lm2#L19995):**

```lm2
net\lwip\netifapi_arp_remove(input_ipaddr input_type)
```

Источник: [netifapi.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-67) · [Адаптер LMX: net.lm2:19988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19988) · [netifapi.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-68) · [Адаптер LMX: net.lm2:19988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19988) · [netifapi.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-67) · [Адаптер LMX: net.lm2:19988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19988)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_edd96b6887cb2dd3"></a>
## `netifapi_netif_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `ipaddr` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `netmask` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `gw` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `state` | `@` | Состояние драйвера сетевого интерфейса, сохраняемое объектом netif. † |
| `init` | `netif_init_fn` | Обработчик инициализации драйвера сетевого интерфейса и параметров канального уровня. † |
| `input` | `netif_input_fn` | Обработчик передачи принятых буферов пакетов с интерфейса в IP-стек. † |

**Тип результата LMX:** `err_t`.

```c
err_t netifapi_netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netifapi_netif_add`](../net.lm2#L21123):**

```lm2
net\lwip\netifapi_netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
```

Источник: [netifapi.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-71) · [Адаптер LMX: net.lm2:21106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_613a2e0e994f9dfb"></a>
## `netifapi_netif_common`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `voidfunc` | `netifapi_void_fn` | Операция сетевого интерфейса, выполняемая в потоке TCP/IP, с соответствующей сигнатурой без результата или с кодом ошибки. † |
| `errtfunc` | `netifapi_errt_fn` | Операция сетевого интерфейса, выполняемая в потоке TCP/IP, с соответствующей сигнатурой без результата или с кодом ошибки. † |

**Тип результата LMX:** `err_t`.

```c
err_t netifapi_netif_common ( struct netif * netif , netifapi_void_fn voidfunc , netifapi_errt_fn errtfunc )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netifapi_netif_common`](../net.lm2#L20957):**

```lm2
net\lwip\netifapi_netif_common(input_netif input_voidfunc input_errtfunc)
```

Источник: [netifapi.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:20946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20946)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_cd9b1fd312e9f766"></a>
## `netifapi_netif_index_to_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `index` | `u8_t` | Индекс сетевого интерфейса для получения его имени. † |
| `name` | `@char` | Целевой буфер для имени сетевого интерфейса. † |

**Тип результата LMX:** `err_t`.

```c
err_t netifapi_netif_index_to_name ( u8_t index , char * name )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netifapi_netif_index_to_name`](../net.lm2#L23298):**

```lm2
net\lwip\netifapi_netif_index_to_name(input_index input_name)
```

Источник: [netifapi.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:23291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23291) · [netifapi.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:23291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23291) · [netifapi.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:23291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d0a145bd2ffb61d9"></a>
## `netifapi_netif_name_to_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя сетевого интерфейса, индекс которого запрашивается. † |
| `index` | `@u8_t` | Принимает индекс сетевого интерфейса. † |

**Тип результата LMX:** `err_t`.

```c
err_t netifapi_netif_name_to_index ( const char * name , u8_t * index )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netifapi_netif_name_to_index`](../net.lm2#L19409):**

```lm2
net\lwip\netifapi_netif_name_to_index(input_name input_index)
```

Источник: [netifapi.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:19402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19402) · [netifapi.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-86) · [Адаптер LMX: net.lm2:19402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19402) · [netifapi.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:19402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19402)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_08a0c12a16e9916c"></a>
## `netifapi_netif_set_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `ipaddr` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `netmask` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `gw` | `const: @ip4_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `err_t`.

```c
err_t netifapi_netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )
```

**Нативный результат:** `err_t`.

**Форма вызова [`netifapi_netif_set_addr`](../net.lm2#L21139):**

```lm2
net\lwip\netifapi_netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
```

Источник: [netifapi.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=ru#line-78) · [Адаптер LMX: net.lm2:21128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21128)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3673f12eb7816299"></a>
## `pbuf_add_header`

Корректирует pointer payload для отображения заголовков в payload.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf, чтобы изменить размер заголовка. |
| `header_size_increment` | `size_t` | Количество byte для увеличения размера заголовка, что увеличивает размер pbuf. Новое пространство находится спереди. Если header_size_increment равен 0, эта function ничего не делает и возвращает успешный результат.  Размер buffer type PBUF_ROM и PBUF_REF не может быть увеличен, поэтому вызов завершится неудачно. Выполняется проверка того, что увеличение размера заголовка не перемещает pointer payload перед началом buffer. |

**Тип результата LMX:** `u8_t`.

```c
u8_t pbuf_add_header ( struct pbuf * p , size_t header_size_increment )
```

**Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

**Форма вызова [`pbuf_add_header`](../net.lm2#L22143):**

```lm2
net\lwip\pbuf_add_header(input_p input_header_size_increment)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Корректирует pointer ->payload так, чтобы в payload pbuf появилось место для заголовка.

field ->payload, ->tot_len и ->len настроены.

</details>

**Реализация C:** [pbuf.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-556)

Источник: [pbuf.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-535) · [pbuf.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-288) · [Адаптер LMX: net.lm2:22131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22131)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:288 (lwip: pbuf_add_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-288) · [Адаптер LMX: net.lm2:22131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22131)


<a id="method-capi_f8a1dfc1fd2cd4bb"></a>
## `pbuf_add_header_force`

То же, что `pbuf_add_header`, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `header_size_increment` | `size_t` | Число байтов для открытия перед текущими данными pbuf в качестве заголовка. † |

**Тип результата LMX:** `u8_t`.

```c
u8_t pbuf_add_header_force ( struct pbuf * p , size_t header_size_increment )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`pbuf_add_header_force`](../net.lm2#L22151):**

```lm2
net\lwip\pbuf_add_header_force(input_p input_header_size_increment)
```

**Реализация C:** [pbuf.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-566)

Источник: [pbuf.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-561) · [pbuf.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-289) · [Адаптер LMX: net.lm2:22131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22131) · [pbuf.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-561)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:289 (lwip: pbuf_add_header_force)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-289) · [Адаптер LMX: net.lm2:22131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22131)


<a id="method-capi_d27c9a6134b27af4"></a>
## `pbuf_alloc`

Инициализирует модуль pbuf. На данный момент этот вызов пуст, но может стать пустым в будущем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `pbuf_layer` | размер заголовка |
| `length` | `u16_t` | размер payload pbuf |
| `type` | `pbuf_type` | этот parameter определяет, как и где должен быть выделен pbuf следующим образом:  - PBUF_RAM: буферная memory для pbuf выделяется как один большой фрагмент. Сюда также входят заголовки протоколов. - PBUF_ROM: для pbuf не выделяется буферная memory, даже для заголовков протоколов. Дополнительные заголовки должны быть добавлены путем выделения еще одного pbuf и цепочки в начале pbuf ROM. Предполагается, что используемая memory действительно аналогична ROM в том смысле, что она неизменна и не будет изменена. Динамическую memory обычно не следует подключать к pbufs PBUF_ROM. Вместо этого используйте PBUF_REF. - PBUF_REF: для pbuf не выделяется буферная memory, даже для заголовков протоколов. Предполагается, что pbuf используется только в одном thread. Если pbuf попадает в очередь, необходимо вызвать pbuf_take для копирования buffer. - PBUF_POOL: pbuf выделяется как цепочка pbuf, причем pbufs из пула pbuf выделяется во время pbuf_init(). |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_alloc ( pbuf_layer l , u16_t length , pbuf_type type )
```

**Результат:** выделенный pbuf. Если выделено несколько pbuf, это первый pbuf в цепочке pbuf.

**Форма вызова [`pbuf_alloc`](../net.lm2#L19845):**

```lm2
net\lwip\pbuf_alloc(input_l input_length input_type)
```

**Реализация C:** [pbuf.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-226)

Источник: [pbuf.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-193) · [pbuf.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-272) · [Адаптер LMX: net.lm2:19826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19826) · [pbuf.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-275) · [Адаптер LMX: net.lm2:19826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19826)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:275 (lwip: pbuf_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-275) · [Адаптер LMX: net.lm2:19826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19826)


<a id="method-capi_f608665e3e9667c2"></a>
## `pbuf_alloc_reference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `payload` | `@` | упомянутая payload |
| `length` | `u16_t` | размер payload pbuf |
| `type` | `pbuf_type` | этот parameter определяет, как и где должен быть выделен pbuf следующим образом:  - PBUF_ROM: Предполагается, что используемая memory действительно аналогична ROM в том смысле, что она неизменна и не будет изменена. Динамическую memory обычно не следует подключать к pbufs PBUF_ROM. Вместо этого используйте PBUF_REF. - PBUF_REF: Предполагается, что pbuf используется только в одном thread. Если pbuf попадает в очередь, то следует вызвать pbuf_take для копирования buffer. |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_alloc_reference ( void * payload , u16_t length , pbuf_type type )
```

**Результат:** выделенный pbuf.

**Форма вызова [`pbuf_alloc_reference`](../net.lm2#L19936):**

```lm2
net\lwip\pbuf_alloc_reference(input_payload input_length input_type)
```

**Реализация C:** [pbuf.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-329)

Источник: [pbuf.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-304) · [pbuf.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:19922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19922)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:276 (lwip: pbuf_alloc_reference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-276) · [Адаптер LMX: net.lm2:19922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19922)


<a id="method-capi_57e08556a47fae8e"></a>
## `pbuf_alloced_custom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `pbuf_layer` | размер заголовка |
| `length` | `u16_t` | размер payload pbuf |
| `type` | `pbuf_type` | type pbuf (используется только для соответствующей обработки pbuf, поскольку эта function не выделяет memory) |
| `p` | `@struct_pbuf_custom` | pointer на пользовательский pbuf для инициализации (уже выделен) |
| `payload_mem` | `@` | pointer на buffer, который используется для payload и заголовков, должен быть как минимум достаточно большим, чтобы вместить 'length' плюс размер заголовка; может быть NULL, если он будет установлен позже. внимание: за правильное alignment этого buffer отвечает вызывающая сторона!! |
| `payload_mem_len` | `u16_t` | размер buffer 'payload_mem' должен быть как минимум достаточно большим, чтобы вместить 'length' плюс размер заголовка |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_alloced_custom ( pbuf_layer l , u16_t length , pbuf_type type , struct pbuf_custom * p , void * payload_mem , u16_t payload_mem_len )
```

**Нативный результат:** `struct pbuf *`.

**Форма вызова [`pbuf_alloced_custom`](../net.lm2#L19869):**

```lm2
net\lwip\pbuf_alloced_custom(input_l input_length input_type input_p input_payload_mem input_payload_mem_len)
```

**Реализация C:** [pbuf.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-365)

Источник: [pbuf.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-347) · [pbuf.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:19850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19850)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:278 (lwip: pbuf_alloced_custom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:19850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19850)


<a id="method-capi_9a0600b62305ce72"></a>
## `pbuf_cat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `head` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `tail` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |

```c
void pbuf_cat ( struct pbuf * head , struct pbuf * tail )
```

**Нативный результат:** `void`.

**Форма вызова [`pbuf_cat`](../net.lm2#L24482):**

```lm2
net\lwip\pbuf_cat(input_head input_tail)
```

**Реализация C:** [pbuf.c:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-857)

Источник: [pbuf.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:24476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:295 (lwip: pbuf_cat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:24476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)


<a id="method-capi_c6538354f7bb674f"></a>
## `pbuf_chain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `head` | `@struct_pbuf` | голова pbuf (цепочка) |
| `tail` | `@struct_pbuf` | хвост pbuf (цепочка) |

```c
void pbuf_chain ( struct pbuf * head , struct pbuf * tail )
```

**Нативный результат:** `void`.

**Форма вызова [`pbuf_chain`](../net.lm2#L24488):**

```lm2
net\lwip\pbuf_chain(input_head input_tail)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: pbufs должны принадлежать одному и тому же packet.
примечание: MAY не может быть вызван в queue packet.

field ->tot_len всех pbufs головной цепочки скорректированы.
field ->next последнего pbuf головной цепочки корректируется.
field ->ref первого pbuf хвостовой цепочки настраивается.

</details>

**Реализация C:** [pbuf.c:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-900)

Источник: [pbuf.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-882) · [pbuf.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:24476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:296 (lwip: pbuf_chain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-296) · [Адаптер LMX: net.lm2:24476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24476)


<a id="method-capi_5e9b6def63c2017b"></a>
## `pbuf_clen`

Подсчитать количество pbuf в цепочке

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | первый pbuf цепочки |

**Тип результата LMX:** `u16_t`.

```c
u16_t pbuf_clen ( const struct pbuf * p )
```

**Результат:** количество pbuf в цепочке

**Форма вызова [`pbuf_clen`](../net.lm2#L24029):**

```lm2
net\lwip\pbuf_clen(input_p)
```

**Реализация C:** [pbuf.c:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-813)

Источник: [pbuf.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-806) · [pbuf.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:24022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24022)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:294 (lwip: pbuf_clen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:24022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24022)


<a id="method-capi_f5eb6af44d0edd77"></a>
## `pbuf_clone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `pbuf_layer` | pbuf_layer нового pbuf |
| `type` | `pbuf_type` | этот parameter определяет, как и где должен быть выделен pbuf (@see pbuf_alloc()) |
| `p` | `@struct_pbuf` | исходный файл pbuf |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_clone ( pbuf_layer l , pbuf_type type , struct pbuf * p )
```

**Результат:** новый pbuf или NULL, если выделение не удалось

**Форма вызова [`pbuf_clone`](../net.lm2#L19821):**

```lm2
net\lwip\pbuf_clone(input_l input_type input_p)
```

**Реализация C:** [pbuf.c:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1346)

Источник: [pbuf.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1333) · [pbuf.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:19811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19811)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:306 (lwip: pbuf_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:19811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19811)


<a id="method-capi_2a5185e81d1af10d"></a>
## `pbuf_coalesce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | исходный файл pbuf |
| `layer` | `pbuf_layer` | pbuf_layer нового pbuf |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_coalesce ( struct pbuf * p , pbuf_layer layer )
```

**Результат:** новый одиночный pbuf (p->следующий — NULL) или старый pbuf, если выделение не удалось

**Форма вызова [`pbuf_coalesce`](../net.lm2#L21666):**

```lm2
net\lwip\pbuf_coalesce(input_p input_layer)
```

**Реализация C:** [pbuf.c:1318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1318)

Источник: [pbuf.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1304) · [pbuf.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:21658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21658)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:305 (lwip: pbuf_coalesce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:21658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21658)


<a id="method-capi_5a8e5eaaa2b90886"></a>
## `pbuf_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_to` | `@struct_pbuf` | pbuf назначение копии |
| `p_from` | `const: @struct_pbuf` | pbuf источник копии |

**Тип результата LMX:** `err_t`.

```c
err_t pbuf_copy ( struct pbuf * p_to , const struct pbuf * p_from )
```

**Результат:** ERR_OK, если pbuf был скопирован. ERR_ARG, если один из pbufs — NULL или p_to недостаточно велик, чтобы вместить p_from
ERR_VAL , если какой-либо из pbufs является частью queue.

**Форма вызова [`pbuf_copy`](../net.lm2#L21910):**

```lm2
net\lwip\pbuf_copy(input_p_to input_p_from)
```

**Реализация C:** [pbuf.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-962)

Источник: [pbuf.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-947) · [pbuf.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:21901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21901)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:298 (lwip: pbuf_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:21901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21901)


<a id="method-capi_fc3d521819fc1b48"></a>
## `pbuf_copy_partial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | pbuf, из которого копировать данные |
| `dataptr` | `@` | buffer, предоставленный приложением |
| `len` | `u16_t` | длина копируемых данных (dataptr должен быть достаточно большим). Будет скопировано не более buf->tot_len, независимо от длины. |
| `offset` | `u16_t` | offset в buffer packet, откуда начать копирование len byte |

**Тип результата LMX:** `u16_t`.

```c
u16_t pbuf_copy_partial ( const struct pbuf * p , void * dataptr , u16_t len , u16_t offset )
```

**Результат:** количество скопированных byte или 0 в случае сбоя

**Форма вызова [`pbuf_copy_partial`](../net.lm2#L20159):**

```lm2
net\lwip\pbuf_copy_partial(input_p input_dataptr input_len input_offset)
```

**Реализация C:** [pbuf.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1061)

Источник: [pbuf.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1048) · [pbuf.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-300) · [Адаптер LMX: net.lm2:20146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:300 (lwip: pbuf_copy_partial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-300) · [Адаптер LMX: net.lm2:20146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20146)


<a id="method-capi_853cd65c1eacffcb"></a>
## `pbuf_copy_partial_pbuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p_to` | `@struct_pbuf` | pbuf назначение копии |
| `p_from` | `const: @struct_pbuf` | pbuf источник копии |
| `copy_len` | `u16_t` | количество byte для копирования |
| `offset` | `u16_t` | offset в целевом pbuf, куда копировать |

**Тип результата LMX:** `err_t`.

```c
err_t pbuf_copy_partial_pbuf ( struct pbuf * p_to , const struct pbuf * p_from , u16_t copy_len , u16_t offset )
```

**Результат:** ERR_OK, если были скопированы byte copy_len. ERR_ARG, если один из pbufs — NULL или p_from короче, чем copy_len, или p_to недостаточно велик, чтобы хранить copy_len по offset. ERR_VAL, если какой-либо из pbufs является частью queue.

**Форма вызова [`pbuf_copy_partial_pbuf`](../net.lm2#L21928):**

```lm2
net\lwip\pbuf_copy_partial_pbuf(input_p_to input_p_from input_copy_len input_offset)
```

**Реализация C:** [pbuf.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-989)

Источник: [pbuf.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-971) · [pbuf.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-299) · [Адаптер LMX: net.lm2:21915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21915)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:299 (lwip: pbuf_copy_partial_pbuf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-299) · [Адаптер LMX: net.lm2:21915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21915)


<a id="method-capi_38cb854d2ed0a991"></a>
## `pbuf_dechain`

Отключает первый pbuf от последующих pbuf в цепочке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf для расцепления |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_dechain ( struct pbuf * p )
```

**Результат:** остаток цепочки pbuf или NULL, если он был освобожден.

**Форма вызова [`pbuf_dechain`](../net.lm2#L24513):**

```lm2
net\lwip\pbuf_dechain(input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Делает field p->tot_len равным p->len.

Примечание. Не может быть вызван в queue packet.

</details>

**Реализация C:** [pbuf.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-917)

Источник: [pbuf.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-908) · [pbuf.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:24492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:297 (lwip: pbuf_dechain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:24492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24492)


<a id="method-capi_175eba5d46b20ad3"></a>
## `pbuf_fill_chksum`

Копирует данные в один pbuf (*не* в queue pbuf!) и обновляет контрольную сумму во время копирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf для копирования данных в |
| `start_offset` | `u16_t` | offset p->payload, куда копировать данные |
| `dataptr` | `const: @` | данные для копирования в pbuf |
| `len` | `u16_t` | длина данных для копирования в pbuf |
| `chksum` | `@u16_t` | pointer на контрольную сумму, которая обновляется |

**Тип результата LMX:** `err_t`.

```c
err_t pbuf_fill_chksum ( struct pbuf * p , u16_t start_offset , const void * dataptr , u16_t len , u16_t * chksum )
```

**Результат:** ERR_OK в случае успеха, еще одна ошибка, если данные не помещаются в (первый) pbuf (queue pbuf нет!)

**Форма вызова [`pbuf_fill_chksum`](../net.lm2#L22212):**

```lm2
net\lwip\pbuf_fill_chksum(input_p input_start_offset input_dataptr input_len input_chksum)
```

**Реализация C:** [pbuf.c:1374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1374)

Источник: [pbuf.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1361) · [pbuf.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:22197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22197)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:308 (lwip: pbuf_fill_chksum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-308) · [Адаптер LMX: net.lm2:22197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22197)


<a id="method-capi_79485116dcb034a4"></a>
## `pbuf_free`

примеры:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf (цепочка), которую нужно разыменовать. |

**Тип результата LMX:** `u8_t`.

```c
u8_t pbuf_free ( struct pbuf * p )
```

**Результат:** количество pbuf, которые были освобождены от головы цепочки.

**Форма вызова [`pbuf_free`](../net.lm2#L24545):**

```lm2
net\lwip\pbuf_free(input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Предполагая, что существуют цепочки a->b->c со следующими reference count, вызов pbuf_free(a) приводит к:

1->2->3  становится ...1->3
3->3->3  становится 2->3->3
1->1->2  становится ......1
2->1->1  становится 1->1->1
1->1->1  становится .......

примечание: счетчик ссылок pbuf равен количеству pointer, ссылающихся на pbuf (или на pbuf).

</details>

**Реализация C:** [pbuf.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-729)

Источник: [pbuf.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-695) · [pbuf.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-293) · [Адаптер LMX: net.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24538)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:293 (lwip: pbuf_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-293) · [Адаптер LMX: net.lm2:24538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24538)


<a id="method-capi_4b79651837d41363"></a>
## `pbuf_free_callback`

освободить pbufs или memory heap из другого context без блокировки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |

**Тип результата LMX:** `err_t`.

```c
err_t pbuf_free_callback ( struct pbuf * p )
```

**Нативный результат:** `err_t`.

**Форма вызова [`pbuf_free_callback`](../net.lm2#L24523):**

```lm2
net\lwip\pbuf_free_callback(input_p)
```

Источник: [tcpip.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-95) · [Адаптер LMX: net.lm2:24517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24517) · [tcpip.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:24517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24517)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fa7f683291442755"></a>
## `pbuf_free_header`

Аналогично pbuf_header(-size), но удаляет ссылку на заголовок pbufs для (размер >= p->len)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_pbuf` | pbufs для работы |
| `size` | `u16_t` | Количество byte, которые нужно удалить из начала списка pbuf. Пока размер >= p->len, pbufs освобождается. внимание: это противоположное направление `pbuf_header`, но принимает u16_t, а не s16_t! |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_free_header ( struct pbuf * q , u16_t size )
```

**Результат:** новая голова, пбуф

**Форма вызова [`pbuf_free_header`](../net.lm2#L22192):**

```lm2
net\lwip\pbuf_free_header(input_q input_size)
```

**Реализация C:** [pbuf.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-676)

Источник: [pbuf.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-666) · [pbuf.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:22182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22182)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:291 (lwip: pbuf_free_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:22182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22182)


<a id="method-capi_74e0b0da2544998e"></a>
## `pbuf_free_ooseq`

Попытайтесь освободить часть memory из находящихся в очереди сегментов TCP, находящихся в очереди, если у нас закончились pbufs пула. Лучше отдать приоритет новым packet, если они заканчиваются.

### Аргументы

Без аргументов.

```c
void pbuf_free_ooseq ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`pbuf_free_ooseq`](../net.lm2#L23735):**

```lm2
net\lwip\pbuf_free_ooseq()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это должно быть сделано в правильном context thread, поэтому эту function можно использовать только с NO_SYS=0  и через tcpip_callback.

</details>

**Реализация C:** [pbuf.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-128)

Источник: [pbuf.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-116) · [pbuf.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-259) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:259 (lwip: pbuf_free_ooseq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-259) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)


<a id="method-capi_f63d56856f0c5228"></a>
## `pbuf_get_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | pbuf для анализа |
| `offset` | `u16_t` | offset в p byte, который нужно вернуть |

**Тип результата LMX:** `u8_t`.

```c
u8_t pbuf_get_at ( const struct pbuf * p , u16_t offset )
```

**Результат:** byte по offset в p OR ZERO IF 'offset' >= p->tot_len

**Форма вызова [`pbuf_get_at`](../net.lm2#L20184):**

```lm2
net\lwip\pbuf_get_at(input_p input_offset)
```

**Реализация C:** [pbuf.c:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1411)

Источник: [pbuf.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1401) · [pbuf.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:20176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:315 (lwip: pbuf_get_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:20176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20176)


<a id="method-capi_7e6686b96054e8a3"></a>
## `pbuf_get_contiguous`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | pbuf, из которого копировать данные |
| `buffer` | `@` | buffer, предоставленный приложением. Может быть NULL, если вызывающий абонент не хочет копировать. В этом случае offset + len должно быть проверено на соответствие p->tot_len, поскольку вызывающая сторона не может узнать, почему возвращается NULL. |
| `bufsize` | `size_t` | размер buffer, предоставляемого приложением (когда buffer равен != NULL) |
| `len` | `u16_t` | длина данных для копирования (p и buffer должны быть достаточно большими) |
| `offset` | `u16_t` | offset в buffer packet, откуда начать копирование len byte |

**Тип результата LMX:** `@`.

```c
void * pbuf_get_contiguous ( const struct pbuf * p , void * buffer , size_t bufsize , u16_t len , u16_t offset )
```

**Результат:** - pointer на payload pbuf, если она уже непрерывна (копия не требуется)
— pointer на 'buffer', если данные не были смежными и их нужно было скопировать
- NULL при ошибке

**Форма вызова [`pbuf_get_contiguous`](../net.lm2#L20141):**

```lm2
net\lwip\pbuf_get_contiguous(input_p input_buffer input_bufsize input_len input_offset)
```

**Реализация C:** [pbuf.c:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1111)

Источник: [pbuf.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1093) · [pbuf.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:20124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20124)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:301 (lwip: pbuf_get_contiguous)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-301) · [Адаптер LMX: net.lm2:20124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20124)


<a id="method-capi_893076b6f59346b4"></a>
## `pbuf_header`

Настраивает pointer payload, чтобы скрыть или показать заголовки в payload.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf, чтобы изменить размер заголовка. |
| `header_size` | `s16_t` | Количество byte для увеличения размера заголовка, что увеличивает размер pbuf. Новое пространство находится спереди. (Использование отрицательного значения уменьшает размер заголовка.) Если header_size_increment равен 0, эта function ничего не делает и возвращает успешный результат.  Размер buffer type PBUF_ROM и PBUF_REF не может быть увеличен, поэтому вызов завершится неудачно. Выполняется проверка того, что увеличение размера заголовка не перемещает pointer payload перед началом buffer. |

**Тип результата LMX:** `u8_t`.

```c
u8_t pbuf_header ( struct pbuf * p , s16_t header_size )
```

**Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

**Форма вызова [`pbuf_header`](../net.lm2#L22117):**

```lm2
net\lwip\pbuf_header(input_p input_header_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Корректирует pointer ->payload так, чтобы в payload pbuf появилось место для заголовка (dis).

field ->payload, ->tot_len и ->len настроены.

</details>

**Реализация C:** [pbuf.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-651)

Источник: [pbuf.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-630) · [pbuf.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:22104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:286 (lwip: pbuf_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:22104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22104)


<a id="method-capi_5c1d7fd536950af0"></a>
## `pbuf_header_force`

То же, что pbuf_header, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `header_size` | `s16_t` | Знаковое изменение размера заголовка: положительное открывает предшествующие байты, отрицательное убирает их из видимых данных. † |

**Тип результата LMX:** `u8_t`.

```c
u8_t pbuf_header_force ( struct pbuf * p , s16_t header_size )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`pbuf_header_force`](../net.lm2#L22126):**

```lm2
net\lwip\pbuf_header_force(input_p input_header_size)
```

**Реализация C:** [pbuf.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-661)

Источник: [pbuf.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-656) · [pbuf.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:22104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22104) · [pbuf.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-656)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:287 (lwip: pbuf_header_force)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:22104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22104)


<a id="method-capi_1b399559c72437f7"></a>
## `pbuf_memcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | пбуф для сравнения |
| `offset` | `u16_t` | offset в p, с которого можно начать сравнение |
| `s2` | `const: @` | buffer для сравнения |
| `n` | `u16_t` | длина buffer для сравнения |

**Тип результата LMX:** `u16_t`.

```c
u16_t pbuf_memcmp ( const struct pbuf * p , u16_t offset , const void * s2 , u16_t n )
```

**Результат:** ноль, если равно, и ненулевое в противном случае (0xffff, если p слишком короткое, diffoffset+1 в противном случае)

**Форма вызова [`pbuf_memcmp`](../net.lm2#L20201):**

```lm2
net\lwip\pbuf_memcmp(input_p input_offset input_s2 input_n)
```

**Реализация C:** [pbuf.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1474)

Источник: [pbuf.c:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1462) · [pbuf.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:20189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:318 (lwip: pbuf_memcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:20189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20189)


<a id="method-capi_8966f2ef2ab887fb"></a>
## `pbuf_memfind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | pbuf для поиска, максимальная длина — 0xFFFE, поскольку 0xFFFF используется как return value «не найдено». |
| `mem` | `const: @` | найти содержимое этого buffer |
| `mem_len` | `u16_t` | длина 'mem' |
| `start_offset` | `u16_t` | offset в p, с которого следует начать поиск |

**Тип результата LMX:** `u16_t`.

```c
u16_t pbuf_memfind ( const struct pbuf * p , const void * mem , u16_t mem_len , u16_t start_offset )
```

**Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

**Форма вызова [`pbuf_memfind`](../net.lm2#L20119):**

```lm2
net\lwip\pbuf_memfind(input_p input_mem input_mem_len input_start_offset)
```

**Реализация C:** [pbuf.c:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1516)

Источник: [pbuf.c:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1503) · [pbuf.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:20106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:319 (lwip: pbuf_memfind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:20106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20106)


<a id="method-capi_25cc017e790a1539"></a>
## `pbuf_put_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf для заполнения |
| `offset` | `u16_t` | offset в p byte для записи |
| `data` | `u8_t` | byte для записи со offset в p |

```c
void pbuf_put_at ( struct pbuf * p , u16_t offset , u8_t data )
```

**Нативный результат:** `void`.

**Форма вызова [`pbuf_put_at`](../net.lm2#L22240):**

```lm2
net\lwip\pbuf_put_at(input_p input_offset input_data)
```

**Реализация C:** [pbuf.c:1451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1451)

Источник: [pbuf.c:1441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1441) · [pbuf.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-317) · [Адаптер LMX: net.lm2:22232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:317 (lwip: pbuf_put_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-317) · [Адаптер LMX: net.lm2:22232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22232)


<a id="method-capi_302077756eac27ea"></a>
## `pbuf_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf для сжатия. |
| `size` | `u16_t` | желаемая новая длина цепочки pbuf  В зависимости от желаемой длины первые несколько pbufs в цепочке могут быть пропущены и оставлены без изменений. Размер нового последнего pbuf в цепочке будет изменен, а все оставшиеся pbuf будут освобождены. |

```c
void pbuf_realloc ( struct pbuf * p , u16_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`pbuf_realloc`](../net.lm2#L22178):**

```lm2
net\lwip\pbuf_realloc(input_p input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если pbuf равен ROM/REF, , изменяются только field ->tot_len и ->len.
Примечание. Не может быть вызван в queue packet.

Примечание. Несмотря на свое название, pbuf_realloc не может увеличивать размер pbuf (цепочки).

</details>

**Реализация C:** [pbuf.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-404)

Источник: [pbuf.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-387) · [pbuf.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-282) · [Адаптер LMX: net.lm2:22170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22170)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:282 (lwip: pbuf_realloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-282) · [Адаптер LMX: net.lm2:22170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22170)


<a id="method-capi_478c20fa9a67a479"></a>
## `pbuf_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf для увеличения счетчика ссылок |

```c
void pbuf_ref ( struct pbuf * p )
```

**Нативный результат:** `void`.

**Форма вызова [`pbuf_ref`](../net.lm2#L24565):**

```lm2
net\lwip\pbuf_ref(input_p)
```

**Реализация C:** [pbuf.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-833)

Источник: [pbuf.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-825) · [pbuf.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:292 (lwip: pbuf_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:24549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24549)


<a id="method-capi_3ad1a9c7b5b5781c"></a>
## `pbuf_remove_header`

Настраивает pointer payload, чтобы скрыть заголовки в payload.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf, чтобы изменить размер заголовка. |
| `header_size` | `size_t` | Количество byte для уменьшения размера заголовка, что уменьшает размер pbuf. Если header_size_decrement равен 0, эта function ничего не делает и возвращает успешный результат. |

**Тип результата LMX:** `u8_t`.

```c
u8_t pbuf_remove_header ( struct pbuf * p , size_t header_size )
```

**Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

**Форма вызова [`pbuf_remove_header`](../net.lm2#L22165):**

```lm2
net\lwip\pbuf_remove_header(input_p input_header_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Корректирует pointer ->payload так, чтобы в payload pbuf исчезло место для заголовка.

field ->payload, ->tot_len и ->len настроены.

</details>

**Реализация C:** [pbuf.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-587)

Источник: [pbuf.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-571) · [pbuf.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-290) · [Адаптер LMX: net.lm2:22155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22155)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:290 (lwip: pbuf_remove_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-290) · [Адаптер LMX: net.lm2:22155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22155)


<a id="method-capi_79a5301de8ad5e33"></a>
## `pbuf_skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@struct_pbuf` | входной pbuf |
| `in_offset` | `u16_t` | offset для пропуска |
| `out_offset` | `@u16_t` | результирующее offset в возвращенном pbuf |

**Тип результата LMX:** `@struct_pbuf`.

```c
struct pbuf * pbuf_skip ( struct pbuf * in , u16_t in_offset , u16_t * out_offset )
```

**Результат:** pbuf в queue со offset или NULL, если offset слишком велико

**Форма вызова [`pbuf_skip`](../net.lm2#L22227):**

```lm2
net\lwip\pbuf_skip(input_in input_in_offset input_out_offset)
```

**Реализация C:** [pbuf.c:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1218)

Источник: [pbuf.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1208) · [pbuf.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-304) · [Адаптер LMX: net.lm2:22217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:304 (lwip: pbuf_skip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-304) · [Адаптер LMX: net.lm2:22217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22217)


<a id="method-capi_6b24b62f7330f10c"></a>
## `pbuf_split_64k`

Этот method изменяет «цепочку pbuf», так что ее общая длина становится меньше 64 КБ. Оставшаяся часть исходной цепочки pbuf хранится в *rest. Эта function никогда не создает новые pbufs, а разбивает существующую цепочку на две части. tot_len модифицированной queue packet, скорее всего, будет меньше 64 КБ. «queue packet» не поддерживаются этой function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | queue pbuf, которую нужно разделить |
| `rest` | `@@struct_pbuf` | pointer для хранения остатка (после первых 64 КБ) |

```c
void pbuf_split_64k ( struct pbuf * p , struct pbuf * * rest )
```

**Нативный результат:** `void`.

**Форма вызова [`pbuf_split_64k`](../net.lm2#L21943):**

```lm2
net\lwip\pbuf_split_64k(input_p input_rest)
```

**Реализация C:** [pbuf.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1153)

Источник: [pbuf.c:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1141) · [pbuf.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-312) · [Адаптер LMX: net.lm2:21933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21933)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:312 (lwip: pbuf_split_64k)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-312) · [Адаптер LMX: net.lm2:21933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21933)


<a id="method-capi_7f93c6095a920279"></a>
## `pbuf_strstr`

Найдите вхождение substr длиной substr_len в pbuf p, начните со offset start_offset.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | pbuf для поиска, максимальная длина — 0xFFFE, поскольку 0xFFFF используется как return value «не найдено». |
| `substr` | `const: @char` | string для поиска в p, максимальная длина — 0xFFFE |

**Тип результата LMX:** `u16_t`.

```c
u16_t pbuf_strstr ( const struct pbuf * p , const char * substr )
```

**Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

**Форма вызова [`pbuf_strstr`](../net.lm2#L20101):**

```lm2
net\lwip\pbuf_strstr(input_p input_substr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Найдите вхождение substr длиной substr_len в pbuf p, начните со offset start_offset.

Внимание: в отличие от strstr(), здесь не заканчивается первый \0 в string pbuf/source!

</details>

**Реализация C:** [pbuf.c:1543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1543)

Источник: [pbuf.c:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1531) · [pbuf.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-320) · [Адаптер LMX: net.lm2:20090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20090)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:320 (lwip: pbuf_strstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-320) · [Адаптер LMX: net.lm2:20090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20090)


<a id="method-capi_050ea0600c0429ae"></a>
## `pbuf_take`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_pbuf` | pbuf для заполнения данными |
| `dataptr` | `const: @` | buffer данных, предоставляемый приложением |
| `len` | `u16_t` | длина buffer данных, предоставленного приложением |

**Тип результата LMX:** `err_t`.

```c
err_t pbuf_take ( struct pbuf * buf , const void * dataptr , u16_t len )
```

**Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

**Форма вызова [`pbuf_take`](../net.lm2#L21551):**

```lm2
net\lwip\pbuf_take(input_buf input_dataptr input_len)
```

**Реализация C:** [pbuf.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1236)

Источник: [pbuf.c:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1224) · [pbuf.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:21541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:302 (lwip: pbuf_take)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:21541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21541)


<a id="method-capi_a1c04e49e5046863"></a>
## `pbuf_take_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_pbuf` | pbuf для заполнения данными |
| `dataptr` | `const: @` | buffer данных, предоставляемый приложением |
| `len` | `u16_t` | длина buffer данных, предоставленного приложением |
| `offset` | `u16_t` | offset в pbuf, куда копировать dataptr |

**Тип результата LMX:** `err_t`.

```c
err_t pbuf_take_at ( struct pbuf * buf , const void * dataptr , u16_t len , u16_t offset )
```

**Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

**Форма вызова [`pbuf_take_at`](../net.lm2#L21568):**

```lm2
net\lwip\pbuf_take_at(input_buf input_dataptr input_len input_offset)
```

**Реализация C:** [pbuf.c:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1280)

Источник: [pbuf.c:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1268) · [pbuf.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-303) · [Адаптер LMX: net.lm2:21556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21556)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:303 (lwip: pbuf_take_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-303) · [Адаптер LMX: net.lm2:21556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21556)


<a id="method-capi_a245512420a255a9"></a>
## `pbuf_try_get_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @struct_pbuf` | pbuf для анализа |
| `offset` | `u16_t` | offset в p byte, который нужно вернуть |

**Тип результата LMX:** `int`.

```c
int pbuf_try_get_at ( const struct pbuf * p , u16_t offset )
```

**Результат:** byte со offset в p [0..0xFF] OR отрицательный, если 'offset' >= p->tot_len

**Форма вызова [`pbuf_try_get_at`](../net.lm2#L20172):**

```lm2
net\lwip\pbuf_try_get_at(input_p input_offset)
```

**Реализация C:** [pbuf.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1429)

Источник: [pbuf.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-1420) · [pbuf.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:20164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20164)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Исходник C: pbuf.h:316 (lwip: pbuf_try_get_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:20164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20164)


<a id="method-capi_333f6362f10f1892"></a>
## `raw_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | RAW PCB  для привязки к локальному адресу ipaddr. |
| `ipaddr` | `const: @ip_addr_t` | локальный адрес IP для привязки. Используйте IP4_ADDR_ANY для привязки ко всем локальным интерфейсам. |

**Тип результата LMX:** `err_t`.

```c
err_t raw_bind ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )
```

**Результат:** error code lwIP.
- ERR_OK. Успешный. Никакой ошибки не произошло.
- ERR_USE. Указанный адрес IP уже привязан к другому RAW PCB..

**Форма вызова [`raw_bind`](../net.lm2#L22438):**

```lm2
net\lwip\raw_bind(input_pcb input_ipaddr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: raw_disconnect()

</details>

**Реализация C:** [raw.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-221)

Источник: [raw.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-205) · [raw.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-107) · [Адаптер LMX: net.lm2:22429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_829cc4a62fcccfc0"></a>
## `raw_bind_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | RAW PCB  для привязки к netif. |
| `netif` | `const: @struct_netif` | netif для привязки. Может быть NULL. |

```c
void raw_bind_netif ( struct raw_pcb * pcb , const struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`raw_bind_netif`](../net.lm2#L22456):**

```lm2
net\lwip\raw_bind_netif(input_pcb input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: raw_disconnect()

</details>

**Реализация C:** [raw.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-253)

Источник: [raw.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-240) · [raw.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-108) · [Адаптер LMX: net.lm2:22450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c68516c9b2f83226"></a>
## `raw_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | RAW PCB  для подключения по IP-адресу и порту удаленного доступа. |
| `ipaddr` | `const: @ip_addr_t` | удаленный адрес IP для подключения. |

**Тип результата LMX:** `err_t`.

```c
err_t raw_connect ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )
```

**Результат:** error code lwIP

**Форма вызова [`raw_connect`](../net.lm2#L22445):**

```lm2
net\lwip\raw_connect(input_pcb input_ipaddr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: raw_disconnect() и raw_sendto().

</details>

**Реализация C:** [raw.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-278)

Источник: [raw.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-263) · [raw.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-109) · [Адаптер LMX: net.lm2:22429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_36434f0a4e13a5ac"></a>
## `raw_disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | необработанную печатную плату, которую нужно отсоединить. |

```c
void raw_disconnect ( struct raw_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`raw_disconnect`](../net.lm2#L24574):**

```lm2
net\lwip\raw_disconnect(input_pcb)
```

**Реализация C:** [raw.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-304)

Источник: [raw.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-297) · [raw.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-110) · [Адаптер LMX: net.lm2:24570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24570)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_201e99688949d848"></a>
## `raw_new`

Следующие function представляют собой интерфейс прикладного уровня для кода RAW.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proto` | `u8_t` | номер протокола payload IP-адресов (например, IP_PROTO_ICMP) |

**Тип результата LMX:** `@struct_raw_pcb`.

```c
struct raw_pcb * raw_new ( u8_t proto )
```

**Нативный результат:** `struct raw_pcb *`.

**Форма вызова [`raw_new`](../net.lm2#L25483):**

```lm2
net\lwip\raw_new(input_proto)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: raw_remove()

</details>

**Реализация C:** [raw.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-596)

Источник: [raw.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-584) · [raw.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-102) · [Адаптер LMX: net.lm2:25477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25477) · [raw.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:25477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25477)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c8802426da16a2ec"></a>
## `raw_new_ip_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `u8_t` | type адреса IP, см. определения `lwip_ip_addr_type`. Если вы хотите прослушивать packet IPv4 и IPv6 (двойной stack), укажите `IPADDR_TYPE_ANY` в качестве argument и привяжите его к `IP_ANY_TYPE`. |
| `proto` | `u8_t` | номер протокола (следующий заголовок) payload packet IPv6 (например, IP6_NEXTH_ICMP6) |

**Тип результата LMX:** `@struct_raw_pcb`.

```c
struct raw_pcb * raw_new_ip_type ( u8_t type , u8_t proto )
```

**Нативный результат:** `struct raw_pcb *`.

**Форма вызова [`raw_new_ip_type`](../net.lm2#L25495):**

```lm2
net\lwip\raw_new_ip_type(input_type input_proto)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: raw_remove()

</details>

**Реализация C:** [raw.c:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-636)

Источник: [raw.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-620) · [raw.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:25487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25487)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_da251f753a81227c"></a>
## `raw_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `recv` | `raw_recv_fn` | Обработчик пакетов, доставленных сырому IP-соединению. † |
| `recv_arg` | `@` | Контекст приложения для обработчика приёма сырых пакетов. † |

```c
void raw_recv ( struct raw_pcb * pcb , raw_recv_fn recv , void * recv_arg )
```

**Нативный результат:** `void`.

**Форма вызова [`raw_recv`](../net.lm2#L22424):**

```lm2
net\lwip\raw_recv(input_pcb input_recv input_recv_arg)
```

**Реализация C:** [raw.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-334)

Источник: [raw.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:22416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22416)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_03ae4eee847a96b2"></a>
## `raw_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | RAW PCB  следует удалить. PCB удаляется из списка RAW PCB, а structure данных освобождается из memory. |

```c
void raw_remove ( struct raw_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`raw_remove`](../net.lm2#L24580):**

```lm2
net\lwip\raw_remove(input_pcb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: raw_new()

</details>

**Реализация C:** [raw.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-562)

Источник: [raw.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-552) · [raw.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:24570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24570)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e1d946b9a6b3e176"></a>
## `raw_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | необработанная печатная плата, которую нужно отправить |
| `p` | `@struct_pbuf` | payload IP для отправки |

**Тип результата LMX:** `err_t`.

```c
err_t raw_send ( struct raw_pcb * pcb , struct pbuf * p )
```

**Нативный результат:** `err_t`.

**Форма вызова [`raw_send`](../net.lm2#L22468):**

```lm2
net\lwip\raw_send(input_pcb input_p)
```

**Реализация C:** [raw.c:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-547)

Источник: [raw.c:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-538) · [raw.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:22461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22461)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3f93291dbc7b1762"></a>
## `raw_sendto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | необработанная печатная плата, которую нужно отправить |
| `p` | `@struct_pbuf` | payload IP для отправки |
| `ipaddr` | `const: @ip_addr_t` | адрес назначения packet IP |

**Тип результата LMX:** `err_t`.

```c
err_t raw_sendto ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * ipaddr )
```

**Нативный результат:** `err_t`.

**Форма вызова [`raw_sendto`](../net.lm2#L22482):**

```lm2
net\lwip\raw_sendto(input_pcb input_p input_ipaddr)
```

**Реализация C:** [raw.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-354)

Источник: [raw.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-342) · [raw.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:22473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22473)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0f60ea99136ff246"></a>
## `raw_sendto_if_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_raw_pcb` | RAW PCB используется для отправки данных |
| `p` | `@struct_pbuf` | цепочка pbufs для отправки |
| `dst_ip` | `const: @ip_addr_t` | адрес назначения IP |
| `netif` | `@struct_netif` | netif, используемый для отправки |
| `src_ip` | `const: @ip_addr_t` | исходный адрес IP |

**Тип результата LMX:** `err_t`.

```c
err_t raw_sendto_if_src ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , struct netif * netif , const ip_addr_t * src_ip )
```

**Нативный результат:** `err_t`.

**Форма вызова [`raw_sendto_if_src`](../net.lm2#L22500):**

```lm2
net\lwip\raw_sendto_if_src(input_pcb input_p input_dst_ip input_netif input_src_ip)
```

**Реализация C:** [raw.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-421)

Источник: [raw.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=ru#line-407) · [raw.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:22487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22487)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_66b15e08bfe085c8"></a>
## `sio_open`

Открывает последовательное устройство для связи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `devnum` | `u8_t` | номер устройства |

**Тип результата LMX:** `sio_fd_t`.

```c
sio_fd_t sio_open ( u8_t devnum )
```

**Результат:** handle последовательного устройства в случае успеха, NULL в противном случае

**Форма вызова [`sio_open`](../net.lm2#L25445):**

```lm2
net\lwip\sio_open(input_devnum)
```

<a id="worked-capi_66b15e08bfe085c8"></a>
**Пример на LMX · `sio_open`**

Соберём входные данные для `sio_open` в одном описании метода.

```lm2
ReadSioOpen:
    net\lwip\u8_t: devnum
    return: net\lwip\sio_fd_t
    run:
        return: net\lwip\sio_open(devnum)
```

При вызове `run` получим значение типа `sio_fd_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C — варианты исходников:** [netif/sio.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-327) · [win32/sio.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-145)

Источник: [sio.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-55) · [Адаптер LMX: net.lm2:25438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25438) · [sio.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-61) · [Адаптер LMX: net.lm2:25438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25438)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2c783adea4619989"></a>
## `sio_read`

Чтение с последовательного устройства.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |
| `data` | `@u8_t` | pointer на buffer данных для приема |
| `len` | `u32_t` | максимальная длина (в byte) данных для получения |

**Тип результата LMX:** `u32_t`.

```c
u32_t sio_read ( sio_fd_t fd , u8_t * data , u32_t len )
```

**Результат:** количество фактически полученных byte — может быть 0, если прервано sio_read_abort

**Форма вызова [`sio_read`](../net.lm2#L23122):**

```lm2
net\lwip\sio_read(input_fd input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Эта function будет заблокирована до тех пор, пока не будут получены данные. Блокировку можно отменить вызовом sio_read_abort().

</details>

**Реализация C — варианты исходников:** [netif/sio.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-314) · [win32/sio.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-239)

Источник: [sio.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-88) · [Адаптер LMX: net.lm2:23111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111) · [sio.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:23111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2f33fe80f0a9b8be"></a>
## `sio_read_abort`

Прерывает блокирующий вызов sio_read().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |

```c
void sio_read_abort ( sio_fd_t fd )
```

**Нативный результат:** `void`.

**Форма вызова [`sio_read_abort`](../net.lm2#L24840):**

```lm2
net\lwip\sio_read_abort(input_fd)
```

**Реализация C — варианты исходников:** [netif/sio.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-320) · [win32/sio.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-298)

Источник: [sio.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:24835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24835) · [sio.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-135) · [Адаптер LMX: net.lm2:24835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24835)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_979622454bff387d"></a>
## `sio_recv`

Получает один символ от последовательного устройства.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |

**Тип результата LMX:** `u8_t`.

```c
u8_t sio_recv ( sio_fd_t fd )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`sio_recv`](../net.lm2#L24831):**

```lm2
net\lwip\sio_recv(input_fd)
```

<a id="worked-capi_979622454bff387d"></a>
**Пример на LMX · `sio_recv`**

Соберём входные данные для `sio_recv` в одном описании метода.

```lm2
ReadSioRecv:
    net\lwip\sio_fd_t: fd
    return: net\lwip\u8_t
    run:
        return: net\lwip\sio_recv(fd)
```

При вызове `run` получим значение типа `u8_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Эта function будет блокироваться до тех пор, пока не будет получен символ.

</details>

**Реализация C — варианты исходников:** [netif/sio.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-265) · [win32/sio.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-218)

Источник: [sio.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:24825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24825) · [sio.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:24825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24825)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_eaff8901b85a15f4"></a>
## `sio_send`

Отправляет один символ на последовательное устройство.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `u8_t` | персонаж для отправки |
| `fd` | `sio_fd_t` | handle последовательного устройства |

```c
void sio_send ( u8_t c , sio_fd_t fd )
```

**Нативный результат:** `void`.

**Форма вызова [`sio_send`](../net.lm2#L23363):**

```lm2
net\lwip\sio_send(input_c input_fd)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Эта function будет заблокирована до тех пор, пока персонаж не будет отправлен.

</details>

**Реализация C — варианты исходников:** [netif/sio.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-232) · [win32/sio.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-203)

Источник: [sio.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-65) · [Адаптер LMX: net.lm2:23356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23356) · [sio.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-73) · [Адаптер LMX: net.lm2:23356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23356)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fc5fbddaf2b36286"></a>
## `sio_tryread`

Пытается прочитать с последовательного устройства. То же, что sio_read, но возвращает немедленно, если данные недоступны, и никогда не блокируется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |
| `data` | `@u8_t` | pointer на buffer данных для приема |
| `len` | `u32_t` | максимальная длина (в byte) данных для получения |

**Тип результата LMX:** `u32_t`.

```c
u32_t sio_tryread ( sio_fd_t fd , u8_t * data , u32_t len )
```

**Результат:** количество фактически полученных byte

**Форма вызова [`sio_tryread`](../net.lm2#L23132):**

```lm2
net\lwip\sio_tryread(input_fd input_data input_len)
```

**Реализация C:** [sio.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-259)

Источник: [sio.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:23111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111) · [sio.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:23111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_78a1036adf8bb843"></a>
## `sio_write`

Записывает на последовательное устройство.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |
| `data` | `const: @u8_t` | pointer на данные для отправки |
| `len` | `u32_t` | длина (в byte) данных для отправки |

**Тип результата LMX:** `u32_t`.

```c
u32_t sio_write ( sio_fd_t fd , const u8_t * data , u32_t len )
```

**Результат:** количество фактически отправленных byte

**Форма вызова [`sio_write`](../net.lm2#L23106):**

```lm2
net\lwip\sio_write(input_fd input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Эта function будет заблокирована до тех пор, пока не будут отправлены все данные.

</details>

**Реализация C — варианты исходников:** [netif/sio.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=ru#line-308) · [win32/sio.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=ru#line-281)

Источник: [sio.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-116) · [Адаптер LMX: net.lm2:23095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23095) · [sio.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:23095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23095)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_bd7f92798e4874c1"></a>
## `stats_display`

Отображение статистики

### Аргументы

Без аргументов.

```c
void stats_display ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`stats_display`](../net.lm2#L23741):**

```lm2
net\lwip\stats_display()
```

**Реализация C:** [stats.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-147)

Источник: [stats.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [stats.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_60e5e7a3b4cfb1e8"></a>
## `stats_display_igmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `igmp` | `@struct_stats_igmp` | Счётчики протокола групповой подписки IGMP для вывода. † |
| `name` | `const: @char` | Метка статистики протокола либо пула памяти в отчёте. † |

```c
void stats_display_igmp ( struct stats_igmp * igmp , const char * name )
```

**Нативный результат:** `void`.

**Форма вызова [`stats_display_igmp`](../net.lm2#L22511):**

```lm2
net\lwip\stats_display_igmp(input_igmp input_name)
```

**Реализация C:** [stats.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-83)

Источник: [stats.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-477) · [Адаптер LMX: net.lm2:22505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2c2cc174bd8ab8bc"></a>
## `stats_display_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@struct_stats_mem` | Счётчики использования, пикового использования и ошибок выделения пула памяти для вывода. † |
| `name` | `const: @char` | Метка статистики протокола либо пула памяти в отчёте. † |

```c
void stats_display_mem ( struct stats_mem * mem , const char * name )
```

**Нативный результат:** `void`.

**Форма вызова [`stats_display_mem`](../net.lm2#L22522):**

```lm2
net\lwip\stats_display_mem(input_mem input_name)
```

**Реализация C:** [stats.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-105)

Источник: [stats.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:22516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3e1c0bbbca1f3803"></a>
## `stats_display_memp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@struct_stats_mem` | Счётчики использования, пикового использования и ошибок выделения пула памяти для вывода. † |
| `index` | `int` | Индекс пула памяти для обозначения статистики. † |

```c
void stats_display_memp ( struct stats_mem * mem , int index )
```

**Нативный результат:** `void`.

**Форма вызова [`stats_display_memp`](../net.lm2#L22533):**

```lm2
net\lwip\stats_display_memp(input_mem input_index)
```

**Реализация C:** [stats.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-116)

Источник: [stats.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-479) · [Адаптер LMX: net.lm2:22527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22527)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d20c7c752dc413df"></a>
## `stats_display_proto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proto` | `@struct_stats_proto` | Счётчики пакетов, ошибок и потерь протокола для вывода. † |
| `name` | `const: @char` | Метка статистики протокола либо пула памяти в отчёте. † |

```c
void stats_display_proto ( struct stats_proto * proto , const char * name )
```

**Нативный результат:** `void`.

**Форма вызова [`stats_display_proto`](../net.lm2#L22544):**

```lm2
net\lwip\stats_display_proto(input_proto input_name)
```

**Реализация C:** [stats.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-64)

Источник: [stats.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:22538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9a20318f3b938bea"></a>
## `stats_display_sys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sys` | `@struct_stats_sys` | Статистика использования системных семафоров, мьютексов и почтовых ящиков для вывода. † |

```c
void stats_display_sys ( struct stats_sys * sys )
```

**Нативный результат:** `void`.

**Форма вызова [`stats_display_sys`](../net.lm2#L24589):**

```lm2
net\lwip\stats_display_sys(input_sys)
```

**Реализация C:** [stats.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-131)

Источник: [stats.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:24585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24585)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f3748e20a5b3694e"></a>
## `stats_init`

Статистика инициализации

### Аргументы

Без аргументов.

```c
void stats_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`stats_init`](../net.lm2#L23747):**

```lm2
net\lwip\stats_init()
```

**Реализация C:** [stats.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fstats.c&lang=ru#line-53)

Источник: [stats.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-309) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [stats.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fstats.h&lang=ru#line-310) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_98852c67b43f6429"></a>
## `sys_arch_mbox_fetch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | mbox, чтобы получить сообщение от |
| `msg` | `@@` | pointer, где хранится сообщение |
| `timeout` | `u32_t` | максимальное время (в миллисекундах) ожидания сообщения (0 = ждать вечно) |

**Тип результата LMX:** `u32_t`.

```c
u32_t sys_arch_mbox_fetch ( sys_mbox_t * mbox , void * * msg , u32_t timeout )
```

**Результат:** SYS_ARCH_TIMEOUT по timeout, любое другое значение, если сообщение было получено

**Форма вызова [`sys_arch_mbox_fetch`](../net.lm2#L23063):**

```lm2
net\lwip\sys_arch_mbox_fetch(input_mbox input_msg input_timeout)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-385) · [port/sys_arch.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-415) · [win32/sys_arch.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-632)

Источник: [sys.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-315) · [Адаптер LMX: net.lm2:23053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23053) · [sys.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:23053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23053)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_38419793c2274e7f"></a>
## `sys_arch_mbox_tryfetch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | mbox, чтобы получить сообщение от |
| `msg` | `@@` | pointer, где хранится сообщение |

**Тип результата LMX:** `u32_t`.

```c
u32_t sys_arch_mbox_tryfetch ( sys_mbox_t * mbox , void * * msg )
```

**Результат:** 0 (миллисекунды), если сообщение получено, или SYS_MBOX_EMPTY, если почтовый ящик пуст.

**Форма вызова [`sys_arch_mbox_tryfetch`](../net.lm2#L23048):**

```lm2
net\lwip\sys_arch_mbox_tryfetch(input_mbox input_msg)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-418) · [port/sys_arch.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-382) · [win32/sys_arch.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-672)

Источник: [sys.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:23040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23040) · [sys.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-355) · [Адаптер LMX: net.lm2:23040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23040)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b01eb6845331da9e"></a>
## `sys_arch_protect`

sys_prot_t sys_arch_protect(void)

### Аргументы

Без аргументов.

**Тип результата LMX:** `sys_prot_t`.

```c
sys_prot_t sys_arch_protect ( void )
```

**Нативный результат:** `sys_prot_t`.

**Форма вызова [`sys_arch_protect`](../net.lm2#L23547):**

```lm2
net\lwip\sys_arch_protect()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта дополнительная function выполняет защиту критической области "fast" и возвращает предыдущий уровень защиты. Эта function вызывается только во время очень коротких критических областей. Встроенная система, поддерживающая драйверы на основе ISR, возможно, захочет реализовать эту function путем отключения прерываний. Системы, основанные на задачах, возможно, захотят реализовать это, используя mutex или отключив постановку задач. Эта function должна поддерживать рекурсивные вызовы из одной и той же задачи или прерывания. Другими словами, sys_arch_protect() можно вызвать уже защищенным. В этом случае return value указывает, что оно уже защищено.

sys_arch_protect() требуется только в том случае, если ваш порт поддерживает операционную систему.

</details>

**Реализация C — варианты исходников:** [freertos/sys_arch.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-140) · [port/sys_arch.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-787) · [win32/sys_arch.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-164)

Источник: [sys_arch.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-772) · [sys.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-496) · [Адаптер LMX: net.lm2:23541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23541) · [sys.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:23541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_24ff033e527926f4"></a>
## `sys_arch_sem_wait`

semaphore основаны на 1, поскольку RAM инициализируется как 0, что будет допустимо.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sem` | `@sys_sem_t` | semaphore, которого нужно ждать |
| `timeout` | `u32_t` | timeout ожидания в миллисекундах (0 = ждать вечно) |

**Тип результата LMX:** `u32_t`.

```c
u32_t sys_arch_sem_wait ( sys_sem_t * sem , u32_t timeout )
```

**Результат:** SYS_ARCH_TIMEOUT при timeout, любое другое значение при успехе

**Форма вызова [`sys_arch_sem_wait`](../net.lm2#L23077):**

```lm2
net\lwip\sys_arch_sem_wait(input_sem input_timeout)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-283) · [port/sys_arch.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-554) · [win32/sys_arch.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-288)

Источник: [sys_arch.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Ftest%2Funit%2Farch%2Fsys_arch.c&lang=ru#line-96) · [sys.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-202) · [Адаптер LMX: net.lm2:23068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23068) · [sys.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-219) · [Адаптер LMX: net.lm2:23068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23068)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5e558bcc9f8ac685"></a>
## `sys_arch_unprotect`

void sys_arch_unprotect(sys_prot_t pval)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pval` | `sys_prot_t` | Предыдущее состояние защиты или прерываний, возвращённое sys_arch_protect, для восстановления. † |

```c
void sys_arch_unprotect ( sys_prot_t pval )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_arch_unprotect`](../net.lm2#L25240):**

```lm2
net\lwip\sys_arch_unprotect(input_pval)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта дополнительная function выполняет набор "fast" защиты критической области до значения, указанного в pval. Дополнительную информацию смотрите в документации по sys_arch_protect(). Эта function требуется только в том случае, если ваш порт поддерживает операционную систему.

</details>

**Реализация C — варианты исходников:** [freertos/sys_arch.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-165) · [port/sys_arch.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-814) · [win32/sys_arch.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-183)

Источник: [sys_arch.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-806) · [sys.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:25235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25235) · [sys_arch.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-806)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_25626c6cddee5a1d"></a>
## `sys_check_timeouts`

### Аргументы

Без аргументов.

**Тип результата LMX:** `u32_t`.

```c
u32_t sys_check_timeouts ( void )
```

**Нативный результат:** `u32_t`.

**Форма вызова [`sys_check_timeouts`](../net.lm2#L23561):**

```lm2
net\lwip\sys_check_timeouts()
```

**Реализация C:** [timeouts.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-355)

Источник: [timeouts.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-114) · [Адаптер LMX: net.lm2:23550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_70f6adfc0f1d0923"></a>
## `sys_init`

### Аргументы

Без аргументов.

```c
void sys_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_init`](../net.lm2#L23752):**

```lm2
net\lwip\sys_init()
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-109) · [port/sys_arch.c:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-762) · [win32/sys_arch.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-223)

Источник: [sys.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-434) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584) · [sys.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-439) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_db6dc9cb9846d4fb"></a>
## `sys_jiffies`

Тики/дрожания с момента включения питания.

### Аргументы

Без аргументов.

**Тип результата LMX:** `u32_t`.

```c
u32_t sys_jiffies ( void )
```

**Нативный результат:** `u32_t`.

**Форма вызова `sys_jiffies`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C — варианты исходников:** [freertos/sys_arch.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-132) · [port/sys_arch.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-750) · [win32/sys_arch.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-137)

Источник: [sys.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-442) · [Описание LMX: control_extra_lwip.lmx:1262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-1262) · [sys.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-445) · [Описание LMX: control_extra_lwip.lmx:1262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-1262)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c2f3868ad2a59d53"></a>
## `sys_mbox_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | mbox удалить |

```c
void sys_mbox_free ( sys_mbox_t * mbox )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_mbox_free`](../net.lm2#L24713):**

```lm2
net\lwip\sys_mbox_free(input_mbox)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-440) · [port/sys_arch.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-285) · [win32/sys_arch.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-548)

Источник: [sys.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-361) · [Адаптер LMX: net.lm2:24709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709) · [sys.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-369) · [Адаптер LMX: net.lm2:24709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f37375bafa236685"></a>
## `sys_mbox_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | pointer на mbox для создания |
| `size` | `int` | (минимальное) количество сообщений в этом ящике |

**Тип результата LMX:** `err_t`.

```c
err_t sys_mbox_new ( sys_mbox_t * mbox , int size )
```

**Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

**Форма вызова [`sys_mbox_new`](../net.lm2#L23007):**

```lm2
net\lwip\sys_mbox_new(input_mbox input_size)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-321) · [port/sys_arch.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-264) · [win32/sys_arch.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-526)

Источник: [sys.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-271) · [Адаптер LMX: net.lm2:22999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22999) · [sys.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-285) · [Адаптер LMX: net.lm2:22999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22999)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a6990bc9af7d707d"></a>
## `sys_mbox_post`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | mbox, чтобы опубликовать сообщение |
| `msg` | `@` | сообщение для публикации (внимание: может быть NULL) |

```c
void sys_mbox_post ( sys_mbox_t * mbox , void * msg )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_mbox_post`](../net.lm2#L23035):**

```lm2
net\lwip\sys_mbox_post(input_mbox input_msg)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-336) · [port/sys_arch.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-345) · [win32/sys_arch.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-565)

Источник: [sys.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-286) · [Адаптер LMX: net.lm2:23029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23029) · [sys.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-294) · [Адаптер LMX: net.lm2:23029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23029)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5afab5e4af7617e0"></a>
## `sys_mbox_set_invalid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | Дескриптор системного ящика, мьютекса либо семафора, состояние действительности которого запрашивается или сбрасывается. † |

```c
void sys_mbox_set_invalid ( sys_mbox_t * mbox )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_mbox_set_invalid`](../net.lm2#L24718):**

```lm2
net\lwip\sys_mbox_set_invalid(input_mbox)
```

Источник: [sys.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-382) · [Адаптер LMX: net.lm2:24709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709) · [sys.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-389) · [Адаптер LMX: net.lm2:24709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709) · [sys.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-382) · [Адаптер LMX: net.lm2:24709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1e72565c69fbb3e9"></a>
## `sys_mbox_trypost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | mbox, чтобы опубликовать сообщение |
| `msg` | `@` | сообщение для публикации (внимание: может быть NULL) |

**Тип результата LMX:** `err_t`.

```c
err_t sys_mbox_trypost ( sys_mbox_t * mbox , void * msg )
```

**Нативный результат:** `err_t`.

**Форма вызова [`sys_mbox_trypost`](../net.lm2#L23019):**

```lm2
net\lwip\sys_mbox_trypost(input_mbox input_msg)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-347) · [port/sys_arch.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-302) · [win32/sys_arch.c:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-591)

Источник: [sys.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:23012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012) · [sys.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-304) · [Адаптер LMX: net.lm2:23012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_cf19824a7ab09058"></a>
## `sys_mbox_trypost_fromisr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | mbox, чтобы опубликовать сообщение |
| `msg` | `@` | сообщение для публикации (внимание: может быть NULL) |

**Тип результата LMX:** `err_t`.

```c
err_t sys_mbox_trypost_fromisr ( sys_mbox_t * mbox , void * msg )
```

**Нативный результат:** `err_t`.

**Форма вызова [`sys_mbox_trypost_fromisr`](../net.lm2#L23025):**

```lm2
net\lwip\sys_mbox_trypost_fromisr(input_mbox input_msg)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-364) · [port/sys_arch.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-339) · [win32/sys_arch.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-626)

Источник: [sys.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-305) · [Адаптер LMX: net.lm2:23012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012) · [sys.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:23012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23012)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0d88fc9c0d0eaf71"></a>
## `sys_mbox_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mbox` | `@sys_mbox_t` | Дескриптор системного ящика, мьютекса либо семафора, состояние действительности которого запрашивается или сбрасывается. † |

**Тип результата LMX:** `int`.

```c
int sys_mbox_valid ( sys_mbox_t * mbox )
```

**Нативный результат:** `int`.

**Форма вызова [`sys_mbox_valid`](../net.lm2#L24705):**

```lm2
net\lwip\sys_mbox_valid(input_mbox)
```

<a id="worked-capi_0d88fc9c0d0eaf71"></a>
**Пример на LMX · `sys_mbox_valid`**

Сверим ответ `sys_mbox_valid` с контрольным значением `expected` того же типа.

```lm2
int: observed := net\lwip\sys_mbox_valid(mbox)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

Источник: [sys.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:24700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24700) · [sys.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-379) · [Адаптер LMX: net.lm2:24700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24700) · [sys.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:24700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24700)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_80bd15115e920c42"></a>
## `sys_msleep`

Поспать несколько мс. timeout не обрабатываются во время сна.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ms` | `u32_t` | количество миллисекунд до сна |

```c
void sys_msleep ( u32_t ms )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_msleep`](../net.lm2#L25392):**

```lm2
net\lwip\sys_msleep(input_ms)
```

**Реализация C:** [sys.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fsys.c&lang=ru#line-135)

Источник: [sys.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fsys.c&lang=ru#line-129) · [sys.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-262) · [Адаптер LMX: net.lm2:25387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25387) · [sys.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-266) · [Адаптер LMX: net.lm2:25387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25387)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_49382c0187396a41"></a>
## `sys_mutex_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@sys_mutex_t` | mutex, который нужно удалить |

```c
void sys_mutex_free ( sys_mutex_t * mutex )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_mutex_free`](../net.lm2#L24747):**

```lm2
net\lwip\sys_mutex_free(input_mutex)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-236) · [port/sys_arch.c:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-664) · [win32/sys_arch.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-356)

Источник: [sys.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-155) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3a1a17bd4483e701"></a>
## `sys_mutex_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@sys_mutex_t` | mutex для lock |

```c
void sys_mutex_lock ( sys_mutex_t * mutex )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_mutex_lock`](../net.lm2#L24752):**

```lm2
net\lwip\sys_mutex_lock(input_mutex)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-214) · [port/sys_arch.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-648) · [win32/sys_arch.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-371)

Источник: [sys.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-138) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-143) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_99239eb2c34ee346"></a>
## `sys_mutex_new`

Создать новый mutex

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@sys_mutex_t` | pointer на mutex, который нужно создать |

**Тип результата LMX:** `err_t`.

```c
err_t sys_mutex_new ( sys_mutex_t * mutex )
```

**Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

**Форма вызова [`sys_mutex_new`](../net.lm2#L24730):**

```lm2
net\lwip\sys_mutex_new(input_mutex)
```

<a id="worked-capi_99239eb2c34ee346"></a>
**Пример на LMX · `sys_mutex_new`**

Вызовем `sys_mutex_new` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\lwip\err_t: observed := net\lwip\sys_mutex_new(mutex)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C — варианты исходников:** [freertos/sys_arch.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-200) · [port/sys_arch.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-630) · [win32/sys_arch.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-332)

Источник: [sys_arch.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-198) · [sys.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-123) · [Адаптер LMX: net.lm2:24723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24723) · [sys.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-137) · [Адаптер LMX: net.lm2:24723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24723)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_52b65579d984d10b"></a>
## `sys_mutex_set_invalid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@sys_mutex_t` | Дескриптор системного ящика, мьютекса либо семафора, состояние действительности которого запрашивается или сбрасывается. † |

```c
void sys_mutex_set_invalid ( sys_mutex_t * mutex )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_mutex_set_invalid`](../net.lm2#L24757):**

```lm2
net\lwip\sys_mutex_set_invalid(input_mutex)
```

Источник: [sys.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-167) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-174) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-167) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a72fac059250d58a"></a>
## `sys_mutex_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@sys_mutex_t` | mutex для разблокировки |

```c
void sys_mutex_unlock ( sys_mutex_t * mutex )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_mutex_unlock`](../net.lm2#L24762):**

```lm2
net\lwip\sys_mutex_unlock(input_mutex)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-225) · [port/sys_arch.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-656) · [win32/sys_arch.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-384)

Источник: [sys.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-144) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743) · [sys.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-149) · [Адаптер LMX: net.lm2:24743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24743)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_209d7e1a46008e60"></a>
## `sys_mutex_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@sys_mutex_t` | Дескриптор системного ящика, мьютекса либо семафора, состояние действительности которого запрашивается или сбрасывается. † |

**Тип результата LMX:** `int`.

```c
int sys_mutex_valid ( sys_mutex_t * mutex )
```

**Нативный результат:** `int`.

**Форма вызова [`sys_mutex_valid`](../net.lm2#L24739):**

```lm2
net\lwip\sys_mutex_valid(input_mutex)
```

Источник: [sys.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:24734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24734) · [sys.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-164) · [Адаптер LMX: net.lm2:24734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24734) · [sys.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-157) · [Адаптер LMX: net.lm2:24734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24734)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a863350c59bb80f6"></a>
## `sys_now`

Время

### Аргументы

Без аргументов.

**Тип результата LMX:** `u32_t`.

```c
u32_t sys_now ( void )
```

**Нативный результат:** `u32_t`.

**Форма вызова `sys_now`:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

**Реализация C — варианты исходников:** [freertos/sys_arch.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-125) · [port/sys_arch.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-736) · [win32/sys_arch.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-143)

Источник: [sys_arch.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-734) · [sys.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-453) · [Описание LMX: control_extra_lwip.lmx:1294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-1294) · [sys.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-461) · [Описание LMX: control_extra_lwip.lmx:1294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=ru#line-1294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fd04b7af1384e231"></a>
## `sys_restart_timeouts`

Перебазируйте время timeout на текущее время. Это необходимо, если sys_check_timeouts() не вызывалась в течение длительного времени (например, в целях экономии энергии), чтобы предотвратить вызов всех таймерных function этого периода.

### Аргументы

Без аргументов.

```c
void sys_restart_timeouts ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_restart_timeouts`](../net.lm2#L23759):**

```lm2
net\lwip\sys_restart_timeouts()
```

**Реализация C:** [timeouts.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-409)

Источник: [timeouts.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-403) · [timeouts.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-113) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_74dac9b2ba17e33b"></a>
## `sys_sem_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sem` | `@sys_sem_t` | semaphore для удаления |

```c
void sys_sem_free ( sys_sem_t * sem )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_sem_free`](../net.lm2#L24780):**

```lm2
net\lwip\sys_sem_free(input_sem)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-310) · [port/sys_arch.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-616) · [win32/sys_arch.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-272)

Источник: [sys.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-220) · [Адаптер LMX: net.lm2:24776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776) · [sys.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-225) · [Адаптер LMX: net.lm2:24776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2def166d35437e7a"></a>
## `sys_sem_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sem` | `@sys_sem_t` | pointer на semaphore для создания |
| `count` | `u8_t` | начальный счет semaphore |

**Тип результата LMX:** `err_t`.

```c
err_t sys_sem_new ( sys_sem_t * sem , u8_t count )
```

**Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

**Форма вызова [`sys_sem_new`](../net.lm2#L23090):**

```lm2
net\lwip\sys_sem_new(input_sem input_count)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-249) · [port/sys_arch.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-484) · [win32/sys_arch.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-240)

Источник: [sys.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-180) · [Адаптер LMX: net.lm2:23082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23082) · [sys.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-195) · [Адаптер LMX: net.lm2:23082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23082)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e1d0ceb7cdca95fa"></a>
## `sys_sem_set_invalid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sem` | `@sys_sem_t` | Дескриптор системного ящика, мьютекса либо семафора, состояние действительности которого запрашивается или сбрасывается. † |

```c
void sys_sem_set_invalid ( sys_sem_t * sem )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_sem_set_invalid`](../net.lm2#L24785):**

```lm2
net\lwip\sys_sem_set_invalid(input_sem)
```

Источник: [sys.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-239) · [Адаптер LMX: net.lm2:24776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776) · [sys.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-246) · [Адаптер LMX: net.lm2:24776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776) · [sys.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-239) · [Адаптер LMX: net.lm2:24776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5053e23d837036d9"></a>
## `sys_sem_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sem` | `@sys_sem_t` | semaphore для подачи сигнала |

```c
void sys_sem_signal ( sys_sem_t * sem )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_sem_signal`](../net.lm2#L24790):**

```lm2
net\lwip\sys_sem_signal(input_sem)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-270) · [port/sys_arch.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-589) · [win32/sys_arch.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-319)

Источник: [sys.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-196) · [Адаптер LMX: net.lm2:24776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776) · [sys.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:24776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24776)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1d84b6040dc76b8d"></a>
## `sys_sem_valid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sem` | `@sys_sem_t` | Дескриптор системного ящика, мьютекса либо семафора, состояние действительности которого запрашивается или сбрасывается. † |

**Тип результата LMX:** `int`.

```c
int sys_sem_valid ( sys_sem_t * sem )
```

**Нативный результат:** `int`.

**Форма вызова [`sys_sem_valid`](../net.lm2#L24772):**

```lm2
net\lwip\sys_sem_valid(input_sem)
```

Источник: [sys.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-229) · [Адаптер LMX: net.lm2:24767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24767) · [sys.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-236) · [Адаптер LMX: net.lm2:24767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24767) · [sys.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-229) · [Адаптер LMX: net.lm2:24767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24767)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6fd6419047b6e631"></a>
## `sys_thread_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | удобочитаемое имя thread (используется в целях отладки) |
| `thread` | `lwip_thread_fn` | function thread |
| `arg` | `@` | parameter передан в 'thread' |
| `stacksize` | `int` | размер stack в byte для нового thread (может игнорироваться портами) |
| `prio` | `int` | приоритет нового thread (может игнорироваться портами) |

**Тип результата LMX:** `sys_thread_t`.

```c
sys_thread_t sys_thread_new ( const char * name , lwip_thread_fn thread , void * arg , int stacksize , int prio )
```

**Нативный результат:** `sys_thread_t`.

**Форма вызова [`sys_thread_new`](../net.lm2#L19226):**

```lm2
net\lwip\sys_thread_new(input_name input_thread input_arg input_stacksize input_prio)
```

**Реализация C — варианты исходников:** [freertos/sys_arch.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=ru#line-462) · [port/sys_arch.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=ru#line-191) · [win32/sys_arch.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=ru#line-448)

Источник: [sys.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-405) · [Адаптер LMX: net.lm2:19213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19213) · [sys.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=ru#line-420) · [Адаптер LMX: net.lm2:19213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-19213)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3d6ab7288210ac79"></a>
## `sys_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msecs` | `u32_t` | Задержка до вызова обработчика тайм-аута, в миллисекундах. † |
| `handler` | `sys_timeout_handler` | Обработчик тайм-аута, планируемый в очереди таймеров TCP/IP либо удаляемый из неё. † |
| `arg` | `@` | Контекст приложения для запланированного обработчика тайм-аута или инициализации. † |

```c
void sys_timeout ( u32_t msecs , sys_timeout_handler handler , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_timeout`](../net.lm2#L23260):**

```lm2
net\lwip\sys_timeout(input_msecs input_handler input_arg)
```

**Реализация C:** [timeouts.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-290)

Источник: [timeouts.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-109) · [Адаптер LMX: net.lm2:23252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5e2f5a19580707ce"></a>
## `sys_timeout_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msecs` | `u32_t` | Задержка до вызова обработчика тайм-аута, в миллисекундах. † |
| `handler` | `sys_timeout_handler` | Обработчик тайм-аута, планируемый в очереди таймеров TCP/IP либо удаляемый из неё. † |
| `arg` | `@` | Контекст приложения для запланированного обработчика тайм-аута или инициализации. † |
| `handler_name` | `const: @char` | Диагностическое имя запланированного обработчика тайм-аута. † |

```c
void sys_timeout_debug ( u32_t msecs , sys_timeout_handler handler , void * arg , const char * handler_name )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_timeout_debug`](../net.lm2#L23275):**

```lm2
net\lwip\sys_timeout_debug(input_msecs input_handler input_arg input_handler_name)
```

Источник: [timeouts.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-106) · [Адаптер LMX: net.lm2:23265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23265)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b3ff98232ccc4863"></a>
## `sys_timeouts_get_next_timeout`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@@struct_sys_timeo`.

```c
struct sys_timeo * * sys_timeouts_get_next_timeout ( void )
```

**Нативный результат:** `struct sys_timeo * *`.

**Форма вызова [`sys_timeouts_get_next_timeout`](../net.lm2#L23502):**

```lm2
net\lwip\sys_timeouts_get_next_timeout()
```

**Реализация C:** [timeouts.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-128)

Источник: [timeouts.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-118) · [Адаптер LMX: net.lm2:23497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23497)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e561a089aebeabfd"></a>
## `sys_timeouts_init`

Инициализируйте этот модуль

### Аргументы

Без аргументов.

```c
void sys_timeouts_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_timeouts_init`](../net.lm2#L23765):**

```lm2
net\lwip\sys_timeouts_init()
```

**Реализация C:** [timeouts.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-264)

Источник: [timeouts.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-263) · [timeouts.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-103) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_1c1b01f223e6cbe1"></a>
## `sys_timeouts_sleeptime`

Возвращает время, оставшееся до наступления следующего timeout. Если timeout не поставлены в очередь, возвращается 0xffffffff.

### Аргументы

Без аргументов.

**Тип результата LMX:** `u32_t`.

```c
u32_t sys_timeouts_sleeptime ( void )
```

**Нативный результат:** `u32_t`.

**Форма вызова [`sys_timeouts_sleeptime`](../net.lm2#L23567):**

```lm2
net\lwip\sys_timeouts_sleeptime()
```

**Реализация C:** [timeouts.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-431)

Источник: [timeouts.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-427) · [timeouts.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-115) · [Адаптер LMX: net.lm2:23550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23550)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_0441da45e245430f"></a>
## `sys_untimeout`

Просмотрите список timeout (только для этой задачи) и удалите первую соответствующую запись (последующие записи остаются нетронутыми), даже если timeout еще не сработал.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handler` | `sys_timeout_handler` | callback, которая будет вызываться по timeout |
| `arg` | `@` | argument callback, который будет передан обработчику |

```c
void sys_untimeout ( sys_timeout_handler handler , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`sys_untimeout`](../net.lm2#L23174):**

```lm2
net\lwip\sys_untimeout(input_handler input_arg)
```

**Реализация C:** [timeouts.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-317)

Источник: [timeouts.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftimeouts.c&lang=ru#line-308) · [timeouts.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftimeouts.h&lang=ru#line-112) · [Адаптер LMX: net.lm2:23166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_921dcc2562d70518"></a>
## `tcp_abort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | плата TCP для прерывания |

```c
void tcp_abort ( struct tcp_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_abort`](../net.lm2#L24614):**

```lm2
net\lwip\tcp_abort(input_pcb)
```

**Реализация C:** [tcp.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-638)

Источник: [tcp.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-626) · [tcp.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-466) · [Адаптер LMX: net.lm2:24610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24610) · [tcp.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-469) · [Адаптер LMX: net.lm2:24610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24610)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_5d2be99586b60472"></a>
## `tcp_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb, чтобы установить callback принятия |
| `accept` | `tcp_accept_fn` | callback для вызова этой платы, когда соединение LISTENing было подключено к другому хосту |

```c
void tcp_accept ( struct tcp_pcb * pcb , tcp_accept_fn accept )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_accept`](../net.lm2#L22663):**

```lm2
net\lwip\tcp_accept(input_pcb input_accept)
```

**Реализация C:** [tcp.c:2086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2086)

Источник: [tcp.c:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2075) · [tcp.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-419) · [Адаптер LMX: net.lm2:22656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22656)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2fe60f7cb5be5ca6"></a>
## `tcp_arg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb для установки argument callback |
| `arg` | `@` | void argument-pointer для передачи в callback |

```c
void tcp_arg ( struct tcp_pcb * pcb , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_arg`](../net.lm2#L22605):**

```lm2
net\lwip\tcp_arg(input_pcb input_arg)
```

**Реализация C:** [tcp.c:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1997)

Источник: [tcp.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1986) · [tcp.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-414) · [Адаптер LMX: net.lm2:22599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_83a063b15dbf558e"></a>
## `tcp_backlog_accepted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | плата подключения, которая теперь полностью принята (или закрыта/прервана) |

```c
void tcp_backlog_accepted ( struct tcp_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_backlog_accepted`](../net.lm2#L24619):**

```lm2
net\lwip\tcp_backlog_accepted(input_pcb)
```

**Реализация C:** [tcp.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-317)

Источник: [tcp.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-307) · [tcp.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-449) · [Адаптер LMX: net.lm2:24610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24610)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f73c96ea6e68a8de"></a>
## `tcp_backlog_delayed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | соединительная плата, которая еще не полностью принята |

```c
void tcp_backlog_delayed ( struct tcp_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_backlog_delayed`](../net.lm2#L24624):**

```lm2
net\lwip\tcp_backlog_delayed(input_pcb)
```

**Реализация C:** [tcp.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-294)

Источник: [tcp.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-283) · [tcp.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-448) · [Адаптер LMX: net.lm2:24610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24610)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_dddf693fb50c4884"></a>
## `tcp_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb для привязки (проверка не выполняется, привязана ли уже эта плата!) |
| `ipaddr` | `const: @ip_addr_t` | локальный IP-адрес для привязки (используйте IPx_ADDR_ANY для привязки к любому локальному адресу |
| `port` | `u16_t` | локальный порт для привязки |

**Тип результата LMX:** `err_t`.

```c
err_t tcp_bind ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Результат:** ERR_USE, если порт уже используется. ERR_VAL, если привязка не удалась, поскольку PCB не находится в допустимом состоянии. ERR_OK, если привязка.

**Форма вызова [`tcp_bind`](../net.lm2#L22621):**

```lm2
net\lwip\tcp_bind(input_pcb input_ipaddr input_port)
```

**Реализация C:** [tcp.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-662)

Источник: [tcp.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-643) · [tcp.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-458) · [Адаптер LMX: net.lm2:22610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22610)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9542d41d1d963855"></a>
## `tcp_bind_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb для привязки. |
| `netif` | `const: @struct_netif` | нетиф для привязки. Может быть NULL. |

```c
void tcp_bind_netif ( struct tcp_pcb * pcb , const struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_bind_netif`](../net.lm2#L22651):**

```lm2
net\lwip\tcp_bind_netif(input_pcb input_netif)
```

**Реализация C:** [tcp.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-764)

Источник: [tcp.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-753) · [tcp.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-460) · [Адаптер LMX: net.lm2:22645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22645)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_79c1d9205fc4c646"></a>
## `tcp_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb, чтобы закрыть |

**Тип результата LMX:** `err_t`.

```c
err_t tcp_close ( struct tcp_pcb * pcb )
```

**Результат:** ERR_OK, если соединение было закрыто, другой err_t, если закрытие не удалось и плата не освобождена

**Форма вызова [`tcp_close`](../net.lm2#L24600):**

```lm2
net\lwip\tcp_close(input_pcb)
```

**Реализация C:** [tcp.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-484)

Источник: [tcp.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-462) · [tcp.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:24594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24594)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_79d6cadf5474cbf2"></a>
## `tcp_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb, используемый для установления соединения |
| `ipaddr` | `const: @ip_addr_t` | удаленный IP-адрес для подключения |
| `port` | `u16_t` | удаленный TCP-порт для подключения |
| `connected` | `tcp_connected_fn` | callback для вызова при подключении (в случае ошибки будет вызван callback по ошибке) |

**Тип результата LMX:** `err_t`.

```c
err_t tcp_connect ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port , tcp_connected_fn connected )
```

**Результат:** ERR_VAL, если указаны недопустимые argument. ERR_OK, если запрос на соединение отправлен. Другие значения err_t, если запрос на соединение не может быть отправлен.

**Форма вызова [`tcp_connect`](../net.lm2#L22640):**

```lm2
net\lwip\tcp_connect(input_pcb input_ipaddr input_port input_connected)
```

**Реализация C:** [tcp.c:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1071)

Источник: [tcp.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1041) · [tcp.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-461) · [Адаптер LMX: net.lm2:22626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22626)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ee8c62a023e6f0af"></a>
## `tcp_debug_state_str`

flag для parameter "apiflags" в tcp_write

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `enum_tcp_state` | Значение перечисления состояния соединения TCP, диагностическое имя которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
const char * tcp_debug_state_str ( enum tcp_state s )
```

**Нативный результат:** `const char *`.

**Форма вызова [`tcp_debug_state_str`](../net.lm2#L18963):**

```lm2
net\lwip\tcp_debug_state_str(input_s)
```

**Реализация C:** [tcp.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2364)

Источник: [tcpbase.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:18957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18957) · [tcpbase.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:18957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18957) · [tcpbase.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:18957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-18957)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_53e0eeedae030c18"></a>
## `tcp_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb, чтобы установить callback при ошибке |
| `err` | `tcp_err_fn` | callback для вызова этой платы, когда в соединении произошла фатальная ошибка |

```c
void tcp_err ( struct tcp_pcb * pcb , tcp_err_fn err )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_err`](../net.lm2#L22674):**

```lm2
net\lwip\tcp_err(input_pcb input_err)
```

**Реализация C:** [tcp.c:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2066)

Источник: [tcp.c:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2049) · [tcp.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:22668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22668)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e0a3063fa1672ab5"></a>
## `tcp_ext_arg_alloc_id`

для совместимости со старой реализацией

### Аргументы

Без аргументов.

**Тип результата LMX:** `u8_t`.

```c
u8_t tcp_ext_arg_alloc_id ( void )
```

**Нативный результат:** `u8_t`.

**Форма вызова [`tcp_ext_arg_alloc_id`](../net.lm2#L23581):**

```lm2
net\lwip\tcp_ext_arg_alloc_id()
```

**Реализация C:** [tcp.c:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2581)

Источник: [tcp.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-484) · [Адаптер LMX: net.lm2:23570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23570) · [tcp.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-488) · [Адаптер LMX: net.lm2:23570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23570)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f04e05a435d854d5"></a>
## `tcp_ext_arg_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `const: @struct_tcp_pcb` | tcp_pcb для которого задать данные |
| `id` | `u8_t` | index ext_args для установки (выделен через `tcp_ext_arg_alloc_id`) |

**Тип результата LMX:** `@`.

```c
void * tcp_ext_arg_get ( const struct tcp_pcb * pcb , u8_t id )
```

**Результат:** pointer данных по данному index

**Форма вызова [`tcp_ext_arg_get`](../net.lm2#L20214):**

```lm2
net\lwip\tcp_ext_arg_get(input_pcb input_id)
```

**Реализация C:** [tcp.c:2641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2641)

Источник: [tcp.c:2633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2633) · [tcp.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:20206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-20206)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2cfddc7b0fb2aec2"></a>
## `tcp_ext_arg_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb для которого задать данные |
| `id` | `u8_t` | index ext_args для установки (выделен через `tcp_ext_arg_alloc_id`) |
| `arg` | `@` | pointer данных для установки |

```c
void tcp_ext_arg_set ( struct tcp_pcb * pcb , u8_t id , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_ext_arg_set`](../net.lm2#L22770):**

```lm2
net\lwip\tcp_ext_arg_set(input_pcb input_id input_arg)
```

**Реализация C:** [tcp.c:2623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2623)

Источник: [tcp.c:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2615) · [tcp.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-490) · [Адаптер LMX: net.lm2:22762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4c9c6a82ccf13d45"></a>
## `tcp_ext_arg_set_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb, для которого установить callback |
| `id` | `u8_t` | index ext_args для установки (выделен через `tcp_ext_arg_alloc_id`) |
| `callbacks` | `const: @struct_tcp_ext_arg_callbacks` | таблица callback (константная, поскольку на нее ссылаются, а не копируют!) |

```c
void tcp_ext_arg_set_callbacks ( struct tcp_pcb * pcb , u8_t id , const struct tcp_ext_arg_callbacks * const callbacks )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_ext_arg_set_callbacks`](../net.lm2#L22757):**

```lm2
net\lwip\tcp_ext_arg_set_callbacks(input_pcb input_id input_callbacks)
```

**Реализация C:** [tcp.c:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2604)

Источник: [tcp.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2595) · [tcp.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-489) · [Адаптер LMX: net.lm2:22748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22748)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b3c5bd93c93594f9"></a>
## `tcp_listen_with_backlog`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | оригинальный tcp_pcb |
| `backlog` | `u8_t` | лимит queue входящих соединений |

**Тип результата LMX:** `@struct_tcp_pcb`.

```c
struct tcp_pcb * tcp_listen_with_backlog ( struct tcp_pcb * pcb , u8_t backlog )
```

**Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

**Форма вызова [`tcp_listen_with_backlog`](../net.lm2#L22733):**

```lm2
net\lwip\tcp_listen_with_backlog(input_pcb input_backlog)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
tpcb = tcp_listen_with_backlog(tpcb, отставание);

</details>

**Реализация C:** [tcp.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-826)

Источник: [tcp.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-792) · [tcp.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-465) · [Адаптер LMX: net.lm2:22725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22725)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e7c9200156bce560"></a>
## `tcp_listen_with_backlog_and_err`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | оригинальный tcp_pcb |
| `backlog` | `u8_t` | лимит queue входящих соединений |
| `err` | `@err_t` | когда возвращается NULL, он содержит причину ошибки |

**Тип результата LMX:** `@struct_tcp_pcb`.

```c
struct tcp_pcb * tcp_listen_with_backlog_and_err ( struct tcp_pcb * pcb , u8_t backlog , err_t * err )
```

**Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

**Форма вызова [`tcp_listen_with_backlog_and_err`](../net.lm2#L22785):**

```lm2
net\lwip\tcp_listen_with_backlog_and_err(input_pcb input_backlog input_err)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
tpcb = tcp_listen_with_backlog_and_err(tpcb, отставание, &err);

</details>

**Реализация C:** [tcp.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-849)

Источник: [tcp.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-832) · [tcp.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-464) · [Адаптер LMX: net.lm2:22775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22775)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_ed342546807edecb"></a>
## `tcp_new`

Интерфейс прикладной программы:

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_tcp_pcb`.

```c
struct tcp_pcb * tcp_new ( void )
```

**Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

**Форма вызова [`tcp_new`](../net.lm2#L23529):**

```lm2
net\lwip\tcp_new()
```

<a id="worked-capi_ed342546807edecb"></a>
**Пример на LMX · `tcp_new`**

Сохраним адрес, возвращённый `tcp_new`, и проверим его перед обращением к данным.

```lm2
@net\lwip\struct_tcp_pcb: address := net\lwip\tcp_new()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [tcp.c:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1953)

Источник: [tcp.c:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1937) · [tcp.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-410) · [Адаптер LMX: net.lm2:23522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23522) · [tcp.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-411) · [Адаптер LMX: net.lm2:23522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23522)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9536ed613bcc31d2"></a>
## `tcp_new_ip_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `u8_t` | type адреса IP, см. определения `lwip_ip_addr_type`. Если вы хотите прослушивать соединения IPv4 и IPv6 (двойной stack), укажите `IPADDR_TYPE_ANY` в качестве argument и привяжите его к `IP_ANY_TYPE`. |

**Тип результата LMX:** `@struct_tcp_pcb`.

```c
struct tcp_pcb * tcp_new_ip_type ( u8_t type )
```

**Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

**Форма вызова [`tcp_new_ip_type`](../net.lm2#L25506):**

```lm2
net\lwip\tcp_new_ip_type(input_type)
```

**Реализация C:** [tcp.c:1971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1971)

Источник: [tcp.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1958) · [tcp.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-412) · [Адаптер LMX: net.lm2:25499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25499)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d34d9d4475a2cdf1"></a>
## `tcp_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | Блок управления протоколом для соединения TCP для отправки данных |

**Тип результата LMX:** `err_t`.

```c
err_t tcp_output ( struct tcp_pcb * pcb )
```

**Результат:** ERR_OK, если данные были отправлены или нечего отправить другой err_t при ошибке

**Форма вызова [`tcp_output`](../net.lm2#L24606):**

```lm2
net\lwip\tcp_output(input_pcb)
```

<a id="worked-capi_d34d9d4475a2cdf1"></a>
**Пример на LMX · `tcp_output`**

Вызовем `tcp_output` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\lwip\err_t: observed := net\lwip\tcp_output(pcb)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [tcp_out.c:1241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-1241)

Источник: [tcp_out.c:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-1232) · [tcp.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-478) · [Адаптер LMX: net.lm2:24594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24594)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e175607d83e8ae11"></a>
## `tcp_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `poll` | `tcp_poll_fn` | Обработчик, периодически вызываемый при бездействии TCP-соединения. † |
| `interval` | `u8_t` | Интервал опроса в тактах медленного таймера TCP. † |

```c
void tcp_poll ( struct tcp_pcb * pcb , tcp_poll_fn poll , u8_t interval )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_poll`](../net.lm2#L22687):**

```lm2
net\lwip\tcp_poll(input_pcb input_poll input_interval)
```

**Реализация C:** [tcp.c:2115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2115)

Источник: [tcp.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-421) · [Адаптер LMX: net.lm2:22679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22679)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_121d8810588f7bc0"></a>
## `tcp_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb для установки callback при получении |
| `recv` | `tcp_recv_fn` | callback для вызова этой платы при получении данных |

```c
void tcp_recv ( struct tcp_pcb * pcb , tcp_recv_fn recv )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_recv`](../net.lm2#L22698):**

```lm2
net\lwip\tcp_recv(input_pcb input_recv)
```

**Реализация C:** [tcp.c:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2020)

Источник: [tcp.c:2008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2008) · [tcp.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-416) · [Адаптер LMX: net.lm2:22692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22692)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f6e28d3724b87d40"></a>
## `tcp_recved`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb, для которого считываются данные |
| `len` | `u16_t` | количество byte, прочитанных приложением |

```c
void tcp_recved ( struct tcp_pcb * pcb , u16_t len )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_recved`](../net.lm2#L22720):**

```lm2
net\lwip\tcp_recved(input_pcb input_len)
```

**Реализация C:** [tcp.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-972)

Источник: [tcp.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-962) · [tcp.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-457) · [Адаптер LMX: net.lm2:22714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22714)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_a7bb5ac05d45f76e"></a>
## `tcp_sent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb для установки отправленного callback |
| `sent` | `tcp_sent_fn` | callback для вызова этой платы при успешной отправке данных |

```c
void tcp_sent ( struct tcp_pcb * pcb , tcp_sent_fn sent )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_sent`](../net.lm2#L22709):**

```lm2
net\lwip\tcp_sent(input_pcb input_sent)
```

**Реализация C:** [tcp.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2040)

Источник: [tcp.c:2029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2029) · [tcp.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-417) · [Адаптер LMX: net.lm2:22703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22703)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_459e094c3f7a434c"></a>
## `tcp_setprio`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | tcp_pcb для манипулирования |
| `prio` | `u8_t` | новый приоритет |

```c
void tcp_setprio ( struct tcp_pcb * pcb , u8_t prio )
```

**Нативный результат:** `void`.

**Форма вызова [`tcp_setprio`](../net.lm2#L22743):**

```lm2
net\lwip\tcp_setprio(input_pcb input_prio)
```

**Реализация C:** [tcp.c:1648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1648)

Источник: [tcp.c:1640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-1640) · [tcp.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:22737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22737)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_3642fe0ea01851e8"></a>
## `tcp_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | PCB для выключения |
| `shut_rx` | `int` | выключите приемную сторону, если это != 0 |
| `shut_tx` | `int` | выключите сторону отправки, если это != 0 |

**Тип результата LMX:** `err_t`.

```c
err_t tcp_shutdown ( struct tcp_pcb * pcb , int shut_rx , int shut_tx )
```

**Результат:** ERR_OK, если завершение работы прошло успешно (или PCB уже выключен), еще один err_t при ошибке.

**Форма вызова [`tcp_shutdown`](../net.lm2#L22578):**

```lm2
net\lwip\tcp_shutdown(input_pcb input_shut_rx input_shut_tx)
```

**Реализация C:** [tcp.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-515)

Источник: [tcp.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-501) · [tcp.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-471) · [Адаптер LMX: net.lm2:22568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22568)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_215dd4f45f215147"></a>
## `tcp_tcp_get_tcp_addrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `local` | `int` | Признак запроса локального конца соединения вместо удалённого. † |
| `addr` | `@ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `port` | `@u16_t` | Принимает запрошенный локальный или удалённый транспортный порт. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcp_tcp_get_tcp_addrinfo ( struct tcp_pcb * pcb , int local , ip_addr_t * addr , u16_t * port )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcp_tcp_get_tcp_addrinfo`](../net.lm2#L22594):**

```lm2
net\lwip\tcp_tcp_get_tcp_addrinfo(input_pcb input_local input_addr input_port)
```

**Реализация C:** [tcp.c:2370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=ru#line-2370)

Источник: [tcp.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:22583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22583)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_200d2735f0353561"></a>
## `tcp_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_tcp_pcb` | Блок управления протоколом для соединения TCP, для которого необходимо поставить данные в очередь. |
| `dataptr` | `const: @` | pointer на данные, которые необходимо поставить в очередь для отправки. |
| `len` | `u16_t` | Длина данных в byte |
| `apiflags` | `u8_t` | комбинация следующих flag: - Данные TCP_WRITE_FLAG_COPY (0x01) будут скопированы в memory, принадлежащую stack. - TCP_WRITE_FLAG_MORE (0x02) для соединения TCP, flag PSH не будет установлен в последнем отправленном сегменте, |

**Тип результата LMX:** `err_t`.

```c
err_t tcp_write ( struct tcp_pcb * pcb , const void * dataptr , u16_t len , u8_t apiflags )
```

**Результат:** ERR_OK, если поставлен в очередь, другой err_t при ошибке

**Форма вызова [`tcp_write`](../net.lm2#L22563):**

```lm2
net\lwip\tcp_write(input_pcb input_dataptr input_len input_apiflags)
```

**Реализация C:** [tcp_out.c:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-393)

Источник: [tcp_out.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=ru#line-353) · [tcp.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:22549](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_97c687909e454ebe"></a>
## `tcpip_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Обработчик приложения, выполняемый в основном потоке TCP/IP. † |
| `ctx` | `@` | Контекст приложения для обработчика в потоке TCP/IP. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_callback ( tcpip_callback_fn function , void * ctx )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_callback`](../net.lm2#L23186):**

```lm2
net\lwip\tcpip_callback(input_function input_ctx)
```

Источник: [tcpip.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:23179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23179)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_7eeb8d0175e69dcc"></a>
## `tcpip_callback_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Обработчик приложения, выполняемый в основном потоке TCP/IP. † |
| `ctx` | `@` | Контекст приложения для обработчика в потоке TCP/IP. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_callback_wait ( tcpip_callback_fn function , void * ctx )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_callback_wait`](../net.lm2#L23192):**

```lm2
net\lwip\tcpip_callback_wait(input_function input_ctx)
```

Источник: [tcpip.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-84) · [Адаптер LMX: net.lm2:23179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23179)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b5450246626f5604"></a>
## `tcpip_callbackmsg_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msg` | `@struct_tcpip_callback_msg` | Предварительно выделенное сообщение с функцией и контекстом для вызова в потоке TCP/IP. † |

```c
void tcpip_callbackmsg_delete ( struct tcpip_callback_msg * msg )
```

**Нативный результат:** `void`.

**Форма вызова [`tcpip_callbackmsg_delete`](../net.lm2#L24659):**

```lm2
net\lwip\tcpip_callbackmsg_delete(input_msg)
```

Источник: [tcpip.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-91) · [Адаптер LMX: net.lm2:24654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24654)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4ebf2366a2ed6f51"></a>
## `tcpip_callbackmsg_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Обработчик приложения, выполняемый в основном потоке TCP/IP. † |
| `ctx` | `@` | Контекст приложения для обработчика в потоке TCP/IP. † |

**Тип результата LMX:** `@struct_tcpip_callback_msg`.

```c
struct tcpip_callback_msg * tcpip_callbackmsg_new ( tcpip_callback_fn function , void * ctx )
```

**Нативный результат:** `struct tcpip_callback_msg *`.

**Форма вызова [`tcpip_callbackmsg_new`](../net.lm2#L23209):**

```lm2
net\lwip\tcpip_callbackmsg_new(input_function input_ctx)
```

Источник: [tcpip.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:23202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23202) · [tcpip.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:23202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23202) · [tcpip.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:23202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23202)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_b1664999002c8d07"></a>
## `tcpip_callbackmsg_trycallback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msg` | `@struct_tcpip_callback_msg` | Предварительно выделенное сообщение с функцией и контекстом для вызова в потоке TCP/IP. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_callbackmsg_trycallback ( struct tcpip_callback_msg * msg )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_callbackmsg_trycallback`](../net.lm2#L24644):**

```lm2
net\lwip\tcpip_callbackmsg_trycallback(input_msg)
```

<a id="worked-capi_b1664999002c8d07"></a>
**Пример на LMX · `tcpip_callbackmsg_trycallback`**

Вызовем `tcpip_callbackmsg_trycallback` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\lwip\err_t: observed := net\lwip\tcpip_callbackmsg_trycallback(msg)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

Источник: [tcpip.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-92) · [Адаптер LMX: net.lm2:24638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24638)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_c4b46606192038a3"></a>
## `tcpip_callbackmsg_trycallback_fromisr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msg` | `@struct_tcpip_callback_msg` | Предварительно выделенное сообщение с функцией и контекстом для вызова в потоке TCP/IP. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_callbackmsg_trycallback_fromisr ( struct tcpip_callback_msg * msg )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_callbackmsg_trycallback_fromisr`](../net.lm2#L24650):**

```lm2
net\lwip\tcpip_callbackmsg_trycallback_fromisr(input_msg)
```

Источник: [tcpip.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-93) · [Адаптер LMX: net.lm2:24638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24638)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f68dc1be4a66a60b"></a>
## `tcpip_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tcpip_init_done` | `tcpip_init_done_fn` | Обработчик уведомления о завершении инициализации потока TCP/IP. † |
| `arg` | `@` | Контекст приложения для запланированного обработчика тайм-аута или инициализации. † |

```c
void tcpip_init ( tcpip_init_done_fn tcpip_init_done , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`tcpip_init`](../net.lm2#L23220):**

```lm2
net\lwip\tcpip_init(input_tcpip_init_done input_arg)
```

Источник: [tcpip.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-77) · [Адаптер LMX: net.lm2:23214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23214)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_19b3ed0674de7be7"></a>
## `tcpip_inpkt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `inp` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `input_fn` | `netif_input_fn` | Функция ввода протокола для обработки переданного пакета в потоке TCP/IP. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_inpkt ( struct pbuf * p , struct netif * inp , netif_input_fn input_fn )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_inpkt`](../net.lm2#L22054):**

```lm2
net\lwip\tcpip_inpkt(input_p input_inp input_input_fn)
```

Источник: [tcpip.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-79) · [Адаптер LMX: net.lm2:22045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22045)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_bda3b1df7294631d"></a>
## `tcpip_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `inp` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_input`](../net.lm2#L21989):**

```lm2
net\lwip\tcpip_input(input_p input_inp)
```

Источник: [tcpip.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-80) · [Адаптер LMX: net.lm2:21948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_9859ac853f6c40cc"></a>
## `tcpip_thread_poll_one`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int tcpip_thread_poll_one ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`tcpip_thread_poll_one`](../net.lm2#L23494):**

```lm2
net\lwip\tcpip_thread_poll_one()
```

Источник: [tcpip.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-105) · [Адаптер LMX: net.lm2:23489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23489)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6f0ece683c4ee7c7"></a>
## `tcpip_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msecs` | `u32_t` | Задержка до вызова обработчика тайм-аута, в миллисекундах. † |
| `h` | `sys_timeout_handler` | Обработчик тайм-аута, планируемый в очереди таймеров TCP/IP либо удаляемый из неё. † |
| `arg` | `@` | Контекст приложения для запланированного обработчика тайм-аута или инициализации. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_timeout ( u32_t msecs , sys_timeout_handler h , void * arg )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_timeout`](../net.lm2#L23248):**

```lm2
net\lwip\tcpip_timeout(input_msecs input_h input_arg)
```

Источник: [tcpip.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-100) · [Адаптер LMX: net.lm2:23239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23239)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d9f2bd5d0cbf65b7"></a>
## `tcpip_try_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Обработчик приложения, выполняемый в основном потоке TCP/IP. † |
| `ctx` | `@` | Контекст приложения для обработчика в потоке TCP/IP. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_try_callback ( tcpip_callback_fn function , void * ctx )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_try_callback`](../net.lm2#L23198):**

```lm2
net\lwip\tcpip_try_callback(input_function input_ctx)
```

Источник: [tcpip.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-82) · [Адаптер LMX: net.lm2:23179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23179)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f6bca1d424d8f75a"></a>
## `tcpip_untimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `sys_timeout_handler` | Обработчик тайм-аута, планируемый в очереди таймеров TCP/IP либо удаляемый из неё. † |
| `arg` | `@` | Контекст приложения для запланированного обработчика тайм-аута или инициализации. † |

**Тип результата LMX:** `err_t`.

```c
err_t tcpip_untimeout ( sys_timeout_handler h , void * arg )
```

**Нативный результат:** `err_t`.

**Форма вызова [`tcpip_untimeout`](../net.lm2#L23162):**

```lm2
net\lwip\tcpip_untimeout(input_h input_arg)
```

Источник: [tcpip.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=ru#line-101) · [Адаптер LMX: net.lm2:23155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23155)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e96c949063a35562"></a>
## `udp_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | UDP PCB  для привязки к локальному адресу ipaddr и порту. |
| `ipaddr` | `const: @ip_addr_t` | локальный адрес IP для привязки. Используйте IP_ANY_TYPE для привязки ко всем локальным интерфейсам. |
| `port` | `u16_t` | локальный порт UDP для привязки. Используйте 0 для автоматической привязки к случайному порту между UDP_LOCAL_PORT_RANGE_START и UDP_LOCAL_PORT_RANGE_END.  Ожидается, что ipaddr и порт будут иметь тот же byte order, что и в печатной плате. |

**Тип результата LMX:** `err_t`.

```c
err_t udp_bind ( struct udp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Результат:** error code lwIP.
- ERR_OK. Успешный. Никакой ошибки не произошло.
- ERR_USE. Указанный ipaddr и порт уже привязаны к другому UDP PCB..

**Форма вызова [`udp_bind`](../net.lm2#L22803):**

```lm2
net\lwip\udp_bind(input_pcb input_ipaddr input_port)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_disconnect()

</details>

**Реализация C:** [udp.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-935)

Источник: [udp.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-914) · [udp.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:22790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_18413ef7ead8d318"></a>
## `udp_bind_netif`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | UDP PCB быть связанным. |
| `netif` | `const: @struct_netif` | netif для привязки платы udp. Может быть NULL. |

```c
void udp_bind_netif ( struct udp_pcb * pcb , const struct netif * netif )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_bind_netif`](../net.lm2#L22823):**

```lm2
net\lwip\udp_bind_netif(input_pcb input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_disconnect()

</details>

**Реализация C:** [udp.c:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1049)

Источник: [udp.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1036) · [udp.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-124) · [Адаптер LMX: net.lm2:22817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22817)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f09cdadf09fb4ec6"></a>
## `udp_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | UDP PCB  для подключения по IP-адресу и порту удаленного доступа. |
| `ipaddr` | `const: @ip_addr_t` | удаленный адрес IP для подключения. |
| `port` | `u16_t` | удаленный порт UDP для подключения. |

**Тип результата LMX:** `err_t`.

```c
err_t udp_connect ( struct udp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Результат:** error code lwIP

Ожидается, что ipaddr и порт будут иметь тот же byte order, что и в печатной плате.

Плата udp привязана к случайному локальному порту, если она еще не привязана.

**Форма вызова [`udp_connect`](../net.lm2#L22812):**

```lm2
net\lwip\udp_connect(input_pcb input_ipaddr input_port)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_disconnect()

</details>

**Реализация C:** [udp.c:1078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1078)

Источник: [udp.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1060) · [udp.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-125) · [Адаптер LMX: net.lm2:22790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2bf2071efba9a608"></a>
## `udp_debug_print`

Распечатайте информацию заголовка UDP для целей отладки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `udphdr` | `@struct_udp_hdr` | pointer на заголовок udp в memory. |

```c
void udp_debug_print ( struct udp_hdr * udphdr )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_debug_print`](../net.lm2#L24669):**

```lm2
net\lwip\udp_debug_print(input_udphdr)
```

<a id="worked-capi_2bf2071efba9a608"></a>
**Пример на LMX · `udp_debug_print`**

Посчитаем вызовы `udp_debug_print` при обработке очередного элемента.

```lm2
if: hasItem
    net\lwip\udp_debug_print(udphdr)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [udp.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1311)

Источник: [udp.c:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1305) · [udp.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-182) · [Адаптер LMX: net.lm2:24664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24664)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_6c50bb06dc7e4bbf"></a>
## `udp_disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | плату udp, которую нужно отключить. |

```c
void udp_disconnect ( struct udp_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_disconnect`](../net.lm2#L24689):**

```lm2
net\lwip\udp_disconnect(input_pcb)
```

**Реализация C:** [udp.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1133)

Источник: [udp.c:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1125) · [udp.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:24674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24674)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_01a3a4a6f191116d"></a>
## `udp_init`

Инициализируйте этот модуль.

### Аргументы

Без аргументов.

```c
void udp_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_init`](../net.lm2#L23771):**

```lm2
net\lwip\udp_init()
```

**Реализация C:** [udp.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-87)

Источник: [udp.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-83) · [udp.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-165) · [Адаптер LMX: net.lm2:23584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f0d4ff27fdfa45a1"></a>
## `udp_input`

Следующие function представляют собой интерфейс нижнего уровня для UDP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_pbuf` | pbuf для демультиплексирования в payload UDP PCB (p->, указывающую на заголовок UDP) |
| `inp` | `@struct_netif` | сетевой интерфейс, на котором была получена датаграмма. |

```c
void udp_input ( struct pbuf * p , struct netif * inp )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_input`](../net.lm2#L22028):**

```lm2
net\lwip\udp_input(input_p input_inp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обработать входящую датаграмму UDP.

Учитывая входящую датаграмму UDP (как цепочку pbufs), эта function находит соответствующий UDP PCB  и передает pbuf function Recv pcbs. Если плата не найдена или датаграмма неверна, pbuf освобождается.

</details>

**Реализация C:** [udp.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-194)

Источник: [udp.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-181) · [udp.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:21993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993) · [udp.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-163) · [Адаптер LMX: net.lm2:21993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-21993)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_4392af4e2680d76b"></a>
## `udp_netif_ip_addr_changed`

Эта function вызывается из netif.c при изменении адреса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `old_addr` | `const: @ip_addr_t` | IP адрес нетифа до изменения |
| `new_addr` | `const: @ip_addr_t` | IP адрес нетифа после изменения |

```c
void udp_netif_ip_addr_changed ( const ip_addr_t * old_addr , const ip_addr_t * new_addr )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_netif_ip_addr_changed`](../net.lm2#L24005):**

```lm2
net\lwip\udp_netif_ip_addr_changed(input_old_addr input_new_addr)
```

**Реализация C:** [udp.c:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1288)

Источник: [udp.c:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1283) · [udp.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:23998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23998)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2e8dccff359f2ffa"></a>
## `udp_new`

Следующие function представляют собой интерфейс прикладного уровня для кода UDP.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_udp_pcb`.

```c
struct udp_pcb * udp_new ( void )
```

**Нативный результат:** `struct udp_pcb *`.

**Форма вызова [`udp_new`](../net.lm2#L23538):**

```lm2
net\lwip\udp_new()
```

<a id="worked-capi_2e8dccff359f2ffa"></a>
**Пример на LMX · `udp_new`**

Сохраним адрес, возвращённый `udp_new`, и проверим его перед обращением к данным.

```lm2
@net\lwip\struct_udp_pcb: address := net\lwip\udp_new()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [udp.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1226)

Источник: [udp.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:23532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23532) · [udp.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-119) · [Адаптер LMX: net.lm2:23532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-23532)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_f7d722e3de73a1e6"></a>
## `udp_new_ip_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `u8_t` | type адреса IP, см. определения `lwip_ip_addr_type`. Если вы хотите прослушивать packet IPv4 и IPv6 (двойной stack), укажите `IPADDR_TYPE_ANY` в качестве argument и привяжите его к `IP_ANY_TYPE`. |

**Тип результата LMX:** `@struct_udp_pcb`.

```c
struct udp_pcb * udp_new_ip_type ( u8_t type )
```

**Результат:** UDP PCB , который был создан. NULL, если не удалось выделить structure данных PCB.

**Форма вызова [`udp_new_ip_type`](../net.lm2#L25517):**

```lm2
net\lwip\udp_new_ip_type(input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_remove()

</details>

**Реализация C:** [udp.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1265)

Источник: [udp.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1249) · [udp.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-120) · [Адаптер LMX: net.lm2:25510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-25510)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e558485fcdcbeccc"></a>
## `udp_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | плата, для которой нужно установить callback Recv |
| `recv` | `udp_recv_fn` | pointer function callback |
| `recv_arg` | `@` | дополнительный argument для передачи в callback |

```c
void udp_recv ( struct udp_pcb * pcb , udp_recv_fn recv , void * recv_arg )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_recv`](../net.lm2#L22994):**

```lm2
net\lwip\udp_recv(input_pcb input_recv input_recv_arg)
```

**Реализация C:** [udp.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1165)

Источник: [udp.c:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1155) · [udp.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-128) · [Адаптер LMX: net.lm2:22986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22986)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e8ab36ff27849b98"></a>
## `udp_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | UDP PCB  следует удалить. PCB удаляется из списка UDP PCB, а structure данных освобождается из memory. |

```c
void udp_remove ( struct udp_pcb * pcb )
```

**Нативный результат:** `void`.

**Форма вызова [`udp_remove`](../net.lm2#L24695):**

```lm2
net\lwip\udp_remove(input_pcb)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_new()

</details>

**Реализация C:** [udp.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1186)

Источник: [udp.c:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-1176) · [udp.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:24674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-24674)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_fba1e764bd9b8982"></a>
## `udp_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | UDP PCB  используется для отправки данных. |
| `p` | `@struct_pbuf` | цепочка pbuf для отправки.  datagram будет отправлена ​​на текущие remote_ip и remote_port, хранящиеся на плате. Если плата не привязана к порту, она автоматически будет привязана к произвольному порту. |

**Тип результата LMX:** `err_t`.

```c
err_t udp_send ( struct udp_pcb * pcb , struct pbuf * p )
```

**Результат:** error code lwIP.
- ERR_OK. Успешный. Никакой ошибки не произошло.
- ERR_MEM. Из memory.
- ERR_RTE. Не удалось найти маршрут до адреса назначения.
- ERR_VAL. Никакие PCB или PCB не являются двухстековыми.
- Больше ошибок может быть возвращено нижними уровнями протокола.

**Форма вызова [`udp_send`](../net.lm2#L22839):**

```lm2
net\lwip\udp_send(input_pcb input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_disconnect() udp_sendto()

</details>

**Реализация C:** [udp.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-470)

Источник: [udp.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-448) · [udp.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-138) · [Адаптер LMX: net.lm2:22828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22828)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e8cdb8831a351295"></a>
## `udp_send_chksum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `have_chksum` | `u8_t` | Признак предварительного вычисления и передачи контрольной суммы полезных данных. † |
| `chksum` | `u16_t` | Предварительно вычисленная контрольная сумма полезных данных для формирования контрольной суммы UDP. † |

**Тип результата LMX:** `err_t`.

```c
err_t udp_send_chksum ( struct udp_pcb * pcb , struct pbuf * p , u8_t have_chksum , u16_t chksum )
```

**Нативный результат:** `err_t`.

**Форма вызова [`udp_send_chksum`](../net.lm2#L22981):**

```lm2
net\lwip\udp_send_chksum(input_pcb input_p input_have_chksum input_chksum)
```

**Реализация C:** [udp.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-488)

Источник: [udp.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-148) · [Адаптер LMX: net.lm2:22970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22970)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_12c93c42cc5730e9"></a>
## `udp_sendto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | UDP PCB  используется для отправки данных. |
| `p` | `@struct_pbuf` | цепочка pbuf для отправки. |
| `dst_ip` | `const: @ip_addr_t` | Адрес назначения IP. |
| `dst_port` | `u16_t` | Порт назначения UDP.  Ожидается, что dst_ip и dst_port будут иметь тот же byte order, что и в печатной плате.  Если у PCB уже есть связь с удаленным адресом, она будет восстановлена после отправки данных. |

**Тип результата LMX:** `err_t`.

```c
err_t udp_sendto ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port )
```

**Результат:** error code lwIP (@возможные error code см. в udp_send)

**Форма вызова [`udp_sendto`](../net.lm2#L22857):**

```lm2
net\lwip\udp_sendto(input_pcb input_p input_dst_ip input_dst_port)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_disconnect() udp_send()

</details>

**Реализация C:** [udp.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-523)

Источник: [udp.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-504) · [udp.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:22844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22844)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_d5b6ee42e005a972"></a>
## `udp_sendto_chksum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `dst_ip` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dst_port` | `u16_t` | Порт UDP назначения исходящей датаграммы. † |
| `have_chksum` | `u8_t` | Признак предварительного вычисления и передачи контрольной суммы полезных данных. † |
| `chksum` | `u16_t` | Предварительно вычисленная контрольная сумма полезных данных для формирования контрольной суммы UDP. † |

**Тип результата LMX:** `err_t`.

```c
err_t udp_sendto_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , u8_t have_chksum , u16_t chksum )
```

**Нативный результат:** `err_t`.

**Форма вызова [`udp_sendto_chksum`](../net.lm2#L22965):**

```lm2
net\lwip\udp_sendto_chksum(input_pcb input_p input_dst_ip input_dst_port input_have_chksum input_chksum)
```

**Реализация C:** [udp.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-533)

Источник: [udp.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-145) · [Адаптер LMX: net.lm2:22950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22950)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_705dcf3a60ad77b5"></a>
## `udp_sendto_if`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | UDP PCB  используется для отправки данных. |
| `p` | `@struct_pbuf` | цепочка pbuf для отправки. |
| `dst_ip` | `const: @ip_addr_t` | Адрес назначения IP. |
| `dst_port` | `u16_t` | Порт назначения UDP. |
| `netif` | `@struct_netif` | netif, используемый для отправки.  Ожидается, что dst_ip и dst_port будут иметь тот же byte order, что и в печатной плате. |

**Тип результата LMX:** `err_t`.

```c
err_t udp_sendto_if ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif )
```

**Результат:** error code lwIP (@возможные error code см. в udp_send)

**Форма вызова [`udp_sendto_if`](../net.lm2#L22945):**

```lm2
net\lwip\udp_sendto_if(input_pcb input_p input_dst_ip input_dst_port input_netif)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: udp_disconnect() udp_send()

</details>

**Реализация C:** [udp.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-627)

Источник: [udp.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-606) · [udp.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-130) · [Адаптер LMX: net.lm2:22930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22930)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_2d2902bc5ddf8dad"></a>
## `udp_sendto_if_chksum`

То же, что udp_sendto_if(), но с контрольной суммой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `dst_ip` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dst_port` | `u16_t` | Порт UDP назначения исходящей датаграммы. † |
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `have_chksum` | `u8_t` | Признак предварительного вычисления и передачи контрольной суммы полезных данных. † |
| `chksum` | `u16_t` | Предварительно вычисленная контрольная сумма полезных данных для формирования контрольной суммы UDP. † |

**Тип результата LMX:** `err_t`.

```c
err_t udp_sendto_if_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , u8_t have_chksum , u16_t chksum )
```

**Нативный результат:** `err_t`.

**Форма вызова [`udp_sendto_if_chksum`](../net.lm2#L22880):**

```lm2
net\lwip\udp_sendto_if_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum)
```

**Реализация C:** [udp.c:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-636)

Источник: [udp.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-634) · [udp.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:22862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22862) · [udp.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-634)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_114f3e69e2b9cf65"></a>
## `udp_sendto_if_src`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `dst_ip` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dst_port` | `u16_t` | Порт UDP назначения исходящей датаграммы. † |
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `src_ip` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `err_t`.

```c
err_t udp_sendto_if_src ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , const ip_addr_t * src_ip )
```

**Нативный результат:** `err_t`.

**Форма вызова [`udp_sendto_if_src`](../net.lm2#L22925):**

```lm2
net\lwip\udp_sendto_if_src(input_pcb input_p input_dst_ip input_dst_port input_netif input_src_ip)
```

**Реализация C:** [udp.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-702)

Источник: [udp.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-133) · [Адаптер LMX: net.lm2:22910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22910)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)


<a id="method-capi_e4081ea1c771b898"></a>
## `udp_sendto_if_src_chksum`

То же, что udp_sendto_if_src(), но с контрольной суммой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pcb` | `@struct_udp_pcb` | Управляющий блок протокола с состоянием соединения или конечной точки lwIP. † |
| `p` | `@struct_pbuf` | Буфер сетевого пакета, который может быть связан с дополнительными сегментами буфера. † |
| `dst_ip` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |
| `dst_port` | `u16_t` | Порт UDP назначения исходящей датаграммы. † |
| `netif` | `@struct_netif` | Описание сетевого интерфейса, используемого стеком lwIP. † |
| `have_chksum` | `u8_t` | Признак предварительного вычисления и передачи контрольной суммы полезных данных. † |
| `chksum` | `u16_t` | Предварительно вычисленная контрольная сумма полезных данных для формирования контрольной суммы UDP. † |
| `src_ip` | `const: @ip_addr_t` | IP-адрес, используемый сетевой операцией. † |

**Тип результата LMX:** `err_t`.

```c
err_t udp_sendto_if_src_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , u8_t have_chksum , u16_t chksum , const ip_addr_t * src_ip )
```

**Нативный результат:** `err_t`.

**Форма вызова [`udp_sendto_if_src_chksum`](../net.lm2#L22905):**

```lm2
net\lwip\udp_sendto_if_src_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum input_src_ip)
```

**Реализация C:** [udp.c:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-711)

Источник: [udp.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-709) · [udp.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:22885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-22885) · [udp.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=ru#line-709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip](https://github.com/lwip-tcpip/lwip)
