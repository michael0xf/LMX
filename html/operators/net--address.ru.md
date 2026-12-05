# Адреса и разрешение имён

Адреса и разрешение имён — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Адрес включает IP и, для транспортного соединения, порт. Эти методы переводят адреса между строкой и структурным представлением, сопоставляют их и проверяют принадлежность подсети. Разрешение имени может требовать отдельного сетевого запроса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_dyad.lm3) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_enet.lm3) | Надёжная передача пакетов по UDP и управление соединениями. |

<a id="purpose-address"></a>
## Адреса и разрешение имён

### Адреса, порты и подсети

Преобразования связывают строковую запись с полями адреса; сравнение и проверка подсети используют эти поля.

| Аргументы | Назначение и применение |
| --- | --- |
| `ipstr`, `str`, `hostname`, `name`, `address_and_port_string`, `cp`, `hostName`, `nameLength`, `endpoint`, `a`, `b`, `address` | AtON/pton и endpoint_init читают текст адреса и записывают двоичный результат; NTOA/ntop и get_host делают обратное. HostName у ENet set_host — вход, у get_host — выход ёмкостью nameLength байтов. A/b — сравниваемые endpoints. |
| `addr`, `addr1`, `addr2`, `sa`, `sockaddr`, `dst`, `src`, `buf`, `buflen`, `buffer`, `buffer_size`, `size`, `af`, `family`, `flags` | Addr1/addr2 сравниваются; copy читает src и создаёт dst. Format-функции записывают текст в buf/buffer/dst с заданной байтовой ёмкостью. Af/family выбирает IPv4/IPv6; info_get записывает список адресов через sa. |
| `ipsub`, `mask_or_numbits`, `p`, `scope_id`, `zone_id`, `id`, `port`, `which`, `sock`, `socket`, `conn`, `local` | Ipsub описывает подсеть с маской/длиной префикса; p у APR — pool для результата. Parse_addr_port возвращает addr, scope_id и port. Zone_get возвращает имя зоны и id; zone_set читает zone_id. Getaddr получает соединение и возвращает адрес/порт выбранной local/which стороны. |
| `found`, `callback_arg`, `iterator_fn`, `iterator_arg`, `dns_addrtype`, `numdns`, `dnsserver`, `ret`, `result`, `h_errnop` | DNS получает имя и возвращает addr; found вызывается с callback_arg при завершении отложенного поиска. Iterator_fn/iterator_arg обходят локальные записи. Dns_addrtype выбирает семейство, numdns — слот сервера. GetHostByName_r заполняет ret/result, h_errnop — код ошибки. |
| `netif`, `old_addr`, `new_addr`, `ipaddr`, `netmask`, `gw`, `state`, `init`, `input`, `stream` | Netif — настраиваемый интерфейс с адресом, netmask и gw. State передаётся его init/input callbacks; old_addr/new_addr описывают смену адреса. Stream выбирает соединение Dyad для запроса адреса. |
| `eth_ret`, `ip_ret`, `hwaddrp`, `q`, `ip6addr` | Поиск соседа получает IP-адрес и возвращает найденные адреса через eth_ret/ip_ret или hwaddrp. Q — пакет, который lwIP ставит в очередь, пока выясняет адрес следующего узла. |
| `dataptr`, `len`, `proto`, `proto_len`, `chksum_len`, `src_addr`, `dest_addr`, `c`, `src`, `dest` | Checksum читает len байтов dataptr либо pbuf; proto и адреса источника src/назначения dest задают pseudo-header, proto_len/chksum_len — полную и проверяемую длину в байтах. Chksum_copy копирует src в dst. ICMP c — код причины, src_addr/dest_addr — адреса сообщения. |

- [`net\acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4504)
- [`net\apr_ipsubnet_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7669) — Построить представление IP-подсети по адресу и необязательной маске или числу битов.
- [`net\apr_ipsubnet_test`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7684) — Проверить IP-адрес в `apr_sockaddr_t` на принадлежность заранее заданной IP-подсети.
- [`net\apr_parse_addr_port`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8344) — Разобрать имя узла или IP-адрес с идентификатором области и портом.
- [`net\apr_sockaddr_equal`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10861) — Проверить эквивалентность IP-адресов двух сокетных адресов APR.
- [`net\apr_sockaddr_info_copy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10874) — Скопировать `apr_sockaddr_t` из `src` в `dst` в пуле `p`.
- [`net\apr_sockaddr_info_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10888) — Создать `apr_sockaddr_t` по имени узла, семейству адресов и порту.
- [`net\apr_sockaddr_ip_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10905)
- [`net\apr_sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10918) — Записать IP-адрес APR-сокета `sockaddr` в числовой строковой форме в `buf` размером `buflen`.
- [`net\apr_sockaddr_is_wildcard`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10932) — Проверить, задаёт ли IP-адрес в сокетном адресе APR любой адрес семейства, например `INADDR_ANY` для IPv4.
- [`net\apr_sockaddr_zone_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10944) — Получить зону локального IPv6-адреса канала.
- [`net\apr_sockaddr_zone_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10959) — Задать зону IPv6-адреса локального канала.
- [`net\apr_socket_addr_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11000)
- [`net\autoip_supplied_address`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5310)
- [`net\cn_endpoint_equals`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L621)
- [`net\cn_endpoint_init`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L634)
- [`net\cn_endpoint_to_string`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L647)
- [`net\dhcp_supplied_address`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5532)
- [`net\dns_gethostbyname`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5544)
- [`net\dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5559)
- [`net\dns_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4375)
- [`net\dns_local_addhost`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5587)
- [`net\dns_local_iterate`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5600)
- [`net\dns_local_lookup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5613)
- [`net\dns_local_removehost`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5627)
- [`net\dns_setserver`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5640)
- [`net\dns_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4380)
- [`net\dyad_getAddress`](../../docs/core_catalog/bindings/systems_dyad.lm3#L316)
- [`net\enet_address_get_host`](../../docs/core_catalog/bindings/systems_enet.lm3#L680) — Выполнить обратное разрешение имени для поля `host` параметра `address`.
- [`net\enet_address_get_host_ip`](../../docs/core_catalog/bindings/systems_enet.lm3#L694) — Получить текстовое представление IP-адреса из параметра `address`.
- [`net\enet_address_set_host`](../../docs/core_catalog/bindings/systems_enet.lm3#L708) — Разрешить имя узла `hostName` и при успехе записать адрес в поле `host` параметра `address`.
- [`net\enet_address_set_host_ip`](../../docs/core_catalog/bindings/systems_enet.lm3#L721) — Разобрать текстовый IP-адрес из `hostName` и при успехе записать его в поле `host` параметра `address`.
- [`net\enet_socket_get_address`](../../docs/core_catalog/bindings/systems_enet.lm3#L1493)
- [`net\etharp_find_addr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5716)
- [`net\icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5906)
- [`net\inet_chksum`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6075)
- [`net\inet_chksum_pbuf`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6088)
- [`net\inet_chksum_pseudo`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6100)
- [`net\inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6116)
- [`net\ip_chksum_pseudo`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6630)
- [`net\ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6646)
- [`net\ipaddr_addr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6676)
- [`net\ipaddr_aton`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6688)
- [`net\ipaddr_ntoa`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6701)
- [`net\ipaddr_ntoa_r`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6713)
- [`net\lwip_chksum_copy`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6755)
- [`net\lwip_gethostbyname`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6859)
- [`net\lwip_gethostbyname_r`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6871)
- [`net\lwip_inet_ntop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6981)
- [`net\lwip_inet_pton`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6996)
- [`net\nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7770)
- [`net\netconn_getaddr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8037)
- [`net\netconn_gethostbyname`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8052)
- [`net\netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8065)
- [`net\netif_add_noaddr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8369)
- [`net\netif_set_addr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8602)
- [`net\netif_set_ipaddr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8654)
- [`net\netifapi_netif_set_addr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8840)
- [`net\udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10669)

<a id="example-capi_250538f5fde876c0"></a>
#### Пример: `net\cn_endpoint_equals`

Сравнение двух одинаковых IPv4 loopback-адресов без открытия сокета.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_net\capi_250538f5fde876c0(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | Значение `cn_endpoint_t` с типом `CN_ADDRESS_TYPE_IPV4`, байтами IPv4 `[127, 0, 0, 1]` и портом 4000. |
| `b` | Отдельное значение `cn_endpoint_t` с теми же типом, байтами адреса и портом 4000. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L63)


### Разрешение имён

Имена узлов и сервисов сопоставляются сетевым адресам и портам.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `local`, `addr`, `port` | Get_tcp_addrinfo читает соединение; local выбирает локальную или удалённую сторону, addr/port получают её адрес и порт. |
| `buf`, `len`, `cont`, `hostname`, `sa`, `flags`, `sockaddr`, `servname` | GetHostname записывает локальное имя в buf ёмкостью len байтов; cont — pool APR. GetNameInfo возвращает hostname по sa; GetServByName устанавливает порт sockaddr по имени службы servname. |
| `nodename`, `hints`, `res`, `ai` | GetAddrInfo получает имя узла/службы и ограничения hints, возвращает список через res; FreeAddrInfo освобождает этот список ai. |
| `numdns` | Индекс настроенного DNS-сервера, адрес которого возвращается. |

- [`net\altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4699)
- [`net\apr_gethostname`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7181) — Получить имя текущей машины.
- [`net\apr_getnameinfo`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7195) — Получить имя узла по `apr_sockaddr_t`.
- [`net\apr_getservbyname`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7254) — Задать порт службы по `apr_sockaddr_t` и имени службы.
- [`net\dns_getserver`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5575)
- [`net\lwip_freeaddrinfo`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6821)
- [`net\lwip_getaddrinfo`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6844)
- [`net\tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10395)

### Адреса IPv4

Семейство работает с числовым адресом IPv4, его строковой формой и маской подсети.

| Аргументы | Назначение и применение |
| --- | --- |
| `cp`, `addr` | Aton разбирает строку cp в addr; ntoa читает addr и возвращает его текст. Broadcast-проверка получает адрес числом. |
| `buf`, `buflen` | Выходная строка IPv4 и её ёмкость в байтах, включая завершающий NUL. |
| `netmask`, `netif` | Netmask — проверяемая маска IPv4; netif задаёт контекст интерфейса для проверки broadcast-адреса. |

- [`net\ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6133)
- [`net\ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6146)
- [`net\ip4addr_aton`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6357)
- [`net\ip4addr_ntoa`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6370)
- [`net\ip4addr_ntoa_r`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6382)

<a id="example-capi_d07e10ad3700a329"></a>
#### Пример: `net\ip4_addr_netmask_valid`

Проверка полной IPv4-маски подсети 255.255.255.255.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_lwip\capi_d07e10ad3700a329(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `netmask` | `4294967295` — 32-битная маска из единиц; её байты одинаковы при машинном и сетевом порядке байтов. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L61)


### Адреса IPv6

Семейство работает с адресами IPv6, их строковой формой и состоянием на интерфейсе.

| Аргументы | Назначение и применение |
| --- | --- |
| `cp`, `addr`, `buf`, `buflen` | Aton читает cp и записывает IPv6 в addr. Ntoa читает addr; вариант _r пишет текст в buf ёмкостью buflen байтов. |
| `netif`, `ip6addr`, `dest`, `chosen_idx`, `addr_idx`, `addr6`, `state` | Netif выбирает интерфейс. Add_ip6_address добавляет ip6addr и возвращает слот через chosen_idx; addr_idx выбирает слот для установки addr6 или state. Select_source_address подбирает адрес отправителя для dest. |
| `from_mac_48bit`, `i0`, `i1`, `i2`, `i3` | From_mac_48bit выбирает построение link-local адреса из 48-битного MAC. I0…i3 задают четыре слова IPv6-адреса при установке по частям. |
| `p`, `proto`, `proto_len`, `chksum_len`, `src` | P содержит проверяемое сообщение; src/dest и proto формируют IPv6 pseudo-header. Proto_len — длина сообщения, chksum_len — проверяемая часть, в байтах. |

- [`net\ip6_chksum_pseudo`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6396)
- [`net\ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6412)
- [`net\ip6_select_source_address`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6578)
- [`net\ip6addr_aton`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6591)
- [`net\ip6addr_ntoa`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6604)
- [`net\ip6addr_ntoa_r`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6616)
- [`net\netif_add_ip6_address`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8355)
- [`net\netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8395)
- [`net\netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8432)
- [`net\netif_ip6_addr_set`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8496)
- [`net\netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8510)
- [`net\netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8527)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
