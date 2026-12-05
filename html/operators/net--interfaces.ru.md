# Сетевые интерфейсы и маршруты

Сетевые интерфейсы и маршруты — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Интерфейс представляет сетевое подключение устройства. Сначала задают его адрес и состояние, затем включают маршрутизацию и нужные протоколы настройки. ARP и Neighbor Discovery связывают сетевые адреса с соседними узлами.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-interfaces"></a>
## Сетевые интерфейсы и маршруты

### Автоматическая настройка адреса

Настройка и обнаружение конфликтов согласуют адрес интерфейса с текущей сетью.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif — интерфейс, для которого запускают адресный протокол. Acd/autoip/dhcp/dhcp6 — прикрепляемое состояние соответствующего протокола. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr — проверяемый IPv4-адрес. Acd_conflict_callback получает уведомления об обнаруженном конфликте адреса. |
| `num_ntp_servers`, `ntp_server_addrs` | Массив адресов NTP-серверов, полученных через DHCP, и число адресов. |

- [`net\acd_add`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4477)
- [`net\acd_network_changed_link_down`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4518)
- [`net\acd_remove`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4530)
- [`net\acd_start`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4543)
- [`net\acd_stop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4557)
- [`net\acd_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4355)
- [`net\autoip_accept_packet`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5224)
- [`net\autoip_network_changed_link_down`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5237)
- [`net\autoip_network_changed_link_up`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5249)
- [`net\autoip_remove_struct`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5261)
- [`net\autoip_set_struct`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5273)
- [`net\autoip_start`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5286)
- [`net\autoip_stop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5298)
- [`net\dhcp6_cleanup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5322)
- [`net\dhcp6_disable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5334)
- [`net\dhcp6_enable_stateful`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5346)
- [`net\dhcp6_enable_stateless`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5358)
- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5384) — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- [`net\dhcp6_set_struct`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5397)
- [`net\dhcp6_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4360)
- [`net\dhcp_cleanup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5410)
- [`net\dhcp_coarse_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4365)
- [`net\dhcp_fine_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4370)
- [`net\dhcp_inform`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5422)
- [`net\dhcp_network_changed_link_up`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5434)
- [`net\dhcp_release`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5446)
- [`net\dhcp_release_and_stop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5458)
- [`net\dhcp_renew`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5470)
- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5482) — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5495)
- [`net\dhcp_start`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5508)
- [`net\dhcp_stop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5520)

### ARP и обнаружение соседей

Протоколы поддерживают сведения о соседних узлах и адресах канального уровня.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | Интерфейс и адрес соседа выбирают запись ARP/ND. Ethaddr задаёт Ethernet-адрес при добавлении статической записи. |
| `i`, `eth_ret` | Get_entry получает индекс i и возвращает указатели на адрес IP, интерфейс и Ethernet-адрес через ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr — полученный ARP-заголовок; p — входной пакет. Q — исходящий пакет, передаваемый после определения адреса соседа. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | Флаги IPv6 RA выбирают настройку DHCPv6. Addr_idx/new_state сообщают изменение адресного слота для MLD. Type задаёт вид записи ARP в netifapi. |

- [`net\acd_arp_reply`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4491)
- [`net\dhcp6_nd6_ra_trigger`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5370)
- [`net\etharp_acd_announce`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5665)
- [`net\etharp_acd_probe`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5678)
- [`net\etharp_add_static_entry`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5691)
- [`net\etharp_cleanup_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5704)
- [`net\etharp_get_entry`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5731)
- [`net\etharp_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5746)
- [`net\etharp_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5759)
- [`net\etharp_query`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5773)
- [`net\etharp_remove_static_entry`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5787)
- [`net\etharp_request`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5799)
- [`net\etharp_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4385)
- [`net\mib2_add_arp_entry`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7493)
- [`net\mib2_remove_arp_entry`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7555)
- [`net\nd6_adjust_mld_membership`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7719)
- [`net\nd6_cleanup_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7733)
- [`net\nd6_clear_destination_cache`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4435)
- [`net\nd6_find_route`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7745)
- [`net\nd6_get_destination_mtu`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7757)
- [`net\nd6_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7785)
- [`net\nd6_reachability_hint`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7798)
- [`net\nd6_restart_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7810)
- [`net\nd6_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4440)
- [`net\netifapi_arp_add`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8755)
- [`net\netifapi_arp_remove`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8769)

### Состояние интерфейса и маршруты

Интерфейс хранит адреса и состояние подключения; маршруты выбирают выход для пакета.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp выбирает интерфейс; default_multicast_netif задаёт интерфейс multicast по умолчанию. Pcb — привязываемый TCP/UDP/raw endpoint либо UDP endpoint для учёта MIB. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw задают IPv4-конфигурацию; src/dest/ip6addr — адреса для выбора маршрута. Dflt отмечает маршрут по умолчанию в MIB. |
| `p`, `q`, `state`, `init`, `input` | P/q — пакеты для входной обработки или отправки. State — данные драйвера; init и input — callbacks инициализации интерфейса и обработки пакета. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks обрабатывают изменения интерфейса; reason/args описывают конкретное событие. Netifapi_common вызывает voidfunc или errtfunc в сетевом контексте. |
| `idx`, `index`, `name` | Idx/index выбирает интерфейс. Index_to_name записывает имя в name; name_to_index читает name и возвращает индекс результатом либо через index у netifapi. |

- [`net\ethip6_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5812)
- [`net\ip4_route`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6320)
- [`net\ip4_route_src`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6332)
- [`net\ip4_set_default_multicast_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6345)
- [`net\ip6_route`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6565)
- [`net\mib2_add_ip4`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7506)
- [`net\mib2_add_route_ip4`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7518)
- [`net\mib2_netif_added`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7531)
- [`net\mib2_netif_removed`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7543)
- [`net\mib2_remove_ip4`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7568)
- [`net\mib2_remove_route_ip4`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7580)
- [`net\mib2_udp_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7593)
- [`net\mib2_udp_unbind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7605)
- [`net\netif_add`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8324)
- [`net\netif_add_ext_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8342)
- [`net\netif_alloc_client_data_id`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8384)
- [`net\netif_find`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8408)
- [`net\netif_get_by_index`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8420)
- [`net\netif_get_loopif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8445)
- [`net\netif_index_to_name`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8456)
- [`net\netif_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4445)
- [`net\netif_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8469)
- [`net\netif_invoke_ext_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8482)
- [`net\netif_loop_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8541)
- [`net\netif_name_to_index`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8554)
- [`net\netif_poll`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8566)
- [`net\netif_poll_all`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4450)
- [`net\netif_remove`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8578)
- [`net\netif_remove_ext_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8590)
- [`net\netif_set_default`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8617)
- [`net\netif_set_down`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8629)
- [`net\netif_set_gw`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8641)
- [`net\netif_set_link_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8667)
- [`net\netif_set_link_down`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8680)
- [`net\netif_set_link_up`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8692)
- [`net\netif_set_netmask`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8704)
- [`net\netif_set_remove_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8717)
- [`net\netif_set_status_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8730)
- [`net\netif_set_up`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8743)
- [`net\netifapi_netif_add`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8782)
- [`net\netifapi_netif_common`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8800)
- [`net\netifapi_netif_index_to_name`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8814)
- [`net\netifapi_netif_name_to_index`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8827)
- [`net\raw_bind_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9342)
- [`net\tcp_bind_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10136)
- [`net\udp_bind_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10605)

### Группы multicast

Вступление в группу и выход из неё меняют набор групповых сообщений, принимаемых интерфейсом.

| Аргументы | Назначение и применение |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | Интерфейс участия в multicast задаётся объектом либо локальным IPv4/IPv6-адресом. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr — multicast-группа. Input получает пакет p с интерфейсом inp; dest — адрес назначения IGMP-пакета. |
| `igmp`, `name` | Stats_display_igmp печатает счётчики igmp с заданной подписью name. |

- [`net\igmp_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4390)
- [`net\igmp_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5960)
- [`net\igmp_joingroup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5974)
- [`net\igmp_joingroup_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5987)
- [`net\igmp_leavegroup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6000)
- [`net\igmp_leavegroup_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6013)
- [`net\igmp_lookfor_group`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6026)
- [`net\igmp_report_groups`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6039)
- [`net\igmp_start`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6051)
- [`net\igmp_stop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L6063)
- [`net\igmp_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4395)
- [`net\mld6_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7617)
- [`net\mld6_joingroup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7630)
- [`net\mld6_joingroup_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7643)
- [`net\mld6_leavegroup`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7656)
- [`net\mld6_leavegroup_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7669)
- [`net\mld6_lookfor_group`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7682)
- [`net\mld6_report_groups`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7695)
- [`net\mld6_stop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7707)
- [`net\mld6_tmr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4430)
- [`net\stats_display_igmp`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L9576)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
