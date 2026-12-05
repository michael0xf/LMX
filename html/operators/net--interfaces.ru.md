# Сетевые интерфейсы и маршруты

Сетевые интерфейсы и маршруты — библиотека lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

Интерфейс представляет сетевое подключение устройства. Сначала задают его адрес и состояние, затем включают маршрутизацию и нужные протоколы настройки. ARP и Neighbor Discovery связывают сетевые адреса с соседними узлами.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |

<a id="purpose-interfaces"></a>
## Сетевые интерфейсы и маршруты

### Автоматическая настройка адреса

Настройка и обнаружение конфликтов согласуют адрес интерфейса с текущей сетью.

- `net\acd_add`
- `net\acd_network_changed_link_down`
- `net\acd_remove`
- `net\acd_start`
- `net\acd_stop`
- `net\acd_tmr`
- `net\autoip_accept_packet`
- `net\autoip_network_changed_link_down`
- `net\autoip_network_changed_link_up`
- `net\autoip_remove_struct`
- `net\autoip_set_struct`
- `net\autoip_start`
- `net\autoip_stop`
- `net\dhcp6_cleanup`
- `net\dhcp6_disable`
- `net\dhcp6_enable_stateful`
- `net\dhcp6_enable_stateless`
- `net\dhcp6_set_ntp_servers` — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- `net\dhcp6_set_struct`
- `net\dhcp6_tmr`
- `net\dhcp_cleanup`
- `net\dhcp_coarse_tmr`
- `net\dhcp_fine_tmr`
- `net\dhcp_inform`
- `net\dhcp_network_changed_link_up`
- `net\dhcp_release`
- `net\dhcp_release_and_stop`
- `net\dhcp_renew`
- `net\dhcp_set_ntp_servers` — Добавить предложенные NTP-серверы в NTP- или SNTP-службу.
- `net\dhcp_set_struct`
- `net\dhcp_start`
- `net\dhcp_stop`

### ARP и обнаружение соседей

Протоколы поддерживают сведения о соседних узлах и адресах канального уровня.

- `net\acd_arp_reply`
- `net\dhcp6_nd6_ra_trigger`
- `net\etharp_acd_announce`
- `net\etharp_acd_probe`
- `net\etharp_add_static_entry`
- `net\etharp_cleanup_netif`
- `net\etharp_get_entry`
- `net\etharp_input`
- `net\etharp_output`
- `net\etharp_query`
- `net\etharp_remove_static_entry`
- `net\etharp_request`
- `net\etharp_tmr`
- `net\mib2_add_arp_entry`
- `net\mib2_remove_arp_entry`
- `net\nd6_adjust_mld_membership`
- `net\nd6_cleanup_netif`
- `net\nd6_clear_destination_cache`
- `net\nd6_find_route`
- `net\nd6_get_destination_mtu`
- `net\nd6_input`
- `net\nd6_reachability_hint`
- `net\nd6_restart_netif`
- `net\nd6_tmr`
- `net\netifapi_arp_add`
- `net\netifapi_arp_remove`

### Состояние интерфейса и маршруты

Интерфейс хранит адреса и состояние подключения; маршруты выбирают выход для пакета.

- `net\ethip6_output`
- `net\ip4_route`
- `net\ip4_route_src`
- `net\ip4_set_default_multicast_netif`
- `net\ip6_route`
- `net\mib2_add_ip4`
- `net\mib2_add_route_ip4`
- `net\mib2_netif_added`
- `net\mib2_netif_removed`
- `net\mib2_remove_ip4`
- `net\mib2_remove_route_ip4`
- `net\mib2_udp_bind`
- `net\mib2_udp_unbind`
- `net\netif_add`
- `net\netif_add_ext_callback`
- `net\netif_alloc_client_data_id`
- `net\netif_find`
- `net\netif_get_by_index`
- `net\netif_get_loopif`
- `net\netif_index_to_name`
- `net\netif_init`
- `net\netif_input`
- `net\netif_invoke_ext_callback`
- `net\netif_loop_output`
- `net\netif_name_to_index`
- `net\netif_poll`
- `net\netif_poll_all`
- `net\netif_remove`
- `net\netif_remove_ext_callback`
- `net\netif_set_default`
- `net\netif_set_down`
- `net\netif_set_gw`
- `net\netif_set_link_callback`
- `net\netif_set_link_down`
- `net\netif_set_link_up`
- `net\netif_set_netmask`
- `net\netif_set_remove_callback`
- `net\netif_set_status_callback`
- `net\netif_set_up`
- `net\netifapi_netif_add`
- `net\netifapi_netif_common`
- `net\netifapi_netif_index_to_name`
- `net\netifapi_netif_name_to_index`
- `net\raw_bind_netif`
- `net\tcp_bind_netif`
- `net\udp_bind_netif`

### Группы multicast

Вступление в группу и выход из неё меняют набор групповых сообщений, принимаемых интерфейсом.

- `net\igmp_init`
- `net\igmp_input`
- `net\igmp_joingroup`
- `net\igmp_joingroup_netif`
- `net\igmp_leavegroup`
- `net\igmp_leavegroup_netif`
- `net\igmp_lookfor_group`
- `net\igmp_report_groups`
- `net\igmp_start`
- `net\igmp_stop`
- `net\igmp_tmr`
- `net\mld6_input`
- `net\mld6_joingroup`
- `net\mld6_joingroup_netif`
- `net\mld6_leavegroup`
- `net\mld6_leavegroup_netif`
- `net\mld6_lookfor_group`
- `net\mld6_report_groups`
- `net\mld6_stop`
- `net\mld6_tmr`
- `net\stats_display_igmp`

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
