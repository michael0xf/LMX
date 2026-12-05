# Addresses and name resolution

Addresses and name resolution — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

An address contains an IP value and, for a transport connection, a port. These methods convert between text and structured addresses, compare them and test subnet membership. Resolving a name may require a separate network request.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_dyad.lm3) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-address"></a>
## Addresses and name resolution

### Addresses, ports and subnets

Conversions connect textual addresses with their fields; comparison and subnet tests use those fields.

- `net\acd_netif_ip_addr_changed`
- `net\apr_ipsubnet_create` — Build an ip-subnet representation from an IP address and optional netmask or number-of-bits.
- `net\apr_ipsubnet_test` — Test the IP address in an apr_sockaddr_t against a pre-built ip-subnet representation.
- `net\apr_parse_addr_port` — Parse hostname/IP address with scope id and port.
- `net\apr_sockaddr_equal` — See if the IP addresses in two APR socket addresses are equivalent.
- `net\apr_sockaddr_info_copy` — Copy apr_sockaddr_t src to dst on pool p.
- `net\apr_sockaddr_info_get` — Create apr_sockaddr_t from hostname, address family, and port.
- `net\apr_sockaddr_ip_get`
- `net\apr_sockaddr_ip_getbuf` — Write the IP address (in numeric address string format) of the APR socket address sockaddr into the buffer buf (of size buflen).
- `net\apr_sockaddr_is_wildcard` — See if the IP address in an APR socket address refers to the wildcard address for the protocol family (e.g., INADDR_ANY for IPv4).
- `net\apr_sockaddr_zone_get` — Retrieve the zone of an IPv6 link-local address object.
- `net\apr_sockaddr_zone_set` — Set the zone of an IPv6 link-local address object.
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
- `net\enet_address_get_host` — Attempts to do a reverse lookup of the host field in the address parameter.
- `net\enet_address_get_host_ip` — Gives the printable form of the IP address specified in the address parameter.
- `net\enet_address_set_host` — Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.
- `net\enet_address_set_host_ip` — Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.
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
#### Example: `net\cn_endpoint_equals`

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

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L63)


### Name resolution

Host and service names are mapped to network addresses and ports.

- `net\altcp_get_tcp_addrinfo`
- `net\apr_gethostname` — Get name of the current machine
- `net\apr_getnameinfo` — Look up the host name from an apr_sockaddr_t.
- `net\apr_getservbyname` — Given an apr_sockaddr_t and a service name, set the port for the service
- `net\dns_getserver`
- `net\lwip_freeaddrinfo`
- `net\lwip_getaddrinfo`
- `net\tcp_tcp_get_tcp_addrinfo`

### IPv4 addresses

This family handles numeric IPv4 addresses, their text form and subnet masks.

- `net\ip4_addr_isbroadcast_u32`
- `net\ip4_addr_netmask_valid`
- `net\ip4addr_aton`
- `net\ip4addr_ntoa`
- `net\ip4addr_ntoa_r`

<a id="example-capi_d07e10ad3700a329"></a>
#### Example: `net\ip4_addr_netmask_valid`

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

[LMX example](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L61)


### IPv6 addresses

This family handles IPv6 addresses, their text form and interface state.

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

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
