# Addresses and name resolution

Addresses and name resolution — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An address contains an IP value and, for a transport connection, a port. These methods convert between text and structured addresses, compare them and test subnet membership. Resolving a name may require a separate network request.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3604) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18800) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L7873) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8214) | Reliable packet delivery over UDP and connection management. |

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

- [`net\acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L21473)

  **Call shape [`acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L21473):**

  ```lm2
  net\lwip\acd_netif_ip_addr_changed(input_netif input_old_addr input_new_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [acd.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-525)

  Source: [acd.c:516](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L516) · [acd.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a0bb2cacd2331a24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L722)

  Build an ip-subnet representation from an IP address and optional netmask or number-of-bits.

  **Call shape [`apr_ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L722):**

  ```lm2
  net\apr\ipsubnet_create(input_ipsub input_ipstr input_mask_or_numbits input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1132)

  Source: [apr_network_io.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L819) · [apr_network_io.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L827)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ca6dfa9394dae105).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L221)

  Test the IP address in an apr_sockaddr_t against a pre-built ip-subnet representation.

  **Result:** non-zero if the socket address is within the subnet, 0 otherwise

  **Call shape [`apr_ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L221):**

  ```lm2
  net\apr\ipsubnet_test(input_ipsub input_sa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1198)

  Source: [apr_network_io.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L832) · [apr_network_io.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_401e2c0c4bc33c57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L866)

  Parse hostname/IP address with scope id and port.

  **Call shape [`apr_parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L866):**

  ```lm2
  net\apr\parse_addr_port(input_addr input_scope_id input_port input_str input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-250)

  Source: [apr_network_io.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L483) · [apr_network_io.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3560b40ebcad44fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L891)

  See if the IP addresses in two APR socket addresses are equivalent. Appropriate logic is present for comparing IPv4-mapped IPv6 addresses with IPv4 addresses.

  **Call shape [`apr_sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L891):**

  ```lm2
  net\apr\sockaddr_equal(input_addr1 input_addr2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-949)

  Source: [apr_network_io.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L781) · [apr_network_io.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_58e672ff480f8f50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L779)

  Copy apr_sockaddr_t src to dst on pool p.

  **Call shape [`apr_sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L779):**

  ```lm2
  net\apr\sockaddr_info_copy(input_dst input_src input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-705)

  Source: [apr_network_io.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L434) · [apr_network_io.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d80d960e9f0a04e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L764)

  Create apr_sockaddr_t from hostname, address family, and port.

  **Call shape [`apr_sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L764):**

  ```lm2
  net\apr\sockaddr_info_get(input_sa input_hostname input_family input_port input_flags input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-644)

  Source: [apr_network_io.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L403) · [apr_network_io.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_96ed36c6d182b4f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L828)

  Return the IP address (in numeric address string format) in an APR socket address. APR will allocate storage for the IP address string from the pool of the apr_sockaddr_t.

  **Call shape [`apr_sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L828):**

  ```lm2
  net\apr\sockaddr_ip_get(input_addr input_sockaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-173)

  Source: [apr_network_io.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L763) · [apr_network_io.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L770)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3f1678c992562b53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L654)

  Write the IP address (in numeric address string format) of the APR socket address `sockaddr` into the buffer `buf` (of size `buflen`).

  **Call shape [`apr_sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L654):**

  ```lm2
  net\apr\sockaddr_ip_getbuf(input_buf input_buflen input_sockaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-118)

  Source: [apr_network_io.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L773) · [apr_network_io.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6e3e8e77c218b581).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L902)

  See if the IP address in an APR socket address refers to the wildcard address for the protocol family (e.g., INADDR_ANY for IPv4).

  **Call shape [`apr_sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L902):**

  ```lm2
  net\apr\sockaddr_is_wildcard(input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-968)

  Source: [apr_network_io.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L794) · [apr_network_io.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_97abe7954c805e0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L690)

  Retrieve the zone of an IPv6 link-local address object. Both name and id may be NULL, neither are modified if non-NULL in error cases.

  **Result:** Returns APR_EBADIP for non-IPv6 socket or socket without any zone id
  set, or other error if the interface could not be mapped to a name.

  **Call shape [`apr_sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L690):**

  ```lm2
  net\apr\sockaddr_zone_get(input_sa input_name input_id input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1270)

  Source: [apr_network_io.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L455) · [apr_network_io.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec8295c4ee12c188).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L235)

  Set the zone of an IPv6 link-local address object.

  **Result:** Returns APR_EBADIP for non-IPv6 socket or an IPv6 address
  which isn't link-local.

  **Call shape [`apr_sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L235):**

  ```lm2
  net\apr\sockaddr_zone_set(input_sa input_zone_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1234)

  Source: [apr_network_io.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L444) · [apr_network_io.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_472d2d2a84f1dbdf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L738)

  Return an address associated with a socket; either the address to which the socket is bound locally or the address of the peer to which the socket is connected.

  **Call shape [`apr_socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L738):**

  ```lm2
  net\apr\socket_addr_get(input_sa input_which input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-219)

  Source: [apr_network_io.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L751) · [apr_network_io.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L759)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3953c4beeffce1a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24493)

  check if AutoIP supplied netif->ip_addr

  **Result:** 1 if AutoIP supplied netif->ip_addr (state BOUND),
  0 otherwise

  **Call shape [`autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24493):**

  ```lm2
  net\lwip\autoip_supplied_address(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autoip.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-363)

  Source: [autoip.c:356](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L356) · [autoip.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0973d5e144689de5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3684)

  **Call shape [`cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3684):**

  ```lm2
  net\cute_net\cn_endpoint_equals(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4898)

  Source: [cute_net.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_250538f5fde876c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L3927)

  **Call shape [`cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L3927):**

  ```lm2
  net\cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4817)

  Source: [cute_net.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_6d407134d422aa73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3797)

  **Call shape [`cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3797):**

  ```lm2
  net\cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4858)

  Source: [cute_net.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5fe3b37bea1cc0a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24200)

  check if DHCP supplied netif->ip_addr

  **Result:** 1 if DHCP supplied netif->ip_addr (states BOUND or RENEWING),
  0 otherwise

  **Call shape [`dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24200):**

  ```lm2
  net\lwip\dhcp_supplied_address(input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dhcp.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-2000)

  Source: [dhcp.c:1993](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1993) · [dhcp.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_93dbb5f406e9aa92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19553)

  **Result:** a err_t return code.

  **Call shape [`dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19553):**

  ```lm2
  net\lwip\dns_gethostbyname(input_hostname input_addr input_found input_callback_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-1549)

  Source: [dns.c:1528](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L1528) · [dns.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e4f7865d3416b5a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19575)

  **Call shape [`dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19575):**

  ```lm2
  net\lwip\dns_gethostbyname_addrtype(input_hostname input_addr input_found input_callback_arg input_dns_addrtype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-1570)

  Source: [dns.c:1555](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L1555) · [dns.h:111](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5cff9e259752b40c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_init`](../../docs/core_catalog/bindings/net.lm2#L23801)

  Initialize the resolver: set up the UDP pcb and configure the default server (if DNS_SERVER_ADDRESS is set).

  **Call shape [`dns_init`](../../docs/core_catalog/bindings/net.lm2#L23801):**

  ```lm2
  net\lwip\dns_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dns.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-315)

  Source: [dns.c:310](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L310) · [dns.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f83a60215cff8134).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L19467)

  **Result:** ERR_OK if succeeded or ERR_MEM on memory error

  **Call shape [`dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L19467):**

  ```lm2
  net\lwip\dns_local_addhost(input_hostname input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-577)

  Source: [dns.c:567](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L567) · [dns.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c76984ec56aba2ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L19681)

  **Result:** the number of entries in the local host-list

  **Call shape [`dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L19681):**

  ```lm2
  net\lwip\dns_local_iterate(input_iterator_fn input_iterator_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-440)

  Source: [dns.c:431](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L431) · [dns.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d73eb5cd155531fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L19592)

  **Result:** ERR_OK if found, ERR_ARG if not found

  **Call shape [`dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L19592):**

  ```lm2
  net\lwip\dns_local_lookup(input_hostname input_addr input_dns_addrtype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-477)

  Source: [dns.c:463](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L463) · [dns.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8a623c2847d3d3d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L19479)

  **Result:** the number of removed entries

  **Call shape [`dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L19479):**

  ```lm2
  net\lwip\dns_local_removehost(input_hostname input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-541)

  Source: [dns.c:530](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L530) · [dns.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_61c881fe49451eb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L23527)

  **Call shape [`dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L23527):**

  ```lm2
  net\lwip\dns_setserver(input_numdns input_dnsserver)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-361)

  Source: [dns.c:353](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L353) · [dns.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c4338fdbe8a7070d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L23808)

  The DNS resolver client timer - handle retries and timeouts and should be called every DNS_TMR_INTERVAL milliseconds (every second by default).

  **Call shape [`dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L23808):**

  ```lm2
  net\lwip\dns_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [dns.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-395)

  Source: [dns.c:390](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L390) · [dns.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5c79c682a6d16b91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8117)

  **Upstream usage excerpt:**

  ```c

  static void onLine(dyad_Event *e) {
    char path[128];
    if (sscanf(e->data, "GET %127s", path) == 1) {
      /* Print request */
      printf("%s %s\n", dyad_getAddress(e->stream), path);
      /* Send header */
      dyad_writef(e->stream, "HTTP/1.1 200 OK\r\n\r\n");
      /* Handle request */
      if (!strcmp(path, "/")) {
        dyad_writef(e->stream, "<html><body><pre>"
                               "<a href='/date'>date</a><br>"
                               "<a href='/count'>count</a><br>"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

  **Call shape [`dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8117):**

  ```lm2
  net\dyad\dyad_getAddress(input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dyad.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1134)

  Source: [dyad.h:96](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L96) · [httpserv.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_9017edee0747072a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Repository: dyad: dyad_getAddress](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L96)

- [`net\enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9129)

  Attempts to do a reverse lookup of the host field in the address parameter.

  **Result:** the null-terminated name of the host in hostName on success
  0 on success
  < 0 on failure

  **Call shape [`enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9129):**

  ```lm2
  net\enet\enet_address_get_host(input_address input_hostName input_nameLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-192) · [win32.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-121)

  Source: [enet.h:550](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L550) · [enet.h:558](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_19318b3d400c50b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_get_host](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L558)

- [`net\enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9138)

  Gives the printable form of the IP address specified in the address parameter.

  **Result:** the null-terminated name of the host in hostName on success
  0 on success
  < 0 on failure

  **Call shape [`enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9138):**

  ```lm2
  net\enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-172) · [win32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-105)

  Source: [enet.h:540](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L540) · [enet.h:548](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_1eef69c015e6b309).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_get_host_ip](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L548)

- [`net\enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L8761)

  Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.

  **Result:** 0 on success
  < 0 on failure
  the address of the given hostName in address on success

  **Call shape [`enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L8761):**

  ```lm2
  net\enet\enet_address_set_host(input_address input_hostName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-117) · [win32.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-90)

  Source: [enet.h:530](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L530) · [enet.h:538](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d6f0944f0ff4b699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_set_host](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L538)

- [`net\enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L8770)

  Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.

  **Result:** 0 on success
  < 0 on failure
  the address of the given hostName in address on success

  **Call shape [`enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L8770):**

  ```lm2
  net\enet\enet_address_set_host_ip(input_address input_hostName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-104) · [win32.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-64)

  Source: [enet.h:520](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L520) · [enet.h:528](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_23884bc6b11fd201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_set_host_ip](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L528)

- [`net\enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8632)

  **Call shape [`enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8632):**

  ```lm2
  net\enet\enet_socket_get_address(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-273) · [win32.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-168)

  Source: [enet.h:501](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L501) · [unix.c:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_ce0122f343d445d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_get_address](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L501)

- [`net\etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L21367)

  Finds (stable) ethernet/IP address pair from ARP table using interface and IP address index.

  **Result:** table index if found, -1 otherwise

  **Call shape [`etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L21367):**

  ```lm2
  net\lwip\etharp_find_addr(input_netif input_ipaddr input_eth_ret input_ip_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [etharp.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-584)

  Source: [etharp.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L572) · [etharp.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c3f08dbfcdbfa5b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L21820)

  Send an icmpv6 'time exceeded' packet, with explicit source and destination addresses.

  **Call shape [`icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L21820):**

  ```lm2
  net\lwip\icmp6_time_exceeded_with_addrs(input_p input_c input_src_addr input_dest_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp6.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-273)

  Source: [icmp6.c:257](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L257) · [icmp6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_76bca386e9de63b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L19668)

  inet_chksum:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L19668):**

  ```lm2
  net\lwip\inet_chksum(input_dataptr input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-555)

  Source: [inet_chksum.c:544](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L544) · [inet_chksum.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_222715dbd9a83724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L24714)

  Calculate a checksum over a chain of pbufs (without pseudo-header, much like inet_chksum only pbufs are used).

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L24714):**

  ```lm2
  net\lwip\inet_chksum_pbuf(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-568)

  Source: [inet_chksum.c:560](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L560) · [inet_chksum.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4b69b2d2b7f21107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22466)

  inet_chksum_pseudo:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22466):**

  ```lm2
  net\lwip\inet_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-310)

  Source: [inet_chksum.c:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L297) · [inet_chksum.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6821539add3ce2d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22529)

  inet_chksum_pseudo_partial:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22529):**

  ```lm2
  net\lwip\inet_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-456)

  Source: [inet_chksum.c:443](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L443) · [inet_chksum.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9ad56bd0a17e1c4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22507)

  ip_chksum_pseudo:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22507):**

  ```lm2
  net\lwip\ip_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-379)

  Source: [inet_chksum.c:366](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L366) · [inet_chksum.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7a55dff495418bef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22574)

  ip_chksum_pseudo_partial:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22574):**

  ```lm2
  net\lwip\ip_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-526)

  Source: [inet_chksum.c:514](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L514) · [inet_chksum.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6955220926bd153e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L18890)

  For backwards compatibility

  **Result:** ip address in network order

  **Call shape [`ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L18890):**

  ```lm2
  net\lwip\ipaddr_addr(input_cp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_addr.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-123)

  Source: [ip4_addr.c:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L115) · [ip4_addr.h:210](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8c66d3294d16a594).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L19523)

  **Result:** 1 on success, 0 on error

  **Call shape [`ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L19523):**

  ```lm2
  net\lwip\ipaddr_aton(input_cp input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-123)

  Source: [ip.c:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L113) · [ip_addr.h:265](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9a9dfc7aa76bbcda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24177)

  **Result:** pointer to a global static (!) buffer that holds the ASCII
  representation of addr

  **Call shape [`ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24177):**

  ```lm2
  net\lwip\ipaddr_ntoa(input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-79)

  Source: [ip.c:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L70) · [ip_addr.h:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_344b542a49ed64dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20302)

  **Result:** either pointer to buf which now holds the ASCII
  representation of addr or NULL if buf was too small

  **Call shape [`ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20302):**

  ```lm2
  net\lwip\ipaddr_ntoa_r(input_addr input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-101)

  Source: [ip.c:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L91) · [ip_addr.h:264](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_09f3c6eb32f33055).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L20102)

  Safe but slow: first call MEMCPY, then call LWIP_CHKSUM. For architectures with big caches, data might still be in cache when generating the checksum after copying.

  **Call shape [`lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L20102):**

  ```lm2
  net\lwip\lwip_chksum_copy(input_dst input_src input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-603)

  Source: [inet_chksum.c:598](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L598) · [inet_chksum.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1bf8dd8d9281e989).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L18908)

  **Call shape [`lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L18908):**

  ```lm2
  net\lwip\lwip_gethostbyname(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netdb.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1d8db589e4f5f93e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L19625)

  **Call shape [`lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L19625):**

  ```lm2
  net\lwip\lwip_gethostbyname_r(input_name input_ret input_buf input_buflen input_result input_h_errnop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netdb.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a3b7790af57db46f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L19725)

  **Call shape [`lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L19725):**

  ```lm2
  net\lwip\lwip_inet_ntop(input_af input_src input_dst input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:627](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b7dca365e3fd5af9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L19709)

  **Call shape [`lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L19709):**

  ```lm2
  net\lwip\lwip_inet_pton(input_af input_src input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:628](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a77c357e5dea907a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L21644)

  A packet is to be transmitted to a specific IPv6 destination on a specific interface. Check if we can find the hardware address of the next hop to use for the packet. If so, give the hardware address to the caller, which should use it to send the packet right away. Otherwise, enqueue the packet for later transmission while looking up the hardware address, if possible.

  **Result:** - ERR_OK on success, ERR_RTE if no route was found for the packet,
  or ERR_MEM if low memory conditions prohibit sending the packet at all.

  **Call shape [`nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L21644):**

  ```lm2
  net\lwip\nd6_get_next_hop_addr_or_queue(input_netif input_q input_ip6addr input_hwaddrp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nd6.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2299)

  Source: [nd6.c:2276](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2276) · [nd6.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7f5410867428691d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L20928)

  Get the type of a netconn (as enum netconn_type).

  **Call shape [`netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L20928):**

  ```lm2
  net\lwip\netconn_getaddr(input_conn input_addr input_port input_local)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L316) · [api.h:319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ec0679517a7e4df3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19534)

  **Call shape [`netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19534):**

  ```lm2
  net\lwip\netconn_gethostbyname(input_name input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:364](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_339aae79c03bb8cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19605)

  **Call shape [`netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19605):**

  ```lm2
  net\lwip\netconn_gethostbyname_addrtype(input_name input_addr input_dns_addrtype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eaa14f0b84bae02e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L21169)

  **Call shape [`netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L21169):**

  ```lm2
  net\lwip\netif_add_noaddr(input_netif input_state input_init input_input)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-250)

  Source: [netif.h:431](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8f38614b7a99fd66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_add_noaddr](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L431)

- [`net\netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21349)

  **Call shape [`netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21349):**

  ```lm2
  net\lwip\netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-681)

  Source: [netif.c:670](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L670) · [netif.h:437](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f65d1973a0cb9b82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_addr](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L437)

- [`net\netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L21266)

  **Call shape [`netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L21266):**

  ```lm2
  net\lwip\netif_set_ipaddr(input_netif input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-523)

  Source: [netif.c:512](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L512) · [netif.h:453](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9269998fdd5a4e05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_set_ipaddr](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L453)

- [`net\netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21335)

  **Call shape [`netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21335):**

  ```lm2
  net\lwip\netifapi_netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netifapi.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_08a0c12a16e9916c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L24188)

  This function is called from netif.c when address is changed

  **Call shape [`udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L24188):**

  ```lm2
  net\lwip\udp_netif_ip_addr_changed(input_old_addr input_new_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1288)

  Source: [udp.c:1283](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1283) · [udp.h:187](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4392af4e2680d76b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_250538f5fde876c0"></a>
#### Call template: `net\cn_endpoint_equals`

Compare two identical IPv4 loopback endpoints without opening a socket.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        net\cute_net\cn_endpoint_t: a
        net\cute_net\cn_endpoint_t: b
        return: int
        run:
            return: net\cn_endpoint_equals(a b)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | A cn_endpoint_t value with type CN_ADDRESS_TYPE_IPV4, IPv4 bytes [127, 0, 0, 1], port 4000. |
| `b` | A separate cn_endpoint_t value with the same type, address bytes and port 4000. |

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L64)

Test execution status: `NOT_RUN`.

### Name resolution

Host and service names are mapped to network addresses and ports.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `local`, `addr`, `port` | Get_tcp_addrinfo reads a connection; local selects the local or remote side, and addr/port receive its address and port. |
| `buf`, `len`, `cont`, `hostname`, `sa`, `flags`, `sockaddr`, `servname` | GetHostname writes the local name to buf with len-byte capacity; cont is an APR pool. GetNameInfo returns hostname for sa; GetServByName sets sockaddr’s port from service name servname. |
| `nodename`, `hints`, `res`, `ai` | GetAddrInfo takes a node/service name and hints, returning a list through res; FreeAddrInfo releases that list as ai. |
| `numdns` | Index of the configured DNS server whose address is returned. |

- [`net\altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L20625)

  **Call shape [`altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L20625):**

  ```lm2
  net\lwip\altcp_get_tcp_addrinfo(input_conn input_local input_addr input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [altcp.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-478)

  Source: [altcp.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2020d0728e621c37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: altcp_get_tcp_addrinfo](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L129)

- [`net\gethostname`](../../docs/core_catalog/bindings/net.lm2#L670)

  Get name of the current machine If the buffer was not large enough, an error will be returned.

  **Call shape [`apr_gethostname`](../../docs/core_catalog/bindings/net.lm2#L670):**

  ```lm2
  net\apr\gethostname(input_buf input_len input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/sockopt.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=en#line-132) · [unix/sockopt.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-389) · [win32/sockopt.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=en#line-289)

  Source: [apr_network_io.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L519) · [apr_network_io.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5e8566fa2a5ac576).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L844)

  Look up the host name from an apr_sockaddr_t. Results can vary significantly between platforms when processing wildcard socket addresses.

  **Call shape [`apr_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L844):**

  ```lm2
  net\apr\getnameinfo(input_hostname input_sa input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-741)

  Source: [apr_network_io.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L471) · [apr_network_io.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e2d93950766f3614).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\getservbyname`](../../docs/core_catalog/bindings/net.lm2#L247)

  Given an apr_sockaddr_t and a service name, set the port for the service

  **Call shape [`apr_getservbyname`](../../docs/core_catalog/bindings/net.lm2#L247):**

  ```lm2
  net\apr\getservbyname(input_sockaddr input_servname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sockaddr.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-871)

  Source: [apr_network_io.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L812) · [apr_network_io.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ff63549b30fa3571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L25630)

  **Result:** IP address of the indexed DNS server or "ip_addr_any" if the DNS
  server has not been configured.

  **Call shape [`dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L25630):**

  ```lm2
  net\lwip\dns_getserver(input_numdns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dns.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-381)

  Source: [dns.c:372](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L372) · [dns.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4e688b14f5cd2869).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L24240)

  **Call shape [`lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L24240):**

  ```lm2
  net\lwip\lwip_freeaddrinfo(input_ai)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netdb.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c9bfdff3aee62e42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L19399)

  **Call shape [`lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L19399):**

  ```lm2
  net\lwip\lwip_getaddrinfo(input_nodename input_servname input_hints input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netdb.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1ef9855c36a9876f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L22787)

  **Call shape [`tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L22787):**

  ```lm2
  net\lwip\tcp_tcp_get_tcp_addrinfo(input_pcb input_local input_addr input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tcp.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2370)

  Source: [tcp.h:480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_215dd4f45f215147).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### IPv4 addresses

This family handles numeric IPv4 addresses, their text form and subnet masks.

| Arguments | Purpose and use |
| --- | --- |
| `cp`, `addr` | Aton parses cp into addr; ntoa reads addr and returns its text. The broadcast test takes the address as an integer. |
| `buf`, `buflen` | IPv4 text output and its byte capacity, including the terminating NUL. |
| `netmask`, `netif` | Netmask is the IPv4 mask to validate; netif supplies the interface context for a broadcast-address test. |

- [`net\ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L23427)

  Determine if an address is a broadcast address on a network interface

  **Result:** returns non-zero if the address is a broadcast address

  **Call shape [`ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L23427):**

  ```lm2
  net\lwip\ip4_addr_isbroadcast_u32(input_addr input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_addr.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-58)

  Source: [ip4_addr.c:50](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L50) · [ip4_addr.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3727d2e819510fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L25560)

  Checks if a netmask is valid (starting with ones, then only zeros)

  **Result:** 1 if the netmask is valid, 0 if it is not

  **Call shape [`ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L25560):**

  ```lm2
  net\lwip\ip4_addr_netmask_valid(input_netmask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_addr.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-93)

  Source: [ip4_addr.c:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L87) · [ip4_addr.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d07e10ad3700a329).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19495)

  Check whether "cp" is a valid ascii representation of an Internet address and convert to a binary address. Returns 1 if the address is valid, 0 if not. This replaces inet_addr, the return value from which cannot distinguish between failure and a local broadcast address.

  **Result:** 1 if cp could be converted to addr, 0 on failure

  **Call shape [`ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19495):**

  ```lm2
  net\lwip\ip4addr_aton(input_cp input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_addr.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-145)

  Source: [ip4_addr.c:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L133) · [ip4_addr.h:214](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0810ebfd7bd991e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24038)

  returns ptr to static buffer; not reentrant!

  **Result:** pointer to a global static (!) buffer that holds the ASCII
  representation of addr

  **Call shape [`ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24038):**

  ```lm2
  net\lwip\ip4addr_ntoa(input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_addr.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-269)

  Source: [ip4_addr.c:260](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L260) · [ip4_addr.h:215](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_02c15d2561ad512e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20228)

  Same as ip4addr_ntoa, but reentrant since a user-supplied buffer is used.

  **Result:** either pointer to buf which now holds the ASCII
  representation of addr or NULL if buf was too small

  **Call shape [`ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20228):**

  ```lm2
  net\lwip\ip4addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_addr.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-285)

  Source: [ip4_addr.c:275](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L275) · [ip4_addr.h:217](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_af029e02368b0c3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_d07e10ad3700a329"></a>
#### Call template: `net\ip4_addr_netmask_valid`

Check the full-width IPv4 subnet mask 255.255.255.255.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        net\lwip\u32_t: netmask
        return: net\lwip\u8_t
        run:
            return: net\ip4_addr_netmask_valid(netmask)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `netmask` | `4294967295` — The all-ones 32-bit mask; its bytes are identical in host and network order. |

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2#L60)

Test execution status: `NOT_RUN`.

### IPv6 addresses

This family handles IPv6 addresses, their text form and interface state.

| Arguments | Purpose and use |
| --- | --- |
| `cp`, `addr`, `buf`, `buflen` | Aton reads cp and writes IPv6 to addr. Ntoa reads addr; the _r variant writes text into buf with buflen-byte capacity. |
| `netif`, `ip6addr`, `dest`, `chosen_idx`, `addr_idx`, `addr6`, `state` | Netif selects the interface. Add_ip6_address adds ip6addr and returns its slot through chosen_idx; addr_idx selects a slot for setting addr6 or state. Select_source_address chooses a source address for dest. |
| `from_mac_48bit`, `i0`, `i1`, `i2`, `i3` | From_mac_48bit selects link-local address construction from a 48-bit MAC. I0…i3 supply the four IPv6 words when setting an address in parts. |
| `p`, `proto`, `proto_len`, `chksum_len`, `src` | P holds the message to checksum; src/dest and proto form the IPv6 pseudo-header. Proto_len is the message length and chksum_len the checked portion, in bytes. |

- [`net\ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22487)

  Calculates the checksum with IPv6 pseudo header used by TCP and UDP for a pbuf chain. IPv6 addresses are expected to be in network byte order.

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22487):**

  ```lm2
  net\lwip\ip6_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-343)

  Source: [inet_chksum.c:331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L331) · [inet_chksum.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e385a4a49b4694fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22552)

  Calculates the checksum with IPv6 pseudo header used by TCP and UDP for a pbuf chain. IPv6 addresses are expected to be in network byte order. Will only compute for a portion of the payload.

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22552):**

  ```lm2
  net\lwip\ip6_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [inet_chksum.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-491)

  Source: [inet_chksum.c:477](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L477) · [inet_chksum.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed5b1a38749aa87e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L21413)

  **Result:** the most suitable source address to use, or NULL if no suitable
  source address is found

  **Call shape [`ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L21413):**

  ```lm2
  net\lwip\ip6_select_source_address(input_netif input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-283)

  Source: [ip6.c:257](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L257) · [ip6.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_30e35ffc503bc459).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19510)

  Check whether "cp" is a valid ascii representation of an IPv6 address and convert to a binary address. Returns 1 if the address is valid, 0 if not.

  **Result:** 1 if cp could be converted to addr, 0 on failure

  **Call shape [`ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19510):**

  ```lm2
  net\lwip\ip6addr_aton(input_cp input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6_addr.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-72)

  Source: [ip6_addr.c:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L62) · [ip6_addr.h:359](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ac074ebf4a5a8a4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24106)

  returns ptr to static buffer; not reentrant!

  **Result:** pointer to a global static (!) buffer that holds the ASCII
  representation of addr

  **Call shape [`ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24106):**

  ```lm2
  net\lwip\ip6addr_ntoa(input_addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6_addr.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-218)

  Source: [ip6_addr.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L209) · [ip6_addr.h:360](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fbb2e1839d1607d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20273)

  Same as ipaddr_ntoa, but reentrant since a user-supplied buffer is used.

  **Result:** either pointer to buf which now holds the ASCII
  representation of addr or NULL if buf was too small

  **Call shape [`ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20273):**

  ```lm2
  net\lwip\ip6addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6_addr.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-234)

  Source: [ip6_addr.c:224](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L224) · [ip6_addr.h:362](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_592b33c7fe421852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L21460)

  **Call shape [`netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L21460):**

  ```lm2
  net\lwip\netif_add_ip6_address(input_netif input_ip6addr input_chosen_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1621)

  Source: [netif.c:1610](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1610) · [netif.h:542](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_158dcf23e8be74fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_add_ip6_address](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L542)

- [`net\netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L21716)

  **Call shape [`netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L21716):**

  ```lm2
  net\lwip\netif_create_ip6_linklocal_address(input_netif input_from_mac_48bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1553)

  Source: [netif.c:1544](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1544) · [netif.h:541](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9d7272d93c0cf265).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_create_ip6_linklocal_address](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L541)

- [`net\netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L21446)

  Checks if a specific local address is present on the netif and returns its index. Depending on its state, it may or may not be assigned to the interface (as per RFC terminology).

  **Result:** >= 0: address found, this is its index
  -1: address not found on this netif

  **Call shape [`netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L21446):**

  ```lm2
  net\lwip\netif_get_ip6_addr_match(input_netif input_ip6addr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1520)

  Source: [netif.c:1505](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1505) · [netif.h:540](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7b60527f0073ecca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_get_ip6_addr_match](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L540)

- [`net\netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L21657)

  **Call shape [`netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L21657):**

  ```lm2
  net\lwip\netif_ip6_addr_set(input_netif input_addr_idx input_addr6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1370)

  Source: [netif.c:1359](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1359) · [netif.h:534](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_83bfd2befb82d702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_ip6_addr_set](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L536)

- [`net\netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L21677)

  Change an IPv6 address of a network interface (internal version taking 4 * u32_t)

  **Call shape [`netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L21677):**

  ```lm2
  net\lwip\netif_ip6_addr_set_parts(input_netif input_addr_idx input_i0 input_i1 input_i2 input_i3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1392)

  Source: [netif.c:1381](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1381) · [netif.h:537](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f165209ce296f021).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_ip6_addr_set_parts](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L537)

- [`net\netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L21704)

  **Call shape [`netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L21704):**

  ```lm2
  net\lwip\netif_ip6_addr_set_state(input_netif input_addr_idx input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [netif.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1449)

  Source: [netif.c:1438](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1438) · [netif.h:539](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8a800cd23640b783).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: netif_ip6_addr_set_state](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L539)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
