# Адреса и разрешение имён

Адреса и разрешение имён — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Адрес включает IP и, для транспортного соединения, порт. Эти методы переводят адреса между строкой и структурным представлением, сопоставляют их и проверяют принадлежность подсети. Разрешение имени может требовать отдельного сетевого запроса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_net | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L4772) | Клиент-серверная передача пакетов, адреса соединений и токены подключения. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L22088) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L34) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Dyad | [Справка](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L9708) | Асинхронные TCP-соединения, приём и отправка данных через события. |
| ENet | [Справка](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L10193) | Надёжная передача пакетов по UDP и управление соединениями. |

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

- [`net\acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L42012)
- [`net\ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L42441) — Построить представление IP-подсети по адресу и необязательной маске или числу битов.
- [`net\ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L42442) — Проверить IP-адрес в `apr_sockaddr_t` на принадлежность заранее заданной IP-подсети.
- [`net\parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L42629) — Разобрать имя узла или IP-адрес с идентификатором области и портом.
- [`net\sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L42683) — Проверить эквивалентность IP-адресов двух сокетных адресов APR.
- [`net\sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L42684) — Скопировать `apr_sockaddr_t` из `src` в `dst` в пуле `p`.
- [`net\sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L42685) — Создать `apr_sockaddr_t` по имени узла, семейству адресов и порту.
- [`net\sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L42686)
- [`net\sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L42687) — Записать IP-адрес APR-сокета `sockaddr` в числовой строковой форме в `buf` размером `buflen`.
- [`net\sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L42688) — Проверить, задаёт ли IP-адрес в сокетном адресе APR любой адрес семейства, например `INADDR_ANY` для IPv4.
- [`net\sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L42689) — Получить зону локального IPv6-адреса канала.
- [`net\sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L42690) — Задать зону IPv6-адреса локального канала.
- [`net\socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L42693)
- [`net\autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L42075)
- [`net\cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L42094)
- [`net\cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L42095)
- [`net\cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L42096)
- [`net\dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L42238)
- [`net\dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L42239)
- [`net\dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L42240)
- [`net\dns_init`](../../docs/core_catalog/bindings/net.lm2#L42242)
- [`net\dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L42243)
- [`net\dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L42244)
- [`net\dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L42245)
- [`net\dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L42246)
- [`net\dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L42247)
- [`net\dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L42248)
- [`net\dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L42254)
- [`net\enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L42278) — Выполнить обратное разрешение имени для поля `host` параметра `address`.
- [`net\enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L42279) — Получить текстовое представление IP-адреса из параметра `address`.
- [`net\enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L42280) — Разрешить имя узла `hostName` и при успехе записать адрес в поле `host` параметра `address`.
- [`net\enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L42281) — Разобрать текстовый IP-адрес из `hostName` и при успехе записать его в поле `host` параметра `address`.
- [`net\enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L42342)
- [`net\etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L42358)
- [`net\icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L42378)
- [`net\inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L42393)
- [`net\inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L42394)
- [`net\inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L42395)
- [`net\inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L42396)
- [`net\ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L42432)
- [`net\ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L42433)
- [`net\ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L42437)
- [`net\ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L42438)
- [`net\ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L42439)
- [`net\ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L42440)
- [`net\lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L42445)
- [`net\lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L42453)
- [`net\lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L42454)
- [`net\lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L42462)
- [`net\lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L42463)
- [`net\nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L42544)
- [`net\netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L42566)
- [`net\netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L42567)
- [`net\netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L42568)
- [`net\netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L42590)
- [`net\netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L42610)
- [`net\netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L42614)
- [`net\netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L42628)
- [`net\udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L42809)

<a id="example-capi_250538f5fde876c0"></a>
#### Пример: `net\cn_endpoint_equals`

Сравнение двух одинаковых IPv4 loopback-адресов без открытия сокета.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\cute_net\prepared\cn_endpoint_equals(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | Значение `cn_endpoint_t` с типом `CN_ADDRESS_TYPE_IPV4`, байтами IPv4 `[127, 0, 0, 1]` и портом 4000. |
| `b` | Отдельное значение `cn_endpoint_t` с теми же типом, байтами адреса и портом 4000. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L64)


### Разрешение имён

Имена узлов и сервисов сопоставляются сетевым адресам и портам.

| Аргументы | Назначение и применение |
| --- | --- |
| `conn`, `pcb`, `local`, `addr`, `port` | Get_tcp_addrinfo читает соединение; local выбирает локальную или удалённую сторону, addr/port получают её адрес и порт. |
| `buf`, `len`, `cont`, `hostname`, `sa`, `flags`, `sockaddr`, `servname` | GetHostname записывает локальное имя в buf ёмкостью len байтов; cont — pool APR. GetNameInfo возвращает hostname по sa; GetServByName устанавливает порт sockaddr по имени службы servname. |
| `nodename`, `hints`, `res`, `ai` | GetAddrInfo получает имя узла/службы и ограничения hints, возвращает список через res; FreeAddrInfo освобождает этот список ai. |
| `numdns` | Индекс настроенного DNS-сервера, адрес которого возвращается. |

- [`net\altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L42028)
- [`net\gethostname`](../../docs/core_catalog/bindings/net.lm2#L42370) — Получить имя текущей машины.
- [`net\getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L42371) — Получить имя узла по `apr_sockaddr_t`.
- [`net\getservbyname`](../../docs/core_catalog/bindings/net.lm2#L42372) — Задать порт службы по `apr_sockaddr_t` и имени службы.
- [`net\dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L42241)
- [`net\lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L42450)
- [`net\lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L42452)
- [`net\tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L42787)

### Адреса IPv4

Семейство работает с числовым адресом IPv4, его строковой формой и маской подсети.

| Аргументы | Назначение и применение |
| --- | --- |
| `cp`, `addr` | Aton разбирает строку cp в addr; ntoa читает addr и возвращает его текст. Broadcast-проверка получает адрес числом. |
| `buf`, `buflen` | Выходная строка IPv4 и её ёмкость в байтах, включая завершающий NUL. |
| `netmask`, `netif` | Netmask — проверяемая маска IPv4; netif задаёт контекст интерфейса для проверки broadcast-адреса. |

- [`net\ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L42397)
- [`net\ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L42398)
- [`net\ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L42412)
- [`net\ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L42413)
- [`net\ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L42414)

<a id="example-capi_d07e10ad3700a329"></a>
#### Пример: `net\ip4_addr_netmask_valid`

Проверка полной IPv4-маски подсети 255.255.255.255.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\lwip\prepared\ip4_addr_netmask_valid(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `netmask` | `4294967295` — 32-битная маска из единиц; её байты одинаковы при машинном и сетевом порядке байтов. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L62)


### Адреса IPv6

Семейство работает с адресами IPv6, их строковой формой и состоянием на интерфейсе.

| Аргументы | Назначение и применение |
| --- | --- |
| `cp`, `addr`, `buf`, `buflen` | Aton читает cp и записывает IPv6 в addr. Ntoa читает addr; вариант _r пишет текст в buf ёмкостью buflen байтов. |
| `netif`, `ip6addr`, `dest`, `chosen_idx`, `addr_idx`, `addr6`, `state` | Netif выбирает интерфейс. Add_ip6_address добавляет ip6addr и возвращает слот через chosen_idx; addr_idx выбирает слот для установки addr6 или state. Select_source_address подбирает адрес отправителя для dest. |
| `from_mac_48bit`, `i0`, `i1`, `i2`, `i3` | From_mac_48bit выбирает построение link-local адреса из 48-битного MAC. I0…i3 задают четыре слова IPv6-адреса при установке по частям. |
| `p`, `proto`, `proto_len`, `chksum_len`, `src` | P содержит проверяемое сообщение; src/dest и proto формируют IPv6 pseudo-header. Proto_len — длина сообщения, chksum_len — проверяемая часть, в байтах. |

- [`net\ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L42415)
- [`net\ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L42416)
- [`net\ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L42428)
- [`net\ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L42429)
- [`net\ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L42430)
- [`net\ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L42431)
- [`net\netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L42589)
- [`net\netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L42592)
- [`net\netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L42595)
- [`net\netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L42601)
- [`net\netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L42602)
- [`net\netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L42603)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
