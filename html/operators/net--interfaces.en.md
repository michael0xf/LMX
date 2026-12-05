# Network interfaces and routing

Network interfaces and routing — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An interface represents a device’s network attachment. Configure its address and state before routing and address-configuration protocols. ARP and Neighbor Discovery associate network addresses with neighboring nodes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19968) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-interfaces"></a>
## Network interfaces and routing

### Automatic address configuration

Configuration and conflict detection coordinate an interface address with its network.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif is the interface on which address configuration runs. Acd/autoip/dhcp/dhcp6 is the attached state of the corresponding protocol. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr is the IPv4 address under test. Acd_conflict_callback receives address-conflict notifications. |
| `num_ntp_servers`, `ntp_server_addrs` | The NTP-server address array obtained through DHCP and its element count. |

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
- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22439) — This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine.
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
- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/net.lm2#L22444) — This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine.
- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/net.lm2#L23583)
- [`net\dhcp_start`](../../docs/core_catalog/bindings/net.lm2#L23443)
- [`net\dhcp_stop`](../../docs/core_catalog/bindings/net.lm2#L23448)

### ARP and neighbor discovery

These protocols maintain information about neighboring nodes and link-layer addresses.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | The interface and neighbor address select an ARP/ND entry. Ethaddr supplies the Ethernet address when adding a static entry. |
| `i`, `eth_ret` | Get_entry takes index i and returns IP-address, interface and Ethernet-address pointers through ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr is a received ARP header; p is an incoming packet. Q is the outgoing packet sent after neighbor-address resolution. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | IPv6 RA flags select DHCPv6 configuration. Addr_idx/new_state reports an address-slot change to MLD. Type selects the ARP-entry kind for netifapi. |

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

### Interface state and routes

An interface stores addresses and attachment state; routes select an outgoing path for a packet.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp selects an interface; default_multicast_netif sets the multicast default. Pcb is a TCP/UDP/raw endpoint to bind, or a UDP endpoint for MIB accounting. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw supplies IPv4 configuration; src/dest/ip6addr are used for route selection. Dflt marks a default route in MIB accounting. |
| `p`, `q`, `state`, `init`, `input` | P/q are packets for input processing or output. State is driver data; init and input are interface-initialization and packet-processing callbacks. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks handle interface changes; reason/args describe a specific event. Netifapi_common invokes voidfunc or errtfunc in the network context. |
| `idx`, `index`, `name` | Idx/index selects an interface. Index_to_name writes name; name_to_index reads name and returns the index directly or through index in netifapi. |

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

### Multicast groups

Joining or leaving a group changes the multicast messages received by an interface.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | A multicast membership interface is specified by its object or local IPv4/IPv6 address. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr identifies a multicast group. Input takes packet p and interface inp; dest is the IGMP packet destination. |
| `igmp`, `name` | Stats_display_igmp prints igmp counters under label name. |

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

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
