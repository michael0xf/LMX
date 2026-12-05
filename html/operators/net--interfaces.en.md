# Network interfaces and routing

Network interfaces and routing — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An interface represents a device’s network attachment. Configure its address and state before routing and address-configuration protocols. ARP and Neighbor Discovery associate network addresses with neighboring nodes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-interfaces"></a>
## Network interfaces and routing

### Automatic address configuration

Configuration and conflict detection coordinate an interface address with its network.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `acd`, `autoip`, `dhcp`, `dhcp6` | Netif is the interface on which address configuration runs. Acd/autoip/dhcp/dhcp6 is the attached state of the corresponding protocol. |
| `ipaddr`, `addr`, `acd_conflict_callback` | Ipaddr/addr is the IPv4 address under test. Acd_conflict_callback receives address-conflict notifications. |
| `num_ntp_servers`, `ntp_server_addrs` | The NTP-server address array obtained through DHCP and its element count. |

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
- [`net\dhcp6_set_ntp_servers`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5384) — This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine.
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
- [`net\dhcp_set_ntp_servers`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5482) — This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine.
- [`net\dhcp_set_struct`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5495)
- [`net\dhcp_start`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5508)
- [`net\dhcp_stop`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5520)

### ARP and neighbor discovery

These protocols maintain information about neighboring nodes and link-layer addresses.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `ipaddr`, `ip`, `ip6addr`, `ethaddr` | The interface and neighbor address select an ARP/ND entry. Ethaddr supplies the Ethernet address when adding a static entry. |
| `i`, `eth_ret` | Get_entry takes index i and returns IP-address, interface and Ethernet-address pointers through ipaddr/netif/eth_ret. |
| `hdr`, `p`, `q` | Hdr is a received ARP header; p is an incoming packet. Q is the outgoing packet sent after neighbor-address resolution. |
| `managed_addr_config`, `other_config`, `addr_idx`, `new_state`, `type` | IPv6 RA flags select DHCPv6 configuration. Addr_idx/new_state reports an address-slot change to MLD. Type selects the ARP-entry kind for netifapi. |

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

### Interface state and routes

An interface stores addresses and attachment state; routes select an outgoing path for a packet.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `ni`, `inp`, `default_multicast_netif`, `pcb` | Netif/ni/inp selects an interface; default_multicast_netif sets the multicast default. Pcb is a TCP/UDP/raw endpoint to bind, or a UDP endpoint for MIB accounting. |
| `ipaddr`, `netmask`, `gw`, `src`, `dest`, `ip6addr`, `dflt` | Ipaddr/netmask/gw supplies IPv4 configuration; src/dest/ip6addr are used for route selection. Dflt marks a default route in MIB accounting. |
| `p`, `q`, `state`, `init`, `input` | P/q are packets for input processing or output. State is driver data; init and input are interface-initialization and packet-processing callbacks. |
| `callback`, `fn`, `link_callback`, `remove_callback`, `status_callback`, `voidfunc`, `errtfunc`, `reason`, `args` | Callbacks handle interface changes; reason/args describe a specific event. Netifapi_common invokes voidfunc or errtfunc in the network context. |
| `idx`, `index`, `name` | Idx/index selects an interface. Index_to_name writes name; name_to_index reads name and returns the index directly or through index in netifapi. |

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

### Multicast groups

Joining or leaving a group changes the multicast messages received by an interface.

| Arguments | Purpose and use |
| --- | --- |
| `netif`, `inp`, `ifp`, `ifaddr`, `srcaddr` | A multicast membership interface is specified by its object or local IPv4/IPv6 address. |
| `groupaddr`, `addr`, `dest`, `p` | Groupaddr/addr identifies a multicast group. Input takes packet p and interface inp; dest is the IGMP packet destination. |
| `igmp`, `name` | Stats_display_igmp prints igmp counters under label name. |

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

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
