# Сетевые интерфейсы и маршруты

Сетевые интерфейсы и маршруты — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Интерфейс представляет сетевое подключение устройства. Сначала задают его адрес и состояние, затем включают маршрутизацию и нужные протоколы настройки. ARP и Neighbor Discovery связывают сетевые адреса с соседними узлами.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L19968) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-interfaces"></a>
## Сетевые интерфейсы и маршруты

### Автоматическая настройка адреса

Настройка и обнаружение конфликтов согласуют адрес интерфейса с текущей сетью.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif — интерфейс, для которого запускают адресный протокол. Acd/autoip/dhcp/dhcp6 — прикрепляемое состояние соответствующего протокола. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr — проверяемый IPv4-адрес. Acd_conflict_callback получает уведомления об обнаруженном конфликте адреса. |
| `num_ntp_servers`, `ntp_server_addrs` | Массив адресов NTP-серверов, полученных через DHCP, и число адресов. |

- [`net\acd_add`](../../docs/core_catalog/bindings/net.lm2#L20954)
- [`net\acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L23358)
- [`net\acd_remove`](../../docs/core_catalog/bindings/net.lm2#L23539)
- [`net\acd_start`](../../docs/core_catalog/bindings/net.lm2#L20992)
- [`net\acd_stop`](../../docs/core_catalog/bindings/net.lm2#L22676)
- [`net\acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L24450)
- [`net\autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L23550)
- [`net\autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L23363)
- [`net\autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L23368)
- [`net\autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L23373)
- [`net\autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L23561)
- [`net\autoip_start`](../../docs/core_catalog/bindings/net.lm2#L23378)
- [`net\autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L23383)
- [`net\dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23393)
- [`net\dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L23398)
- [`net\dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L23403)
- [`net\dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L23408)
- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22439) — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- [`net\dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L23594)
- [`net\dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24452)
- [`net\dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23413)
- [`net\dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L24454)
- [`net\dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L24456)
- [`net\dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L23418)
- [`net\dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L23423)
- [`net\dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L23428)
- [`net\dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L23433)
- [`net\dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L23438)
- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22444) — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L23583)
- [`net\dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L23443)
- [`net\dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L23448)

### ARP и обнаружение соседей

Протоколы поддерживают сведения о соседних узлах и адресах канального уровня.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | Интерфейс и адрес соседа выбирают запись ARP/ND. Ethaddr задаёт Ethernet-адрес при добавлении статической записи. |
| `i`, `eth_ret` | Get_entry получает индекс i и возвращает указатели на адрес IP, интерфейс и Ethernet-адрес через ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr — полученный ARP-заголовок; p — входной пакет. Q — исходящий пакет, передаваемый после определения адреса соседа. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | Флаги IPv6 RA выбирают настройку DHCPv6. Addr_idx/new_state сообщают изменение адресного слота для MLD. Type задаёт вид записи ARP в netifapi. |

- [`net\acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L23642)
- [`net\dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L22287)
- [`net\etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L23676)
- [`net\etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L23681)
- [`net\etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L23174)
- [`net\etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L23458)
- [`net\etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L22326)
- [`net\etharp_input`](../../docs/core_catalog/bindings/net.lm2#L24004)
- [`net\etharp_output`](../../docs/core_catalog/bindings/net.lm2#L23805)
- [`net\etharp_query`](../../docs/core_catalog/bindings/net.lm2#L23734)
- [`net\etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L23163)
- [`net\etharp_request`](../../docs/core_catalog/bindings/net.lm2#L23686)
- [`net\etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L24462)
- [`net\mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L23841)
- [`net\mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L23846)
- [`net\nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L20517)
- [`net\nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L23488)
- [`net\nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L24482)
- [`net\nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L23137)
- [`net\nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L23153)
- [`net\nd6_input`](../../docs/core_catalog/bindings/net.lm2#L23966)
- [`net\nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L23142)
- [`net\nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L23493)
- [`net\nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24484)
- [`net\netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L20979)
- [`net\netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L20823)

### Состояние интерфейса и маршруты

Интерфейс хранит адреса и состояние подключения; маршруты выбирают выход для пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp выбирает интерфейс; default_multicast_netif задаёт интерфейс multicast по умолчанию. Pcb — привязываемый TCP/UDP/raw endpoint либо UDP endpoint для учёта MIB. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw задают IPv4-конфигурацию; src/dest/ip6addr — адреса для выбора маршрута. Dflt отмечает маршрут по умолчанию в MIB. |
| `p`, `q`, `state`, `init`, `input` | P/q — пакеты для входной обработки или отправки. State — данные драйвера; init и input — callbacks инициализации интерфейса и обработки пакета. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks обрабатывают изменения интерфейса; reason/args описывают конкретное событие. Netifapi_common вызывает voidfunc или errtfunc в сетевом контексте. |
| `idx`, `index`, `name` | Idx/index выбирает интерфейс. Index_to_name записывает имя в name; name_to_index читает name и возвращает индекс результатом либо через index у netifapi. |

- [`net\ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L23780)
- [`net\ip4_route`](../../docs/core_catalog/bindings/net.lm2#L23037)
- [`net\ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L24251)
- [`net\ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L23017)
- [`net\ip6_route`](../../docs/core_catalog/bindings/net.lm2#L24256)
- [`net\mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L23815)
- [`net\mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L22401)
- [`net\mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L23820)
- [`net\mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L23825)
- [`net\mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L23830)
- [`net\mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L22406)
- [`net\mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L24064)
- [`net\mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L24069)
- [`net\netif_add`](../../docs/core_catalog/bindings/net.lm2#L21173)
- [`net\netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L20632)
- [`net\netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L22512)
- [`net\netif_find`](../../docs/core_catalog/bindings/net.lm2#L23321)
- [`net\netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L24386)
- [`net\netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L22517)
- [`net\netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L22417)
- [`net\netif_init`](../../docs/core_catalog/bindings/net.lm2#L24486)
- [`net\netif_input`](../../docs/core_catalog/bindings/net.lm2#L23971)
- [`net\netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L21956)
- [`net\netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L23768)
- [`net\netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L23326)
- [`net\netif_poll`](../../docs/core_catalog/bindings/net.lm2#L23498)
- [`net\netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L24488)
- [`net\netif_remove`](../../docs/core_catalog/bindings/net.lm2#L23503)
- [`net\netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L22778)
- [`net\netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L23508)
- [`net\netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L23513)
- [`net\netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L23631)
- [`net\netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L20687)
- [`net\netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L23518)
- [`net\netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L23523)
- [`net\netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L23745)
- [`net\netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L20698)
- [`net\netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L20709)
- [`net\netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L23528)
- [`net\netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L21178)
- [`net\netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L20918)
- [`net\netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L22428)
- [`net\netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L23348)
- [`net\raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L24152)
- [`net\tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L24157)
- [`net\udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L24162)

### Группы multicast

Вступление в группу и выход из неё меняют набор групповых сообщений, принимаемых интерфейсом.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | Интерфейс участия в multicast задаётся объектом либо локальным IPv4/IPv6-адресом. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr — multicast-группа. Input получает пакет p с интерфейсом inp; dest — адрес назначения IGMP-пакета. |
| `igmp`, `name` | Stats_display_igmp печатает счётчики igmp с заданной подписью name. |

- [`net\igmp_init`](../../docs/core_catalog/bindings/net.lm2#L24464)
- [`net\igmp_input`](../../docs/core_catalog/bindings/net.lm2#L23993)
- [`net\igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L23085)
- [`net\igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L23605)
- [`net\igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L23090)
- [`net\igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L23610)
- [`net\igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L23111)
- [`net\igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L23463)
- [`net\igmp_start`](../../docs/core_catalog/bindings/net.lm2#L23468)
- [`net\igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L23473)
- [`net\igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L24466)
- [`net\mld6_input`](../../docs/core_catalog/bindings/net.lm2#L23961)
- [`net\mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L24267)
- [`net\mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L23615)
- [`net\mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L24272)
- [`net\mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L23620)
- [`net\mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L23116)
- [`net\mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L23478)
- [`net\mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L23483)
- [`net\mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L24480)
- [`net\stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L23127)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
