# Адреса и разрешение имён

Адреса и разрешение имён — библиотеки Apache APR, cute_net, Dyad, ENet и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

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

- `net\acd_netif_ip_addr_changed`
- `net\apr_ipsubnet_create` — Построить представление IP-подсети по адресу и необязательной маске или числу битов.
- `net\apr_ipsubnet_test` — Проверить IP-адрес в `apr_sockaddr_t` на принадлежность заранее заданной IP-подсети.
- `net\apr_parse_addr_port` — Разобрать имя узла или IP-адрес с идентификатором области и портом.
- `net\apr_sockaddr_equal` — Проверить эквивалентность IP-адресов двух сокетных адресов APR.
- `net\apr_sockaddr_info_copy` — Скопировать `apr_sockaddr_t` из `src` в `dst` в пуле `p`.
- `net\apr_sockaddr_info_get` — Создать `apr_sockaddr_t` по имени узла, семейству адресов и порту.
- `net\apr_sockaddr_ip_get`
- `net\apr_sockaddr_ip_getbuf` — Записать IP-адрес APR-сокета `sockaddr` в числовой строковой форме в `buf` размером `buflen`.
- `net\apr_sockaddr_is_wildcard` — Проверить, задаёт ли IP-адрес в сокетном адресе APR любой адрес семейства, например `INADDR_ANY` для IPv4.
- `net\apr_sockaddr_zone_get` — Получить зону локального IPv6-адреса канала.
- `net\apr_sockaddr_zone_set` — Задать зону IPv6-адреса локального канала.
- `net\apr_socket_addr_get`
- `net\autoip_supplied_address`
- `net\cn_endpoint_equals`
- `net\cn_endpoint_init`
- `net\cn_endpoint_to_string`
- `net\dhcp_supplied_address`
- `net\dns_gethostbyname`
- `net\dns_gethostbyname_addrtype`
- `net\dns_init`
- `net\dns_local_addhost`
- `net\dns_local_iterate`
- `net\dns_local_lookup`
- `net\dns_local_removehost`
- `net\dns_setserver`
- `net\dns_tmr`
- `net\dyad_getAddress`
- `net\enet_address_get_host` — Выполнить обратное разрешение имени для поля `host` параметра `address`.
- `net\enet_address_get_host_ip` — Получить текстовое представление IP-адреса из параметра `address`.
- `net\enet_address_set_host` — Разрешить имя узла `hostName` и при успехе записать адрес в поле `host` параметра `address`.
- `net\enet_address_set_host_ip` — Разобрать текстовый IP-адрес из `hostName` и при успехе записать его в поле `host` параметра `address`.
- `net\enet_socket_get_address`
- `net\etharp_find_addr`
- `net\icmp6_time_exceeded_with_addrs`
- `net\inet_chksum`
- `net\inet_chksum_pbuf`
- `net\inet_chksum_pseudo`
- `net\inet_chksum_pseudo_partial`
- `net\ip_chksum_pseudo`
- `net\ip_chksum_pseudo_partial`
- `net\ipaddr_addr`
- `net\ipaddr_aton`
- `net\ipaddr_ntoa`
- `net\ipaddr_ntoa_r`
- `net\lwip_chksum_copy`
- `net\lwip_gethostbyname`
- `net\lwip_gethostbyname_r`
- `net\lwip_inet_ntop`
- `net\lwip_inet_pton`
- `net\nd6_get_next_hop_addr_or_queue`
- `net\netconn_getaddr`
- `net\netconn_gethostbyname`
- `net\netconn_gethostbyname_addrtype`
- `net\netif_add_noaddr`
- `net\netif_set_addr`
- `net\netif_set_ipaddr`
- `net\netifapi_netif_set_addr`
- `net\udp_netif_ip_addr_changed`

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

- `net\altcp_get_tcp_addrinfo`
- `net\apr_gethostname` — Получить имя текущей машины.
- `net\apr_getnameinfo` — Получить имя узла по `apr_sockaddr_t`.
- `net\apr_getservbyname` — Задать порт службы по `apr_sockaddr_t` и имени службы.
- `net\dns_getserver`
- `net\lwip_freeaddrinfo`
- `net\lwip_getaddrinfo`
- `net\tcp_tcp_get_tcp_addrinfo`

### Адреса IPv4

Семейство работает с числовым адресом IPv4, его строковой формой и маской подсети.

- `net\ip4_addr_isbroadcast_u32`
- `net\ip4_addr_netmask_valid`
- `net\ip4addr_aton`
- `net\ip4addr_ntoa`
- `net\ip4addr_ntoa_r`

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

- `net\ip6_chksum_pseudo`
- `net\ip6_chksum_pseudo_partial`
- `net\ip6_select_source_address`
- `net\ip6addr_aton`
- `net\ip6addr_ntoa`
- `net\ip6addr_ntoa_r`
- `net\netif_add_ip6_address`
- `net\netif_create_ip6_linklocal_address`
- `net\netif_get_ip6_addr_match`
- `net\netif_ip6_addr_set`
- `net\netif_ip6_addr_set_parts`
- `net\netif_ip6_addr_set_state`

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
