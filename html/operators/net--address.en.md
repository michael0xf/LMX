# Addresses and name resolution

Addresses and name resolution — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An address contains an IP value and, for a transport connection, a port. These methods convert between text and structured addresses, compare them and test subnet membership. Resolving a name may require a separate network request.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4772) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L22088) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L34) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9708) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L10193) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-address"></a>
## Addresses and name resolution

### Addresses, ports and subnets

Conversions connect textual addresses with their fields; comparison and subnet tests use those fields.

| Arguments | Purpose and use |
| --- | --- |
| `ipstr`, `str`, `hostname`, `name`, `address_and_port_string`, `cp`, `hostName`, `nameLength`, `endpoint`, `a`, `b`, `address` | AtON/pton and endpoint_init read address text and write a binary result; NTOA/ntop and get_host do the reverse. ENet set_host reads hostName; get_host writes it with nameLength-byte capacity. A/b are endpoints to compare. |
| `addr`, `addr1`, `addr2`, `sa`, `sockaddr`, `dst`, `src`, `buf`, `buflen`, `buffer`, `buffer_size`, `size`, `af`, `family`, `flags` | Addr1/addr2 are compared; copy reads src and creates dst. Formatting writes text to buf/buffer/dst with the supplied byte capacity. Af/family selects IPv4/IPv6; info_get returns an address list through sa. |
| `ipsub`, `mask_or_numbits`, `p`, `scope_id`, `zone_id`, `id`, `port`, `which`, `sock`, `socket`, `conn`, `local` | Ipsub describes a subnet with a mask/prefix length; APR p is the result-allocation pool. Parse_addr_port returns addr, scope_id and port. Zone_get returns a zone name and id; zone_set reads zone_id. Getaddr returns the address/port of the connection side selected by local/which. |
| `found`, `callback_arg`, `iterator_fn`, `iterator_arg`, `dns_addrtype`, `numdns`, `dnsserver`, `ret`, `result`, `h_errnop` | DNS takes a name and returns addr; found is called with callback_arg after deferred lookup. Iterator_fn/iterator_arg enumerates local records. Dns_addrtype selects the family and numdns the server slot. GetHostByName_r fills ret/result and writes an error code to h_errnop. |
| `netif`, `old_addr`, `new_addr`, `ipaddr`, `netmask`, `gw`, `state`, `init`, `input`, `stream` | Netif is the interface configured with an address, netmask and gw. State is supplied to its init/input callbacks; old_addr/new_addr describes an address change. Stream selects a Dyad connection for an address query. |
| `eth_ret`, `ip_ret`, `hwaddrp`, `q`, `ip6addr` | Neighbor lookup takes an IP address and returns located addresses through eth_ret/ip_ret or hwaddrp. Q is the packet lwIP queues while resolving the next-hop address. |
| `dataptr`, `len`, `proto`, `proto_len`, `chksum_len`, `src_addr`, `dest_addr`, `c`, `src`, `dest` | Checksum reads len bytes from dataptr or a pbuf; proto and source/destination addresses src/dest form the pseudo-header, while proto_len/chksum_len are total/checked byte lengths. Chksum_copy copies src to dst. ICMP c is a reason code; src_addr/dest_addr are message addresses. |

- [`net\acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L42012)
- [`net\ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L42441) — Build an ip-subnet representation from an IP address and optional netmask or number-of-bits.
- [`net\ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L42442) — Test the IP address in an apr_sockaddr_t against a pre-built ip-subnet representation.
- [`net\parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L42629) — Parse hostname/IP address with scope id and port.
- [`net\sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L42683) — See if the IP addresses in two APR socket addresses are equivalent.
- [`net\sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L42684) — Copy apr_sockaddr_t src to dst on pool p.
- [`net\sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L42685) — Create apr_sockaddr_t from hostname, address family, and port.
- [`net\sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L42686)
- [`net\sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L42687) — Write the IP address (in numeric address string format) of the APR socket address sockaddr into the buffer buf (of size buflen).
- [`net\sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L42688) — See if the IP address in an APR socket address refers to the wildcard address for the protocol family (e.g., INADDR_ANY for IPv4).
- [`net\sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L42689) — Retrieve the zone of an IPv6 link-local address object.
- [`net\sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L42690) — Set the zone of an IPv6 link-local address object.
- [`net\socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L42693)
- [`net\autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L42075)
- [`net\cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L42094)
- [`net\cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L42095)
- [`net\cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L42096)
- [`net\dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L42238)
- [`net\dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L42239)
- [`net\dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L42240)
- [`net\dns_init`](../../docs/core_catalog/bindings/net.lm2#L42242)
- [`net\dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L42243)
- [`net\dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L42244)
- [`net\dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L42245)
- [`net\dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L42246)
- [`net\dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L42247)
- [`net\dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L42248)
- [`net\dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L42254)
- [`net\enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L42278) — Attempts to do a reverse lookup of the host field in the address parameter.
- [`net\enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L42279) — Gives the printable form of the IP address specified in the address parameter.
- [`net\enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L42280) — Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.
- [`net\enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L42281) — Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.
- [`net\enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L42342)
- [`net\etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L42358)
- [`net\icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L42378)
- [`net\inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L42393)
- [`net\inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L42394)
- [`net\inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L42395)
- [`net\inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L42396)
- [`net\ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L42432)
- [`net\ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L42433)
- [`net\ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L42437)
- [`net\ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L42438)
- [`net\ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L42439)
- [`net\ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L42440)
- [`net\lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L42445)
- [`net\lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L42453)
- [`net\lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L42454)
- [`net\lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L42462)
- [`net\lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L42463)
- [`net\nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L42544)
- [`net\netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L42566)
- [`net\netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L42567)
- [`net\netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L42568)
- [`net\netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L42590)
- [`net\netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L42610)
- [`net\netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L42614)
- [`net\netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L42628)
- [`net\udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L42809)

<a id="example-capi_250538f5fde876c0"></a>
#### Example: `net\cn_endpoint_equals`

Compare two identical IPv4 loopback endpoints without opening a socket.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\cute_net\prepared\cn_endpoint_equals(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `a` | A cn_endpoint_t value with type CN_ADDRESS_TYPE_IPV4, IPv4 bytes [127, 0, 0, 1], port 4000. |
| `b` | A separate cn_endpoint_t value with the same type, address bytes and port 4000. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx#L64)


### Name resolution

Host and service names are mapped to network addresses and ports.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `local`, `addr`, `port` | Get_tcp_addrinfo reads a connection; local selects the local or remote side, and addr/port receive its address and port. |
| `buf`, `len`, `cont`, `hostname`, `sa`, `flags`, `sockaddr`, `servname` | GetHostname writes the local name to buf with len-byte capacity; cont is an APR pool. GetNameInfo returns hostname for sa; GetServByName sets sockaddr’s port from service name servname. |
| `nodename`, `hints`, `res`, `ai` | GetAddrInfo takes a node/service name and hints, returning a list through res; FreeAddrInfo releases that list as ai. |
| `numdns` | Index of the configured DNS server whose address is returned. |

- [`net\altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L42028)
- [`net\gethostname`](../../docs/core_catalog/bindings/net.lm2#L42370) — Get name of the current machine
- [`net\getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L42371) — Look up the host name from an apr_sockaddr_t.
- [`net\getservbyname`](../../docs/core_catalog/bindings/net.lm2#L42372) — Given an apr_sockaddr_t and a service name, set the port for the service
- [`net\dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L42241)
- [`net\lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L42450)
- [`net\lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L42452)
- [`net\tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L42787)

### IPv4 addresses

This family handles numeric IPv4 addresses, their text form and subnet masks.

| Arguments | Purpose and use |
| --- | --- |
| `cp`, `addr` | Aton parses cp into addr; ntoa reads addr and returns its text. The broadcast test takes the address as an integer. |
| `buf`, `buflen` | IPv4 text output and its byte capacity, including the terminating NUL. |
| `netmask`, `netif` | Netmask is the IPv4 mask to validate; netif supplies the interface context for a broadcast-address test. |

- [`net\ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L42397)
- [`net\ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L42398)
- [`net\ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L42412)
- [`net\ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L42413)
- [`net\ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L42414)

<a id="example-capi_d07e10ad3700a329"></a>
#### Example: `net\ip4_addr_netmask_valid`

Check the full-width IPv4 subnet mask 255.255.255.255.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\lwip\prepared\ip4_addr_netmask_valid(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `netmask` | `4294967295` — The all-ones 32-bit mask; its bytes are identical in host and network order. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx#L62)


### IPv6 addresses

This family handles IPv6 addresses, their text form and interface state.

| Arguments | Purpose and use |
| --- | --- |
| `cp`, `addr`, `buf`, `buflen` | Aton reads cp and writes IPv6 to addr. Ntoa reads addr; the _r variant writes text into buf with buflen-byte capacity. |
| `netif`, `ip6addr`, `dest`, `chosen_idx`, `addr_idx`, `addr6`, `state` | Netif selects the interface. Add_ip6_address adds ip6addr and returns its slot through chosen_idx; addr_idx selects a slot for setting addr6 or state. Select_source_address chooses a source address for dest. |
| `from_mac_48bit`, `i0`, `i1`, `i2`, `i3` | From_mac_48bit selects link-local address construction from a 48-bit MAC. I0…i3 supply the four IPv6 words when setting an address in parts. |
| `p`, `proto`, `proto_len`, `chksum_len`, `src` | P holds the message to checksum; src/dest and proto form the IPv6 pseudo-header. Proto_len is the message length and chksum_len the checked portion, in bytes. |

- [`net\ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L42415)
- [`net\ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L42416)
- [`net\ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L42428)
- [`net\ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L42429)
- [`net\ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L42430)
- [`net\ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L42431)
- [`net\netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L42589)
- [`net\netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L42592)
- [`net\netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L42595)
- [`net\netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L42601)
- [`net\netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L42602)
- [`net\netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L42603)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
