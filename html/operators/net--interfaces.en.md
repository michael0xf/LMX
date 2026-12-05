# Network interfaces and routing

Network interfaces and routing — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An interface represents a device’s network attachment. Configure its address and state before routing and address-configuration protocols. ARP and Neighbor Discovery associate network addresses with neighboring nodes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L22088) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-interfaces"></a>
## Network interfaces and routing

### Automatic address configuration

Configuration and conflict detection coordinate an interface address with its network.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif is the interface on which address configuration runs. Acd/autoip/dhcp/dhcp6 is the attached state of the corresponding protocol. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr is the IPv4 address under test. Acd_conflict_callback receives address-conflict notifications. |
| `num_ntp_servers`, `ntp_server_addrs` | The NTP-server address array obtained through DHCP and its element count. |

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
- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L42223) — This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine.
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
- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L42234) — This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine.
- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L42235)
- [`net\dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L42236)
- [`net\dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L42237)

### ARP and neighbor discovery

These protocols maintain information about neighboring nodes and link-layer addresses.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | The interface and neighbor address select an ARP/ND entry. Ethaddr supplies the Ethernet address when adding a static entry. |
| `i`, `eth_ret` | Get_entry takes index i and returns IP-address, interface and Ethernet-address pointers through ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr is a received ARP header; p is an incoming packet. Q is the outgoing packet sent after neighbor-address resolution. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | IPv6 RA flags select DHCPv6 configuration. Addr_idx/new_state reports an address-slot change to MLD. Type selects the ARP-entry kind for netifapi. |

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

### Interface state and routes

An interface stores addresses and attachment state; routes select an outgoing path for a packet.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp selects an interface; default_multicast_netif sets the multicast default. Pcb is a TCP/UDP/raw endpoint to bind, or a UDP endpoint for MIB accounting. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw supplies IPv4 configuration; src/dest/ip6addr are used for route selection. Dflt marks a default route in MIB accounting. |
| `p`, `q`, `state`, `init`, `input` | P/q are packets for input processing or output. State is driver data; init and input are interface-initialization and packet-processing callbacks. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks handle interface changes; reason/args describe a specific event. Netifapi_common invokes voidfunc or errtfunc in the network context. |
| `idx`, `index`, `name` | Idx/index selects an interface. Index_to_name writes name; name_to_index reads name and returns the index directly or through index in netifapi. |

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

### Multicast groups

Joining or leaving a group changes the multicast messages received by an interface.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | A multicast membership interface is specified by its object or local IPv4/IPv6 address. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr identifies a multicast group. Input takes packet p and interface inp; dest is the IGMP packet destination. |
| `igmp`, `name` | Stats_display_igmp prints igmp counters under label name. |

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

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
