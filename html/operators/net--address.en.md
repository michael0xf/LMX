# Addresses and name resolution

Addresses and name resolution — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx) |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_lwip.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_dyad.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_dyad.lmx) |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_enet.lmx) |

<a id="purpose-address"></a>
## Addresses and name resolution

- [`net\acd_netif_ip_addr_changed`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L403)
- [`net\altcp_get_tcp_addrinfo`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L430)
- [`net\apr_gethostname`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L408) — Get name of the current machine
- [`net\apr_getnameinfo`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L409) — Look up the host name from an apr_sockaddr_t.
- [`net\apr_getservbyname`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L414) — Given an apr_sockaddr_t and a service name, set the port for the service
- [`net\apr_ipsubnet_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L458) — Build an ip-subnet representation from an IP address and optional netmask or number-of-bits.
- [`net\apr_ipsubnet_test`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L459) — Test the IP address in an apr_sockaddr_t against a pre-built ip-subnet representation.
- [`net\apr_parse_addr_port`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L523) — Parse hostname/IP address with scope id and port.
- [`net\apr_sockaddr_equal`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L728) — See if the IP addresses in two APR socket addresses are equivalent.
- [`net\apr_sockaddr_info_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L729) — Copy apr_sockaddr_t src to dst on pool p.
- [`net\apr_sockaddr_info_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L730) — Create apr_sockaddr_t from hostname, address family, and port.
- [`net\apr_sockaddr_ip_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L731)
- [`net\apr_sockaddr_ip_getbuf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L732) — Write the IP address (in numeric address string format) of the APR socket address sockaddr into the buffer buf (of size buflen).
- [`net\apr_sockaddr_is_wildcard`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L733) — See if the IP address in an APR socket address refers to the wildcard address for the protocol family (e.g., INADDR_ANY for IPv4).
- [`net\apr_sockaddr_zone_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L734) — Retrieve the zone of an IPv6 link-local address object.
- [`net\apr_sockaddr_zone_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L735) — Set the zone of an IPv6 link-local address object.
- [`net\apr_socket_addr_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L738)
- [`net\autoip_supplied_address`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L500)
- [`net\cn_endpoint_equals`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L190)
- [`net\cn_endpoint_init`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L191)
- [`net\cn_endpoint_to_string`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L192)
- [`net\dhcp_supplied_address`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L527)
- [`net\dns_gethostbyname`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L529)
- [`net\dns_gethostbyname_addrtype`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L530)
- [`net\dns_getserver`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L531)
- [`net\dns_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L532)
- [`net\dns_local_addhost`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L533)
- [`net\dns_local_iterate`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L534)
- [`net\dns_local_lookup`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L535)
- [`net\dns_local_removehost`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L536)
- [`net\dns_setserver`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L537)
- [`net\dns_tmr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L538)
- [`net\dyad_getAddress`](../../docs/core_catalog/catalog/systems_dyad.lmx#L48)
- [`net\enet_address_get_host`](../../docs/core_catalog/catalog/systems_enet.lmx#L76) — Attempts to do a reverse lookup of the host field in the address parameter.
- [`net\enet_address_get_host_ip`](../../docs/core_catalog/catalog/systems_enet.lmx#L77) — Gives the printable form of the IP address specified in the address parameter.
- [`net\enet_address_set_host`](../../docs/core_catalog/catalog/systems_enet.lmx#L78) — Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.
- [`net\enet_address_set_host_ip`](../../docs/core_catalog/catalog/systems_enet.lmx#L79) — Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.
- [`net\enet_socket_get_address`](../../docs/core_catalog/catalog/systems_enet.lmx#L147)
- [`net\etharp_find_addr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L544)
- [`net\icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L571)
- [`net\inet_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L598)
- [`net\inet_chksum_pbuf`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L599)
- [`net\inet_chksum_pseudo`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L600)
- [`net\inet_chksum_pseudo_partial`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L601)
- [`net\ip4_addr_isbroadcast_u32`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L638)
- [`net\ip4_addr_netmask_valid`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L644)
- [`net\ip4addr_aton`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L670)
- [`net\ip4addr_ntoa`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L671)
- [`net\ip4addr_ntoa_r`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L672)
- [`net\ip6_chksum_pseudo`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L746)
- [`net\ip6_chksum_pseudo_partial`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L747)
- [`net\ip6_select_source_address`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L766)
- [`net\ip6addr_aton`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L767)
- [`net\ip6addr_ntoa`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L768)
- [`net\ip6addr_ntoa_r`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L769)
- [`net\ip_chksum_pseudo`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L805)
- [`net\ip_chksum_pseudo_partial`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L806)
- [`net\ipaddr_addr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L834)
- [`net\ipaddr_aton`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L835)
- [`net\ipaddr_ntoa`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L837)
- [`net\ipaddr_ntoa_r`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L839)
- [`net\lwip_chksum_copy`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L844)
- [`net\lwip_freeaddrinfo`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L850)
- [`net\lwip_getaddrinfo`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L852)
- [`net\lwip_gethostbyname`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L853)
- [`net\lwip_gethostbyname_r`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L854)
- [`net\lwip_inet_ntop`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L865)
- [`net\lwip_inet_pton`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L866)
- [`net\nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L952)
- [`net\netconn_getaddr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L993)
- [`net\netconn_gethostbyname`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L994)
- [`net\netconn_gethostbyname_addrtype`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L996)
- [`net\netif_add_ip6_address`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1037)
- [`net\netif_add_noaddr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1038)
- [`net\netif_create_ip6_linklocal_address`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1042)
- [`net\netif_get_ip6_addr_match`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1052)
- [`net\netif_ip6_addr_set`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1070)
- [`net\netif_ip6_addr_set_parts`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1071)
- [`net\netif_ip6_addr_set_state`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1073)
- [`net\netif_set_addr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1098)
- [`net\netif_set_ipaddr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1107)
- [`net\netifapi_netif_set_addr`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1132)
- [`net\tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1369)
- [`net\udp_netif_ip_addr_changed`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1401)

<a id="example-capi_250538f5fde876c0"></a>
### Example: `net\cn_endpoint_equals`

Compare two identical IPv4 loopback endpoints without opening a socket.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `a` | A cn_endpoint_t value with type CN_ADDRESS_TYPE_IPV4, IPv4 bytes [127, 0, 0, 1], port 4000. |
| `b` | A separate cn_endpoint_t value with the same type, address bytes and port 4000. |

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx)

<a id="example-capi_d07e10ad3700a329"></a>
### Example: `net\ip4_addr_netmask_valid`

Check the full-width IPv4 subnet mask 255.255.255.255.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `netmask` | `4294967295` — The all-ones 32-bit mask; its bytes are identical in host and network order. |

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
