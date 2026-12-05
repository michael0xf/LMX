# Сетевые интерфейсы и маршруты

Сетевые интерфейсы и маршруты — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Интерфейс представляет сетевое подключение устройства. Сначала задают его адрес и состояние, затем включают маршрутизацию и нужные протоколы настройки. ARP и Neighbor Discovery связывают сетевые адреса с соседними узлами.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L22088) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-interfaces"></a>
## Сетевые интерфейсы и маршруты

### Автоматическая настройка адреса

Настройка и обнаружение конфликтов согласуют адрес интерфейса с текущей сетью.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif — интерфейс, для которого запускают адресный протокол. Acd/autoip/dhcp/dhcp6 — прикрепляемое состояние соответствующего протокола. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr — проверяемый IPv4-адрес. Acd_conflict_callback получает уведомления об обнаруженном конфликте адреса. |
| `num_ntp_servers`, `ntp_server_addrs` | Массив адресов NTP-серверов, полученных через DHCP, и число адресов. |

- [`net\acd_add`](../../docs/core_catalog/bindings/net.lm2#L42010)
- [`net\acd_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L42013)
- [`net\acd_remove`](../../docs/core_catalog/bindings/net.lm2#L42014)
- [`net\acd_start`](../../docs/core_catalog/bindings/net.lm2#L42015)
- [`net\acd_stop`](../../docs/core_catalog/bindings/net.lm2#L42016)
- [`net\acd_tmr`](../../docs/core_catalog/bindings/net.lm2#L42017)
- [`net\autoip_accept_packet`](../../docs/core_catalog/bindings/net.lm2#L42068)
- [`net\autoip_network_changed_link_down`](../../docs/core_catalog/bindings/net.lm2#L42069)
- [`net\autoip_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L42070)
- [`net\autoip_remove_struct`](../../docs/core_catalog/bindings/net.lm2#L42071)
- [`net\autoip_set_struct`](../../docs/core_catalog/bindings/net.lm2#L42072)
- [`net\autoip_start`](../../docs/core_catalog/bindings/net.lm2#L42073)
- [`net\autoip_stop`](../../docs/core_catalog/bindings/net.lm2#L42074)
- [`net\dhcp6_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42218)
- [`net\dhcp6_disable`](../../docs/core_catalog/bindings/net.lm2#L42219)
- [`net\dhcp6_enable_stateful`](../../docs/core_catalog/bindings/net.lm2#L42220)
- [`net\dhcp6_enable_stateless`](../../docs/core_catalog/bindings/net.lm2#L42221)
- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L42223) — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- [`net\dhcp6_set_struct`](../../docs/core_catalog/bindings/net.lm2#L42224)
- [`net\dhcp6_tmr`](../../docs/core_catalog/bindings/net.lm2#L42225)
- [`net\dhcp_cleanup`](../../docs/core_catalog/bindings/net.lm2#L42226)
- [`net\dhcp_coarse_tmr`](../../docs/core_catalog/bindings/net.lm2#L42227)
- [`net\dhcp_fine_tmr`](../../docs/core_catalog/bindings/net.lm2#L42228)
- [`net\dhcp_inform`](../../docs/core_catalog/bindings/net.lm2#L42229)
- [`net\dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/net.lm2#L42230)
- [`net\dhcp_release`](../../docs/core_catalog/bindings/net.lm2#L42231)
- [`net\dhcp_release_and_stop`](../../docs/core_catalog/bindings/net.lm2#L42232)
- [`net\dhcp_renew`](../../docs/core_catalog/bindings/net.lm2#L42233)
- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L42234) — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L42235)
- [`net\dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L42236)
- [`net\dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L42237)

### ARP и обнаружение соседей

Протоколы поддерживают сведения о соседних узлах и адресах канального уровня.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | Интерфейс и адрес соседа выбирают запись ARP/ND. Ethaddr задаёт Ethernet-адрес при добавлении статической записи. |
| `i`, `eth_ret` | Get_entry получает индекс i и возвращает указатели на адрес IP, интерфейс и Ethernet-адрес через ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr — полученный ARP-заголовок; p — входной пакет. Q — исходящий пакет, передаваемый после определения адреса соседа. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | Флаги IPv6 RA выбирают настройку DHCPv6. Addr_idx/new_state сообщают изменение адресного слота для MLD. Type задаёт вид записи ARP в netifapi. |

- [`net\acd_arp_reply`](../../docs/core_catalog/bindings/net.lm2#L42011)
- [`net\dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/net.lm2#L42222)
- [`net\etharp_acd_announce`](../../docs/core_catalog/bindings/net.lm2#L42354)
- [`net\etharp_acd_probe`](../../docs/core_catalog/bindings/net.lm2#L42355)
- [`net\etharp_add_static_entry`](../../docs/core_catalog/bindings/net.lm2#L42356)
- [`net\etharp_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L42357)
- [`net\etharp_get_entry`](../../docs/core_catalog/bindings/net.lm2#L42359)
- [`net\etharp_input`](../../docs/core_catalog/bindings/net.lm2#L42360)
- [`net\etharp_output`](../../docs/core_catalog/bindings/net.lm2#L42361)
- [`net\etharp_query`](../../docs/core_catalog/bindings/net.lm2#L42362)
- [`net\etharp_remove_static_entry`](../../docs/core_catalog/bindings/net.lm2#L42363)
- [`net\etharp_request`](../../docs/core_catalog/bindings/net.lm2#L42364)
- [`net\etharp_tmr`](../../docs/core_catalog/bindings/net.lm2#L42365)
- [`net\mib2_add_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L42520)
- [`net\mib2_remove_arp_entry`](../../docs/core_catalog/bindings/net.lm2#L42525)
- [`net\nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/net.lm2#L42539)
- [`net\nd6_cleanup_netif`](../../docs/core_catalog/bindings/net.lm2#L42540)
- [`net\nd6_clear_destination_cache`](../../docs/core_catalog/bindings/net.lm2#L42541)
- [`net\nd6_find_route`](../../docs/core_catalog/bindings/net.lm2#L42542)
- [`net\nd6_get_destination_mtu`](../../docs/core_catalog/bindings/net.lm2#L42543)
- [`net\nd6_input`](../../docs/core_catalog/bindings/net.lm2#L42545)
- [`net\nd6_reachability_hint`](../../docs/core_catalog/bindings/net.lm2#L42546)
- [`net\nd6_restart_netif`](../../docs/core_catalog/bindings/net.lm2#L42547)
- [`net\nd6_tmr`](../../docs/core_catalog/bindings/net.lm2#L42548)
- [`net\netifapi_arp_add`](../../docs/core_catalog/bindings/net.lm2#L42622)
- [`net\netifapi_arp_remove`](../../docs/core_catalog/bindings/net.lm2#L42623)

### Состояние интерфейса и маршруты

Интерфейс хранит адреса и состояние подключения; маршруты выбирают выход для пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp выбирает интерфейс; default_multicast_netif задаёт интерфейс multicast по умолчанию. Pcb — привязываемый TCP/UDP/raw endpoint либо UDP endpoint для учёта MIB. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw задают IPv4-конфигурацию; src/dest/ip6addr — адреса для выбора маршрута. Dflt отмечает маршрут по умолчанию в MIB. |
| `p`, `q`, `state`, `init`, `input` | P/q — пакеты для входной обработки или отправки. State — данные драйвера; init и input — callbacks инициализации интерфейса и обработки пакета. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks обрабатывают изменения интерфейса; reason/args описывают конкретное событие. Netifapi_common вызывает voidfunc или errtfunc в сетевом контексте. |
| `idx`, `index`, `name` | Idx/index выбирает интерфейс. Index_to_name записывает имя в name; name_to_index читает name и возвращает индекс результатом либо через index у netifapi. |

- [`net\ethip6_output`](../../docs/core_catalog/bindings/net.lm2#L42366)
- [`net\ip4_route`](../../docs/core_catalog/bindings/net.lm2#L42409)
- [`net\ip4_route_src`](../../docs/core_catalog/bindings/net.lm2#L42410)
- [`net\ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/net.lm2#L42411)
- [`net\ip6_route`](../../docs/core_catalog/bindings/net.lm2#L42427)
- [`net\mib2_add_ip4`](../../docs/core_catalog/bindings/net.lm2#L42521)
- [`net\mib2_add_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L42522)
- [`net\mib2_netif_added`](../../docs/core_catalog/bindings/net.lm2#L42523)
- [`net\mib2_netif_removed`](../../docs/core_catalog/bindings/net.lm2#L42524)
- [`net\mib2_remove_ip4`](../../docs/core_catalog/bindings/net.lm2#L42526)
- [`net\mib2_remove_route_ip4`](../../docs/core_catalog/bindings/net.lm2#L42527)
- [`net\mib2_udp_bind`](../../docs/core_catalog/bindings/net.lm2#L42528)
- [`net\mib2_udp_unbind`](../../docs/core_catalog/bindings/net.lm2#L42529)
- [`net\netif_add`](../../docs/core_catalog/bindings/net.lm2#L42587)
- [`net\netif_add_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L42588)
- [`net\netif_alloc_client_data_id`](../../docs/core_catalog/bindings/net.lm2#L42591)
- [`net\netif_find`](../../docs/core_catalog/bindings/net.lm2#L42593)
- [`net\netif_get_by_index`](../../docs/core_catalog/bindings/net.lm2#L42594)
- [`net\netif_get_loopif`](../../docs/core_catalog/bindings/net.lm2#L42596)
- [`net\netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L42597)
- [`net\netif_init`](../../docs/core_catalog/bindings/net.lm2#L42598)
- [`net\netif_input`](../../docs/core_catalog/bindings/net.lm2#L42599)
- [`net\netif_invoke_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L42600)
- [`net\netif_loop_output`](../../docs/core_catalog/bindings/net.lm2#L42604)
- [`net\netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L42605)
- [`net\netif_poll`](../../docs/core_catalog/bindings/net.lm2#L42606)
- [`net\netif_poll_all`](../../docs/core_catalog/bindings/net.lm2#L42607)
- [`net\netif_remove`](../../docs/core_catalog/bindings/net.lm2#L42608)
- [`net\netif_remove_ext_callback`](../../docs/core_catalog/bindings/net.lm2#L42609)
- [`net\netif_set_default`](../../docs/core_catalog/bindings/net.lm2#L42611)
- [`net\netif_set_down`](../../docs/core_catalog/bindings/net.lm2#L42612)
- [`net\netif_set_gw`](../../docs/core_catalog/bindings/net.lm2#L42613)
- [`net\netif_set_link_callback`](../../docs/core_catalog/bindings/net.lm2#L42615)
- [`net\netif_set_link_down`](../../docs/core_catalog/bindings/net.lm2#L42616)
- [`net\netif_set_link_up`](../../docs/core_catalog/bindings/net.lm2#L42617)
- [`net\netif_set_netmask`](../../docs/core_catalog/bindings/net.lm2#L42618)
- [`net\netif_set_remove_callback`](../../docs/core_catalog/bindings/net.lm2#L42619)
- [`net\netif_set_status_callback`](../../docs/core_catalog/bindings/net.lm2#L42620)
- [`net\netif_set_up`](../../docs/core_catalog/bindings/net.lm2#L42621)
- [`net\netifapi_netif_add`](../../docs/core_catalog/bindings/net.lm2#L42624)
- [`net\netifapi_netif_common`](../../docs/core_catalog/bindings/net.lm2#L42625)
- [`net\netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/net.lm2#L42626)
- [`net\netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/net.lm2#L42627)
- [`net\raw_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L42666)
- [`net\tcp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L42767)
- [`net\udp_bind_netif`](../../docs/core_catalog/bindings/net.lm2#L42803)

### Группы multicast

Вступление в группу и выход из неё меняют набор групповых сообщений, принимаемых интерфейсом.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | Интерфейс участия в multicast задаётся объектом либо локальным IPv4/IPv6-адресом. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr — multicast-группа. Input получает пакет p с интерфейсом inp; dest — адрес назначения IGMP-пакета. |
| `igmp`, `name` | Stats_display_igmp печатает счётчики igmp с заданной подписью name. |

- [`net\igmp_init`](../../docs/core_catalog/bindings/net.lm2#L42382)
- [`net\igmp_input`](../../docs/core_catalog/bindings/net.lm2#L42383)
- [`net\igmp_joingroup`](../../docs/core_catalog/bindings/net.lm2#L42384)
- [`net\igmp_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L42385)
- [`net\igmp_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L42386)
- [`net\igmp_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L42387)
- [`net\igmp_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L42388)
- [`net\igmp_report_groups`](../../docs/core_catalog/bindings/net.lm2#L42389)
- [`net\igmp_start`](../../docs/core_catalog/bindings/net.lm2#L42390)
- [`net\igmp_stop`](../../docs/core_catalog/bindings/net.lm2#L42391)
- [`net\igmp_tmr`](../../docs/core_catalog/bindings/net.lm2#L42392)
- [`net\mld6_input`](../../docs/core_catalog/bindings/net.lm2#L42530)
- [`net\mld6_joingroup`](../../docs/core_catalog/bindings/net.lm2#L42531)
- [`net\mld6_joingroup_netif`](../../docs/core_catalog/bindings/net.lm2#L42532)
- [`net\mld6_leavegroup`](../../docs/core_catalog/bindings/net.lm2#L42533)
- [`net\mld6_leavegroup_netif`](../../docs/core_catalog/bindings/net.lm2#L42534)
- [`net\mld6_lookfor_group`](../../docs/core_catalog/bindings/net.lm2#L42535)
- [`net\mld6_report_groups`](../../docs/core_catalog/bindings/net.lm2#L42536)
- [`net\mld6_stop`](../../docs/core_catalog/bindings/net.lm2#L42537)
- [`net\mld6_tmr`](../../docs/core_catalog/bindings/net.lm2#L42538)
- [`net\stats_display_igmp`](../../docs/core_catalog/bindings/net.lm2#L42717)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
