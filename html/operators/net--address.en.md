# Addresses and name resolution

Addresses and name resolution — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

An address contains an IP value and, for a transport connection, a port. These methods convert between text and structured addresses, compare them and test subnet membership. Resolving a name may require a separate network request.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3791) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19306) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_dyad.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8145) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_enet.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8513) | Reliable packet delivery over UDP and connection management. |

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

- [`net\acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L21900)

  **Call shape [`acd_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L21900):**

  ```lm2
  net\lwip\acd_netif_ip_addr_changed(input_netif input_old_addr input_new_addr)
  ```

  **C implementation:** [acd.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-525)

  Source: [acd.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Facd.c&lang=en#line-516) · [acd.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Facd.h&lang=en#line-100) · [LMX adapter: net.lm2:21893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21893)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a0bb2cacd2331a24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L729)

  Build an ip-subnet representation from an IP address and optional netmask or number-of-bits.

  **Call shape [`apr_ipsubnet_create`](../../docs/core_catalog/bindings/net.lm2#L729):**

  ```lm2
  net\apr\ipsubnet_create(input_ipsub input_ipstr input_mask_or_numbits input_p)
  ```

  **C implementation:** [sockaddr.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1132)

  Source: [apr_network_io.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-819) · [LMX adapter: net.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-718) · [apr_network_io.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-827) · [LMX adapter: net.lm2:718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ca6dfa9394dae105).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L235)

  Test the IP address in an apr_sockaddr_t against a pre-built ip-subnet representation.

  **Result:** non-zero if the socket address is within the subnet, 0 otherwise

  **Call shape [`apr_ipsubnet_test`](../../docs/core_catalog/bindings/net.lm2#L235):**

  ```lm2
  net\apr\ipsubnet_test(input_ipsub input_sa)
  ```

  **C implementation:** [sockaddr.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1198)

  Source: [apr_network_io.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-832) · [LMX adapter: net.lm2:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-226) · [apr_network_io.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-839) · [LMX adapter: net.lm2:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_401e2c0c4bc33c57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L870)

  Parse hostname/IP address with scope id and port.

  **Call shape [`apr_parse_addr_port`](../../docs/core_catalog/bindings/net.lm2#L870):**

  ```lm2
  net\apr\parse_addr_port(input_addr input_scope_id input_port input_str input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any of the following strings are accepted:
  8080                  (just the port number)
  www.apache.org        (just the hostname)
  www.apache.org:8080   (hostname and port number)
  [fe80::1]:80          (IPv6 numeric address string only)
  [fe80::1%eth0]        (IPv6 numeric address string and scope id)

  Invalid strings:
  (empty string)
  [abc]                 (not valid IPv6 numeric address string)
  abc:65536             (invalid port number)

  If scope id shouldn't be allowed, check for scope_id != NULL in
  addition to checking the return code.  If addr/hostname should be
  required, check for addr == NULL in addition to checking the
  return code.

  </details>

  **C implementation:** [sockaddr.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-250)

  Source: [apr_network_io.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-483) · [LMX adapter: net.lm2:854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-854) · [apr_network_io.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-513) · [LMX adapter: net.lm2:854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3560b40ebcad44fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L894)

  See if the IP addresses in two APR socket addresses are equivalent. Appropriate logic is present for comparing IPv4-mapped IPv6 addresses with IPv4 addresses.

  **Call shape [`apr_sockaddr_equal`](../../docs/core_catalog/bindings/net.lm2#L894):**

  ```lm2
  net\apr\sockaddr_equal(input_addr1 input_addr2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The return value will be non-zero if the addresses
  are equivalent.

  </details>

  **C implementation:** [sockaddr.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-949)

  Source: [apr_network_io.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-781) · [LMX adapter: net.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-886) · [apr_network_io.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-791) · [LMX adapter: net.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_58e672ff480f8f50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L786)

  Copy apr_sockaddr_t src to dst on pool p.

  **Call shape [`apr_sockaddr_info_copy`](../../docs/core_catalog/bindings/net.lm2#L786):**

  ```lm2
  net\apr\sockaddr_info_copy(input_dst input_src input_p)
  ```

  **C implementation:** [sockaddr.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-705)

  Source: [apr_network_io.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-434) · [LMX adapter: net.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-776) · [apr_network_io.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-440) · [LMX adapter: net.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d80d960e9f0a04e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L771)

  Create apr_sockaddr_t from hostname, address family, and port.

  **Call shape [`apr_sockaddr_info_get`](../../docs/core_catalog/bindings/net.lm2#L771):**

  ```lm2
  net\apr\sockaddr_info_get(input_sa input_hostname input_family input_port input_flags input_p)
  ```

  **C implementation:** [sockaddr.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-644)

  Source: [apr_network_io.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-403) · [LMX adapter: net.lm2:750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-750) · [apr_network_io.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-427) · [LMX adapter: net.lm2:750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_96ed36c6d182b4f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L833)

  Return the IP address (in numeric address string format) in an APR socket address. APR will allocate storage for the IP address string from the pool of the apr_sockaddr_t.

  **Call shape [`apr_sockaddr_ip_get`](../../docs/core_catalog/bindings/net.lm2#L833):**

  ```lm2
  net\apr\sockaddr_ip_get(input_addr input_sockaddr)
  ```

  **C implementation:** [sockaddr.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-173)

  Source: [apr_network_io.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-763) · [LMX adapter: net.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-824) · [apr_network_io.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-770) · [LMX adapter: net.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-824)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3f1678c992562b53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L662)

  Write the IP address (in numeric address string format) of the APR socket address `sockaddr` into the buffer `buf` (of size `buflen`).

  **Call shape [`apr_sockaddr_ip_getbuf`](../../docs/core_catalog/bindings/net.lm2#L662):**

  ```lm2
  net\apr\sockaddr_ip_getbuf(input_buf input_buflen input_sockaddr)
  ```

  **C implementation:** [sockaddr.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-118)

  Source: [apr_network_io.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-773) · [LMX adapter: net.lm2:651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-651) · [apr_network_io.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-778) · [LMX adapter: net.lm2:651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6e3e8e77c218b581).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L905)

  See if the IP address in an APR socket address refers to the wildcard address for the protocol family (e.g., INADDR_ANY for IPv4).

  **Call shape [`apr_sockaddr_is_wildcard`](../../docs/core_catalog/bindings/net.lm2#L905):**

  ```lm2
  net\apr\sockaddr_is_wildcard(input_addr)
  ```

  <a id="worked-capi_97abe7954c805e0b"></a>
  **LMX example · `apr_sockaddr_is_wildcard`**

  Record the answer from `sockaddr_is_wildcard` and count true results.

  ```lm2
  int: matches := 0, flag := net\apr\sockaddr_is_wildcard(addr)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The return value will be non-zero if the address is
  initialized and is the wildcard address.

  </details>

  **C implementation:** [sockaddr.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-968)

  Source: [apr_network_io.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-794) · [LMX adapter: net.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-898) · [apr_network_io.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-802) · [LMX adapter: net.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_97abe7954c805e0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L698)

  Retrieve the zone of an IPv6 link-local address object. Both name and id may be NULL, neither are modified if non-NULL in error cases.

  **Result:** Returns APR_EBADIP for non-IPv6 socket or socket without any zone id
  set, or other error if the interface could not be mapped to a name.

  **Call shape [`apr_sockaddr_zone_get`](../../docs/core_catalog/bindings/net.lm2#L698):**

  ```lm2
  net\apr\sockaddr_zone_get(input_sa input_name input_id input_p)
  ```

  **C implementation:** [sockaddr.c:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1270)

  Source: [apr_network_io.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-455) · [LMX adapter: net.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-683) · [apr_network_io.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-466) · [LMX adapter: net.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec8295c4ee12c188).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L249)

  Set the zone of an IPv6 link-local address object.

  **Result:** Returns APR_EBADIP for non-IPv6 socket or an IPv6 address
  which isn't link-local.

  **Call shape [`apr_sockaddr_zone_set`](../../docs/core_catalog/bindings/net.lm2#L249):**

  ```lm2
  net\apr\sockaddr_zone_set(input_sa input_zone_id)
  ```

  **C implementation:** [sockaddr.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-1234)

  Source: [apr_network_io.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-444) · [LMX adapter: net.lm2:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-240) · [apr_network_io.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-451) · [LMX adapter: net.lm2:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-240)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_472d2d2a84f1dbdf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L745)

  Return an address associated with a socket; either the address to which the socket is bound locally or the address of the peer to which the socket is connected.

  **Call shape [`apr_socket_addr_get`](../../docs/core_catalog/bindings/net.lm2#L745):**

  ```lm2
  net\apr\socket_addr_get(input_sa input_which input_sock)
  ```

  **C implementation:** [sockaddr.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-219)

  Source: [apr_network_io.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-751) · [LMX adapter: net.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-734) · [apr_network_io.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-759) · [LMX adapter: net.lm2:734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3953c4beeffce1a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24919)

  check if AutoIP supplied netif->ip_addr

  **Result:** 1 if AutoIP supplied netif->ip_addr (state BOUND),
  0 otherwise

  **Call shape [`autoip_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24919):**

  ```lm2
  net\lwip\autoip_supplied_address(input_netif)
  ```

  **C implementation:** [autoip.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-363)

  Source: [autoip.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fautoip.c&lang=en#line-356) · [autoip.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fautoip.h&lang=en#line-77) · [LMX adapter: net.lm2:24912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24912)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0973d5e144689de5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3882)

  **Call shape [`cn_endpoint_equals`](../../docs/core_catalog/bindings/net.lm2#L3882):**

  ```lm2
  net\cute_net\cn_endpoint_equals(input_a input_b)
  ```

  **Implementation in header:** [cute_net.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4898) · [LMX adapter: net.lm2:3876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3876)

  Source: [cute_net.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-279) · [LMX adapter: net.lm2:3876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3876)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_250538f5fde876c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L4112)

  **Call shape [`cn_endpoint_init`](../../docs/core_catalog/bindings/net.lm2#L4112):**

  ```lm2
  net\cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
  ```

  **Implementation in header:** [cute_net.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4817) · [LMX adapter: net.lm2:4105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4105)

  Source: [cute_net.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-277) · [LMX adapter: net.lm2:4105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4105)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_6d407134d422aa73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_cute_endpoint"></a>
  **Parse a node address and compare endpoints**

  An endpoint combines an IP address and a port number. Parse 127.0.0.1:4000 and format the result back as text.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCuteEndpoint:
      return: int
      run:
          net\cute_net\cn_endpoint_t: first restored other
          [128]char: text
          Standard\assert(net\cute_net\cn_endpoint_init(@first "127.0.0.1:4000") = 0)
          net\cute_net\cn_endpoint_to_string(first @text[0] 128)
          Standard\assert(Standard\strcmp(@text[0] "127.0.0.1:4000") = 0)
          Standard\assert(net\cute_net\cn_endpoint_init(@restored @text[0]) = 0 && net\cute_net\cn_endpoint_equals(first restored))
          Standard\assert(net\cute_net\cn_endpoint_init(@other "127.0.0.1:4001") = 0 && net\cute_net\cn_endpoint_equals(first other) = 0)
          Standard\assert(net\cute_net\cn_endpoint_init(@other "invalid") != 0)
          Standard\puts("endpoint = 127.0.0.1:4000; port change detected")
          return: 0
  ```

  Parsing that text produces an equal endpoint. Port 4001 identifies a different endpoint, and invalid text is rejected; no socket is opened.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.lm3&lang=en&ref=main#line-1)

- [`net\cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3974)

  **Call shape [`cn_endpoint_to_string`](../../docs/core_catalog/bindings/net.lm2#L3974):**

  ```lm2
  net\cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
  ```

  **Implementation in header:** [cute_net.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4858) · [LMX adapter: net.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3966)

  Source: [cute_net.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-278) · [LMX adapter: net.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3966)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5fe3b37bea1cc0a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24624)

  check if DHCP supplied netif->ip_addr

  **Result:** 1 if DHCP supplied netif->ip_addr (states BOUND or RENEWING),
  0 otherwise

  **Call shape [`dhcp_supplied_address`](../../docs/core_catalog/bindings/net.lm2#L24624):**

  ```lm2
  net\lwip\dhcp_supplied_address(input_netif)
  ```

  **C implementation:** [dhcp.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-2000)

  Source: [dhcp.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fdhcp.c&lang=en#line-1993) · [dhcp.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdhcp.h&lang=en#line-134) · [LMX adapter: net.lm2:24617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24617)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_93dbb5f406e9aa92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19972)

  **Result:** a err_t return code.

  **Call shape [`dns_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19972):**

  ```lm2
  net\lwip\dns_gethostbyname(input_hostname input_addr input_found input_callback_arg)
  ```

  **C implementation:** [dns.c:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-1549)

  Source: [dns.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-1528) · [dns.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-109) · [LMX adapter: net.lm2:19958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19958)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e4f7865d3416b5a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19994)

  **Call shape [`dns_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L19994):**

  ```lm2
  net\lwip\dns_gethostbyname_addrtype(input_hostname input_addr input_found input_callback_arg input_dns_addrtype)
  ```

  **C implementation:** [dns.c:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-1570)

  Source: [dns.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-1555) · [dns.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-111) · [LMX adapter: net.lm2:19977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19977)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5cff9e259752b40c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_init`](../../docs/core_catalog/bindings/net.lm2#L24224)

  Initialize the resolver: set up the UDP pcb and configure the default server (if DNS_SERVER_ADDRESS is set).

  **Call shape [`dns_init`](../../docs/core_catalog/bindings/net.lm2#L24224):**

  ```lm2
  net\lwip\dns_init()
  ```

  **C implementation:** [dns.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-315)

  Source: [dns.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-310) · [dns.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-105) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f83a60215cff8134).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L19886)

  **Result:** ERR_OK if succeeded or ERR_MEM on memory error

  **Call shape [`dns_local_addhost`](../../docs/core_catalog/bindings/net.lm2#L19886):**

  ```lm2
  net\lwip\dns_local_addhost(input_hostname input_addr)
  ```

  **C implementation:** [dns.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-577)

  Source: [dns.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-567) · [dns.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-121) · [LMX adapter: net.lm2:19878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19878)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c76984ec56aba2ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L20099)

  **Result:** the number of entries in the local host-list

  **Call shape [`dns_local_iterate`](../../docs/core_catalog/bindings/net.lm2#L20099):**

  ```lm2
  net\lwip\dns_local_iterate(input_iterator_fn input_iterator_arg)
  ```

  **C implementation:** [dns.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-440)

  Source: [dns.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-431) · [dns.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-117) · [LMX adapter: net.lm2:20091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20091)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d73eb5cd155531fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L20011)

  **Result:** ERR_OK if found, ERR_ARG if not found

  **Call shape [`dns_local_lookup`](../../docs/core_catalog/bindings/net.lm2#L20011):**

  ```lm2
  net\lwip\dns_local_lookup(input_hostname input_addr input_dns_addrtype)
  ```

  **C implementation:** [dns.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-477)

  Source: [dns.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-463) · [dns.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-118) · [LMX adapter: net.lm2:19999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19999)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8a623c2847d3d3d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L19898)

  **Result:** the number of removed entries

  **Call shape [`dns_local_removehost`](../../docs/core_catalog/bindings/net.lm2#L19898):**

  ```lm2
  net\lwip\dns_local_removehost(input_hostname input_addr)
  ```

  **C implementation:** [dns.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-541)

  Source: [dns.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-530) · [dns.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-120) · [LMX adapter: net.lm2:19890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19890)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_61c881fe49451eb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L23918)

  **Call shape [`dns_setserver`](../../docs/core_catalog/bindings/net.lm2#L23918):**

  ```lm2
  net\lwip\dns_setserver(input_numdns input_dnsserver)
  ```

  **C implementation:** [dns.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-361)

  Source: [dns.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-353) · [dns.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-107) · [LMX adapter: net.lm2:23912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23912)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c4338fdbe8a7070d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L24231)

  The DNS resolver client timer - handle retries and timeouts and should be called every DNS_TMR_INTERVAL milliseconds (every second by default).

  **Call shape [`dns_tmr`](../../docs/core_catalog/bindings/net.lm2#L24231):**

  ```lm2
  net\lwip\dns_tmr()
  ```

  **C implementation:** [dns.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-395)

  Source: [dns.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-390) · [dns.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-106) · [LMX adapter: net.lm2:24190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5c79c682a6d16b91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8407)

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

  The server needs TCP port 8000. Try paths `/`, `/date`, `/count` and `/ip`. Example license — MIT.

  **Call shape [`dyad_getAddress`](../../docs/core_catalog/bindings/net.lm2#L8407):**

  ```lm2
  net\dyad\dyad_getAddress(input_stream)
  ```

  **C implementation:** [dyad.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1134)

  Source: [dyad.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-96) · [LMX adapter: net.lm2:8401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8401) · [httpserv.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_9017edee0747072a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:96 (dyad: dyad_getAddress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-96) · [LMX adapter: net.lm2:8401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8401)

- [`net\enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9453)

  Attempts to do a reverse lookup of the host field in the address parameter.

  **Result:** the null-terminated name of the host in hostName on success
  0 on success
  < 0 on failure

  **Call shape [`enet_address_get_host`](../../docs/core_catalog/bindings/net.lm2#L9453):**

  ```lm2
  net\enet\enet_address_get_host(input_address input_hostName input_nameLength)
  ```

  **C implementation — source variants:** [unix.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-192) · [win32.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-121)

  Source: [enet.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-550) · [LMX adapter: net.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442) · [enet.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-558) · [LMX adapter: net.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_19318b3d400c50b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:558 (enet: enet_address_get_host)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-558) · [LMX adapter: net.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)

- [`net\enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9462)

  Gives the printable form of the IP address specified in the address parameter.

  **Result:** the null-terminated name of the host in hostName on success
  0 on success
  < 0 on failure

  **Call shape [`enet_address_get_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9462):**

  ```lm2
  net\enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
  ```

  **C implementation — source variants:** [unix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-172) · [win32.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-105)

  Source: [enet.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-540) · [LMX adapter: net.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442) · [enet.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-548) · [LMX adapter: net.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_1eef69c015e6b309).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:548 (enet: enet_address_get_host_ip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-548) · [LMX adapter: net.lm2:9442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)

- [`net\enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L9078)

  Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.

  **Result:** 0 on success
  < 0 on failure
  the address of the given hostName in address on success

  **Call shape [`enet_address_set_host`](../../docs/core_catalog/bindings/net.lm2#L9078):**

  ```lm2
  net\enet\enet_address_set_host(input_address input_hostName)
  ```

  **C implementation — source variants:** [unix.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-117) · [win32.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-90)

  Source: [enet.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-530) · [LMX adapter: net.lm2:9068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068) · [enet.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-538) · [LMX adapter: net.lm2:9068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d6f0944f0ff4b699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:538 (enet: enet_address_set_host)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-538) · [LMX adapter: net.lm2:9068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)

- [`net\enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9087)

  Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.

  **Result:** 0 on success
  < 0 on failure
  the address of the given hostName in address on success

  **Call shape [`enet_address_set_host_ip`](../../docs/core_catalog/bindings/net.lm2#L9087):**

  ```lm2
  net\enet\enet_address_set_host_ip(input_address input_hostName)
  ```

  **C implementation — source variants:** [unix.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-104) · [win32.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-64)

  Source: [enet.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-520) · [LMX adapter: net.lm2:9068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068) · [enet.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-528) · [LMX adapter: net.lm2:9068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_23884bc6b11fd201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:528 (enet: enet_address_set_host_ip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-528) · [LMX adapter: net.lm2:9068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)

- [`net\enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8948)

  **Call shape [`enet_socket_get_address`](../../docs/core_catalog/bindings/net.lm2#L8948):**

  ```lm2
  net\enet\enet_socket_get_address(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [unix.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-273) · [win32.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-168)

  Source: [enet.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-501) · [LMX adapter: net.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8941) · [unix.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-273)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_ce0122f343d445d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:501 (enet: enet_socket_get_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-501) · [LMX adapter: net.lm2:8941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8941)

- [`net\etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L21795)

  Finds (stable) ethernet/IP address pair from ARP table using interface and IP address index.

  **Result:** table index if found, -1 otherwise

  **Call shape [`etharp_find_addr`](../../docs/core_catalog/bindings/net.lm2#L21795):**

  ```lm2
  net\lwip\etharp_find_addr(input_netif input_ipaddr input_eth_ret input_ip_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: the addresses in the ARP table are in network order!

  </details>

  **C implementation:** [etharp.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-584)

  Source: [etharp.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fetharp.c&lang=en#line-572) · [etharp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fetharp.h&lang=en#line-78) · [LMX adapter: net.lm2:21782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21782)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c3f08dbfcdbfa5b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L22243)

  Send an icmpv6 'time exceeded' packet, with explicit source and destination addresses.

  **Call shape [`icmp6_time_exceeded_with_addrs`](../../docs/core_catalog/bindings/net.lm2#L22243):**

  ```lm2
  net\lwip\icmp6_time_exceeded_with_addrs(input_p input_c input_src_addr input_dest_addr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be used to send a response sometime after receiving the
  packet for which this response is meant. The provided source and destination
  addresses are used primarily to retain their zone information.

  </details>

  **C implementation:** [icmp6.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-273)

  Source: [icmp6.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-257) · [icmp6.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-60) · [LMX adapter: net.lm2:22232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22232)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_76bca386e9de63b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L20086)

  inet_chksum:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum`](../../docs/core_catalog/bindings/net.lm2#L20086):**

  ```lm2
  net\lwip\inet_chksum(input_dataptr input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the Internet checksum over a portion of memory. Used primarily for IP
  and ICMP.

  </details>

  **C implementation:** [inet_chksum.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-555)

  Source: [inet_chksum.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-544) · [inet_chksum.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-74) · [LMX adapter: net.lm2:20077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20077)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_222715dbd9a83724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L25139)

  Calculate a checksum over a chain of pbufs (without pseudo-header, much like inet_chksum only pbufs are used).

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum_pbuf`](../../docs/core_catalog/bindings/net.lm2#L25139):**

  ```lm2
  net\lwip\inet_chksum_pbuf(input_p)
  ```

  **C implementation:** [inet_chksum.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-568)

  Source: [inet_chksum.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-560) · [inet_chksum.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-75) · [LMX adapter: net.lm2:25132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25132)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4b69b2d2b7f21107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22867)

  inet_chksum_pseudo:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22867):**

  ```lm2
  net\lwip\inet_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the IPv4 pseudo Internet checksum used by TCP and UDP for a pbuf chain.
  IP addresses are expected to be in network byte order.

  </details>

  **C implementation:** [inet_chksum.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-310)

  Source: [inet_chksum.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-297) · [inet_chksum.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-81) · [LMX adapter: net.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22853)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6821539add3ce2d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22926)

  inet_chksum_pseudo_partial:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`inet_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22926):**

  ```lm2
  net\lwip\inet_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the IPv4 pseudo Internet checksum used by TCP and UDP for a pbuf chain.
  IP addresses are expected to be in network byte order.

  </details>

  **C implementation:** [inet_chksum.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-456)

  Source: [inet_chksum.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-443) · [inet_chksum.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-83) · [LMX adapter: net.lm2:22911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22911)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9ad56bd0a17e1c4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22906)

  ip_chksum_pseudo:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22906):**

  ```lm2
  net\lwip\ip_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the IPv4 or IPv6 pseudo Internet checksum used by TCP and UDP for a pbuf chain.
  IP addresses are expected to be in network byte order.

  </details>

  **C implementation:** [inet_chksum.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-379)

  Source: [inet_chksum.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-366) · [inet_chksum.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-95) · [LMX adapter: net.lm2:22892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22892)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7a55dff495418bef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22967)

  ip_chksum_pseudo_partial:

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22967):**

  ```lm2
  net\lwip\ip_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calculates the IPv4 or IPv6 pseudo Internet checksum used by TCP and UDP for a pbuf chain.

  </details>

  **C implementation:** [inet_chksum.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-526)

  Source: [inet_chksum.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-514) · [inet_chksum.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-97) · [LMX adapter: net.lm2:22952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22952)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6955220926bd153e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L19412)

  For backwards compatibility

  **Result:** ip address in network order

  **Call shape [`ipaddr_addr`](../../docs/core_catalog/bindings/net.lm2#L19412):**

  ```lm2
  net\lwip\ipaddr_addr(input_cp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Ascii internet address interpretation routine.
  The value returned is in network order.

  </details>

  **C implementation:** [ip4_addr.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-123)

  Source: [ip4_addr.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-115) · [ip4_addr.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=en#line-210) · [LMX adapter: net.lm2:19405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19405)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8c66d3294d16a594).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L19942)

  **Result:** 1 on success, 0 on error

  **Call shape [`ipaddr_aton`](../../docs/core_catalog/bindings/net.lm2#L19942):**

  ```lm2
  net\lwip\ipaddr_aton(input_cp input_addr)
  ```

  **C implementation:** [ip.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-123)

  Source: [ip.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-113) · [ip_addr.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=en#line-265) · [LMX adapter: net.lm2:19934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19934)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9a9dfc7aa76bbcda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24602)

  **Result:** pointer to a global static (!) buffer that holds the ASCII
  representation of addr

  **Call shape [`ipaddr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24602):**

  ```lm2
  net\lwip\ipaddr_ntoa(input_addr)
  ```

  **C implementation:** [ip.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-79)

  Source: [ip.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-70) · [ip_addr.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=en#line-263) · [LMX adapter: net.lm2:24596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24596)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_344b542a49ed64dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20725)

  **Result:** either pointer to buf which now holds the ASCII
  representation of addr or NULL if buf was too small

  **Call shape [`ipaddr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20725):**

  ```lm2
  net\lwip\ipaddr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **C implementation:** [ip.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-101)

  Source: [ip.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-91) · [ip_addr.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip_addr.h&lang=en#line-264) · [LMX adapter: net.lm2:20715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20715)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_09f3c6eb32f33055).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L20525)

  Safe but slow: first call MEMCPY, then call LWIP_CHKSUM. For architectures with big caches, data might still be in cache when generating the checksum after copying.

  **Call shape [`lwip_chksum_copy`](../../docs/core_catalog/bindings/net.lm2#L20525):**

  ```lm2
  net\lwip\lwip_chksum_copy(input_dst input_src input_len)
  ```

  **C implementation:** [inet_chksum.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-603)

  Source: [inet_chksum.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-598) · [inet_chksum.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-77) · [LMX adapter: net.lm2:20514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20514)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1bf8dd8d9281e989).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19430)

  **Call shape [`lwip_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19430):**

  ```lm2
  net\lwip\lwip_gethostbyname(input_name)
  ```

  Source: [netdb.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=en#line-122) · [LMX adapter: net.lm2:19425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19425)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1d8db589e4f5f93e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L20044)

  **Call shape [`lwip_gethostbyname_r`](../../docs/core_catalog/bindings/net.lm2#L20044):**

  ```lm2
  net\lwip\lwip_gethostbyname_r(input_name input_ret input_buf input_buflen input_result input_h_errnop)
  ```

  Source: [netdb.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=en#line-123) · [LMX adapter: net.lm2:20029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20029)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a3b7790af57db46f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L20143)

  **Call shape [`lwip_inet_ntop`](../../docs/core_catalog/bindings/net.lm2#L20143):**

  ```lm2
  net\lwip\lwip_inet_ntop(input_af input_src input_dst input_size)
  ```

  Source: [sockets.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-627) · [LMX adapter: net.lm2:20132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20132)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b7dca365e3fd5af9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L20127)

  **Call shape [`lwip_inet_pton`](../../docs/core_catalog/bindings/net.lm2#L20127):**

  ```lm2
  net\lwip\lwip_inet_pton(input_af input_src input_dst)
  ```

  Source: [sockets.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-628) · [LMX adapter: net.lm2:20118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20118)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a77c357e5dea907a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L22071)

  A packet is to be transmitted to a specific IPv6 destination on a specific interface. Check if we can find the hardware address of the next hop to use for the packet. If so, give the hardware address to the caller, which should use it to send the packet right away. Otherwise, enqueue the packet for later transmission while looking up the hardware address, if possible.

  **Result:** - ERR_OK on success, ERR_RTE if no route was found for the packet,
  or ERR_MEM if low memory conditions prohibit sending the packet at all.

  **Call shape [`nd6_get_next_hop_addr_or_queue`](../../docs/core_catalog/bindings/net.lm2#L22071):**

  ```lm2
  net\lwip\nd6_get_next_hop_addr_or_queue(input_netif input_q input_ip6addr input_hwaddrp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  As such, this function returns one of three different possible results:

  - ERR_OK with a non-NULL 'hwaddrp': the caller should send the packet now.
  - ERR_OK with a NULL 'hwaddrp': the packet has been enqueued for later.
  - not ERR_OK: something went wrong; forward the error upward in the stack.

  </details>

  **C implementation:** [nd6.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2299)

  Source: [nd6.c:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fnd6.c&lang=en#line-2276) · [nd6.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnd6.h&lang=en#line-73) · [LMX adapter: net.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22053)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7f5410867428691d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L21357)

  Get the type of a netconn (as enum netconn_type).

  **Call shape [`netconn_getaddr`](../../docs/core_catalog/bindings/net.lm2#L21357):**

  ```lm2
  net\lwip\netconn_getaddr(input_conn input_addr input_port input_local)
  ```

  Source: [api.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-316) · [LMX adapter: net.lm2:21345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21345) · [api.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-319) · [LMX adapter: net.lm2:21345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21345)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ec0679517a7e4df3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19953)

  **Call shape [`netconn_gethostbyname`](../../docs/core_catalog/bindings/net.lm2#L19953):**

  ```lm2
  net\lwip\netconn_gethostbyname(input_name input_addr)
  ```

  Source: [api.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-364) · [LMX adapter: net.lm2:19946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19946)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_339aae79c03bb8cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L20024)

  **Call shape [`netconn_gethostbyname_addrtype`](../../docs/core_catalog/bindings/net.lm2#L20024):**

  ```lm2
  net\lwip\netconn_gethostbyname_addrtype(input_name input_addr input_dns_addrtype)
  ```

  Source: [api.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-361) · [LMX adapter: net.lm2:20015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20015)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eaa14f0b84bae02e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L21605)

  **Call shape [`netif_add_noaddr`](../../docs/core_catalog/bindings/net.lm2#L21605):**

  ```lm2
  net\lwip\netif_add_noaddr(input_netif input_state input_init input_input)
  ```

  **C implementation:** [netif.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-250)

  Source: [netif.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-431) · [LMX adapter: net.lm2:21594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21594)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8f38614b7a99fd66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:431 (lwip: netif_add_noaddr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-431) · [LMX adapter: net.lm2:21594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21594)

- [`net\netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21777)

  **Call shape [`netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21777):**

  ```lm2
  net\lwip\netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  **C implementation:** [netif.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-681)

  Source: [netif.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-670) · [netif.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-437) · [LMX adapter: net.lm2:21769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21769)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f65d1973a0cb9b82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:437 (lwip: netif_set_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-437) · [LMX adapter: net.lm2:21769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21769)

- [`net\netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L21702)

  **Call shape [`netif_set_ipaddr`](../../docs/core_catalog/bindings/net.lm2#L21702):**

  ```lm2
  net\lwip\netif_set_ipaddr(input_netif input_ipaddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: call netif_set_addr() if you also want to change netmask and
  default gateway

  </details>

  **C implementation:** [netif.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-523)

  Source: [netif.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-512) · [netif.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-453) · [LMX adapter: net.lm2:21696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21696)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9269998fdd5a4e05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:453 (lwip: netif_set_ipaddr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-453) · [LMX adapter: net.lm2:21696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21696)

- [`net\netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21765)

  **Call shape [`netifapi_netif_set_addr`](../../docs/core_catalog/bindings/net.lm2#L21765):**

  ```lm2
  net\lwip\netifapi_netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
  ```

  Source: [netifapi.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetifapi.h&lang=en#line-78) · [LMX adapter: net.lm2:21756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21756)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_08a0c12a16e9916c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L24612)

  This function is called from netif.c when address is changed

  **Call shape [`udp_netif_ip_addr_changed`](../../docs/core_catalog/bindings/net.lm2#L24612):**

  ```lm2
  net\lwip\udp_netif_ip_addr_changed(input_old_addr input_new_addr)
  ```

  **C implementation:** [udp.c:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1288)

  Source: [udp.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1283) · [udp.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-187) · [LMX adapter: net.lm2:24606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24606)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4392af4e2680d76b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_250538f5fde876c0"></a>
#### LMX example · `cn_endpoint_equals`

Two records hold IPv4 address `127.0.0.1` and port 4000. Do they identify the same endpoint?

```lm2
SameEndpoint:
    net\cute_net\cn_endpoint_t: original
    net\cute_net\cn_endpoint_t: copyOfEndpoint
    return: int
    run:
        return: net\cute_net\cn_endpoint_equals(original copyOfEndpoint)
```

The result 1 confirms that both address and port match. The comparison requires no connection.

[`cn_endpoint_equals`](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_250538f5fde876c0) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L56) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2#L70)

**Practical examples**

- [Parse a node address and compare endpoints](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#scenario-more_systems_cute_endpoint)

### Name resolution

Host and service names are mapped to network addresses and ports.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `local`, `addr`, `port` | Get_tcp_addrinfo reads a connection; local selects the local or remote side, and addr/port receive its address and port. |
| `buf`, `len`, `cont`, `hostname`, `sa`, `flags`, `sockaddr`, `servname` | GetHostname writes the local name to buf with len-byte capacity; cont is an APR pool. GetNameInfo returns hostname for sa; GetServByName sets sockaddr’s port from service name servname. |
| `nodename`, `hints`, `res`, `ai` | GetAddrInfo takes a node/service name and hints, returning a list through res; FreeAddrInfo releases that list as ai. |
| `numdns` | Index of the configured DNS server whose address is returned. |

- [`net\altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L21049)

  **Call shape [`altcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L21049):**

  ```lm2
  net\lwip\altcp_get_tcp_addrinfo(input_conn input_local input_addr input_port)
  ```

  **C implementation:** [altcp.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-478)

  Source: [altcp.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-129) · [LMX adapter: net.lm2:21038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21038)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2020d0728e621c37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:129 (lwip: altcp_get_tcp_addrinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-129) · [LMX adapter: net.lm2:21038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21038)

- [`net\gethostname`](../../docs/core_catalog/bindings/net.lm2#L678)

  Get name of the current machine If the buffer was not large enough, an error will be returned.

  **Call shape [`apr_gethostname`](../../docs/core_catalog/bindings/net.lm2#L678):**

  ```lm2
  net\apr\gethostname(input_buf input_len input_cont)
  ```

  **C implementation — source variants:** [os2/sockopt.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=en#line-132) · [unix/sockopt.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-389) · [win32/sockopt.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=en#line-289)

  Source: [apr_network_io.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-519) · [LMX adapter: net.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-667) · [apr_network_io.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-527) · [LMX adapter: net.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-667)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5e8566fa2a5ac576).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L849)

  Look up the host name from an apr_sockaddr_t. Results can vary significantly between platforms when processing wildcard socket addresses.

  **Call shape [`apr_getnameinfo`](../../docs/core_catalog/bindings/net.lm2#L849):**

  ```lm2
  net\apr\getnameinfo(input_hostname input_sa input_flags)
  ```

  **C implementation:** [sockaddr.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-741)

  Source: [apr_network_io.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-471) · [LMX adapter: net.lm2:838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-838) · [apr_network_io.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-479) · [LMX adapter: net.lm2:838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-838)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e2d93950766f3614).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\getservbyname`](../../docs/core_catalog/bindings/net.lm2#L261)

  Given an apr_sockaddr_t and a service name, set the port for the service

  **Call shape [`apr_getservbyname`](../../docs/core_catalog/bindings/net.lm2#L261):**

  ```lm2
  net\apr\getservbyname(input_sockaddr input_servname)
  ```

  **C implementation:** [sockaddr.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockaddr.c&lang=en#line-871)

  Source: [apr_network_io.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-812) · [LMX adapter: net.lm2:253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-253) · [apr_network_io.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-817) · [LMX adapter: net.lm2:253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-253)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ff63549b30fa3571).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L26190)

  **Result:** IP address of the indexed DNS server or "ip_addr_any" if the DNS
  server has not been configured.

  **Call shape [`dns_getserver`](../../docs/core_catalog/bindings/net.lm2#L26190):**

  ```lm2
  net\lwip\dns_getserver(input_numdns)
  ```

  <a id="worked-capi_4e688b14f5cd2869"></a>
  **LMX example · `dns_getserver`**

  Save the address returned by `dns_getserver` and check it before accessing the data.

  ```lm2
  const: @net\lwip\ip_addr_t: address := net\lwip\dns_getserver(numdns)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [dns.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-381)

  Source: [dns.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdns.c&lang=en#line-372) · [dns.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdns.h&lang=en#line-108) · [LMX adapter: net.lm2:26184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26184)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4e688b14f5cd2869).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L24664)

  **Call shape [`lwip_freeaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L24664):**

  ```lm2
  net\lwip\lwip_freeaddrinfo(input_ai)
  ```

  Source: [netdb.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=en#line-125) · [LMX adapter: net.lm2:24660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24660)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c9bfdff3aee62e42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L19821)

  **Call shape [`lwip_getaddrinfo`](../../docs/core_catalog/bindings/net.lm2#L19821):**

  ```lm2
  net\lwip\lwip_getaddrinfo(input_nodename input_servname input_hints input_res)
  ```

  Source: [netdb.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetdb.h&lang=en#line-126) · [LMX adapter: net.lm2:19810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19810)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1ef9855c36a9876f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L23178)

  **Call shape [`tcp_tcp_get_tcp_addrinfo`](../../docs/core_catalog/bindings/net.lm2#L23178):**

  ```lm2
  net\lwip\tcp_tcp_get_tcp_addrinfo(input_pcb input_local input_addr input_port)
  ```

  **C implementation:** [tcp.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2370)

  Source: [tcp.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-480) · [LMX adapter: net.lm2:23167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23167)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_215dd4f45f215147).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### IPv4 addresses

This family handles numeric IPv4 addresses, their text form and subnet masks.

| Arguments | Purpose and use |
| --- | --- |
| `cp`, `addr` | Aton parses cp into addr; ntoa reads addr and returns its text. The broadcast test takes the address as an integer. |
| `buf`, `buflen` | IPv4 text output and its byte capacity, including the terminating NUL. |
| `netmask`, `netif` | Netmask is the IPv4 mask to validate; netif supplies the interface context for a broadcast-address test. |

- [`net\ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L23818)

  Determine if an address is a broadcast address on a network interface

  **Result:** returns non-zero if the address is a broadcast address

  **Call shape [`ip4_addr_isbroadcast_u32`](../../docs/core_catalog/bindings/net.lm2#L23818):**

  ```lm2
  net\lwip\ip4_addr_isbroadcast_u32(input_addr input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to ip4_addr_eq

  </details>

  **C implementation:** [ip4_addr.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-58)

  Source: [ip4_addr.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-50) · [ip4_addr.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=en#line-150) · [LMX adapter: net.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23809)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3727d2e819510fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L26118)

  Checks if a netmask is valid (starting with ones, then only zeros)

  **Result:** 1 if the netmask is valid, 0 if it is not

  **Call shape [`ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/net.lm2#L26118):**

  ```lm2
  net\lwip\ip4_addr_netmask_valid(input_netmask)
  ```

  **C implementation:** [ip4_addr.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-93)

  Source: [ip4_addr.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-87) · [ip4_addr.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=en#line-163) · [LMX adapter: net.lm2:26111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26111)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d07e10ad3700a329).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19914)

  Check whether "cp" is a valid ascii representation of an Internet address and convert to a binary address. Returns 1 if the address is valid, 0 if not. This replaces inet_addr, the return value from which cannot distinguish between failure and a local broadcast address.

  **Result:** 1 if cp could be converted to addr, 0 on failure

  **Call shape [`ip4addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19914):**

  ```lm2
  net\lwip\ip4addr_aton(input_cp input_addr)
  ```

  **C implementation:** [ip4_addr.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-145)

  Source: [ip4_addr.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-133) · [ip4_addr.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=en#line-214) · [LMX adapter: net.lm2:19903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19903)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0810ebfd7bd991e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

  <a id="scenario-more_systems_lwip_ipv4_text"></a>
  **Parse an IPv4 address and validate its netmask**

  Convert 192.0.2.25 from text and back. An IPv4 netmask is valid when its one bits form a contiguous prefix.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsLwipIpv4Text:
      return: int
      run:
          net\lwip\ip4_addr_t: address mask
          [16]char: text
          Standard\assert(net\lwip\ip4addr_aton("192.0.2.25" @address))
          Standard\assert(net\lwip\ip4addr_ntoa_r(@address @text[0] 16) = @text[0])
          Standard\assert(Standard\strcmp(@text[0] "192.0.2.25") = 0)
          Standard\assert(net\lwip\ip4addr_aton("255.255.255.0" @mask) && net\lwip\ip4_addr_netmask_valid(mask\addr))
          Standard\assert(net\lwip\ip4addr_aton("255.0.255.0" @mask) && net\lwip\ip4_addr_netmask_valid(mask\addr) = 0)
          Standard\assert(net\lwip\ip4addr_aton("300.0.0.1" @address) = 0)
          Standard\puts("IPv4 preserved; /24 mask valid; broken mask rejected")
          return: 0
  ```

  The address is preserved, 255.255.255.0 is a valid mask and 255.0.255.0 is not. These operations require no network interface.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_lwip_ipv4_text.lm3&lang=en&ref=main#line-1)

- [`net\ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24467)

  returns ptr to static buffer; not reentrant!

  **Result:** pointer to a global static (!) buffer that holds the ASCII
  representation of addr

  **Call shape [`ip4addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24467):**

  ```lm2
  net\lwip\ip4addr_ntoa(input_addr)
  ```

  <a id="worked-capi_02c15d2561ad512e"></a>
  **LMX example · `ip4addr_ntoa`**

  Save the address returned by `ip4addr_ntoa` and check it before accessing the data.

  ```lm2
  @char: address := net\lwip\ip4addr_ntoa(addr)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Convert numeric IP address into decimal dotted ASCII representation.
  returns ptr to static buffer; not reentrant!

  </details>

  **C implementation:** [ip4_addr.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-269)

  Source: [ip4_addr.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-260) · [ip4_addr.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=en#line-215) · [LMX adapter: net.lm2:24460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24460)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_02c15d2561ad512e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20651)

  Same as ip4addr_ntoa, but reentrant since a user-supplied buffer is used.

  **Result:** either pointer to buf which now holds the ASCII
  representation of addr or NULL if buf was too small

  **Call shape [`ip4addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20651):**

  ```lm2
  net\lwip\ip4addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **C implementation:** [ip4_addr.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-285)

  Source: [ip4_addr.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_addr.c&lang=en#line-275) · [ip4_addr.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_addr.h&lang=en#line-217) · [LMX adapter: net.lm2:20640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20640)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_af029e02368b0c3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_d07e10ad3700a329"></a>
#### LMX example · `ip4_addr_netmask_valid`

Validate IPv4 mask `255.255.255.255`. All 32 bits are set.

```lm2
SingleAddressMask:
    return: net\lwip\u8_t
    run:
        net\lwip\u32_t: mask := 0xFFFFFFFF
        return: net\lwip\ip4_addr_netmask_valid(mask)
```

The result 1 indicates a valid mask. No address bits are left free, so it selects a single address.

[`ip4_addr_netmask_valid`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d07e10ad3700a329) · [Reference inputs](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2#L67)

**Practical examples**

- [Parse an IPv4 address and validate its netmask](../../docs/core_catalog/bindings/help/control_extra_lwip.md#scenario-more_systems_lwip_ipv4_text)

### IPv6 addresses

This family handles IPv6 addresses, their text form and interface state.

| Arguments | Purpose and use |
| --- | --- |
| `cp`, `addr`, `buf`, `buflen` | Aton reads cp and writes IPv6 to addr. Ntoa reads addr; the _r variant writes text into buf with buflen-byte capacity. |
| `netif`, `ip6addr`, `dest`, `chosen_idx`, `addr_idx`, `addr6`, `state` | Netif selects the interface. Add_ip6_address adds ip6addr and returns its slot through chosen_idx; addr_idx selects a slot for setting addr6 or state. Select_source_address chooses a source address for dest. |
| `from_mac_48bit`, `i0`, `i1`, `i2`, `i3` | From_mac_48bit selects link-local address construction from a 48-bit MAC. I0…i3 supply the four IPv6 words when setting an address in parts. |
| `p`, `proto`, `proto_len`, `chksum_len`, `src` | P holds the message to checksum; src/dest and proto form the IPv6 pseudo-header. Proto_len is the message length and chksum_len the checked portion, in bytes. |

- [`net\ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22887)

  Calculates the checksum with IPv6 pseudo header used by TCP and UDP for a pbuf chain. IPv6 addresses are expected to be in network byte order.

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip6_chksum_pseudo`](../../docs/core_catalog/bindings/net.lm2#L22887):**

  ```lm2
  net\lwip\ip6_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
  ```

  **C implementation:** [inet_chksum.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-343)

  Source: [inet_chksum.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-331) · [inet_chksum.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-88) · [LMX adapter: net.lm2:22872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22872)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e385a4a49b4694fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22947)

  Calculates the checksum with IPv6 pseudo header used by TCP and UDP for a pbuf chain. IPv6 addresses are expected to be in network byte order. Will only compute for a portion of the payload.

  **Result:** checksum (as u16_t) to be saved directly in the protocol header

  **Call shape [`ip6_chksum_pseudo_partial`](../../docs/core_catalog/bindings/net.lm2#L22947):**

  ```lm2
  net\lwip\ip6_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
  ```

  **C implementation:** [inet_chksum.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-491)

  Source: [inet_chksum.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Finet_chksum.c&lang=en#line-477) · [inet_chksum.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Finet_chksum.h&lang=en#line-90) · [LMX adapter: net.lm2:22931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22931)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed5b1a38749aa87e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L21841)

  **Result:** the most suitable source address to use, or NULL if no suitable
  source address is found

  **Call shape [`ip6_select_source_address`](../../docs/core_catalog/bindings/net.lm2#L21841):**

  ```lm2
  net\lwip\ip6_select_source_address(input_netif input_dest)
  ```

  **C implementation:** [ip6.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-283)

  Source: [ip6.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-257) · [ip6.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-61) · [LMX adapter: net.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21833)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_30e35ffc503bc459).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19929)

  Check whether "cp" is a valid ascii representation of an IPv6 address and convert to a binary address. Returns 1 if the address is valid, 0 if not.

  **Result:** 1 if cp could be converted to addr, 0 on failure

  **Call shape [`ip6addr_aton`](../../docs/core_catalog/bindings/net.lm2#L19929):**

  ```lm2
  net\lwip\ip6addr_aton(input_cp input_addr)
  ```

  **C implementation:** [ip6_addr.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-72)

  Source: [ip6_addr.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-62) · [ip6_addr.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=en#line-359) · [LMX adapter: net.lm2:19919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19919)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ac074ebf4a5a8a4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24533)

  returns ptr to static buffer; not reentrant!

  **Result:** pointer to a global static (!) buffer that holds the ASCII
  representation of addr

  **Call shape [`ip6addr_ntoa`](../../docs/core_catalog/bindings/net.lm2#L24533):**

  ```lm2
  net\lwip\ip6addr_ntoa(input_addr)
  ```

  <a id="worked-capi_fbb2e1839d1607d5"></a>
  **LMX example · `ip6addr_ntoa`**

  Save the address returned by `ip6addr_ntoa` and check it before accessing the data.

  ```lm2
  @char: address := net\lwip\ip6addr_ntoa(addr)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Convert numeric IPv6 address into ASCII representation.
  returns ptr to static buffer; not reentrant!

  </details>

  **C implementation:** [ip6_addr.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-218)

  Source: [ip6_addr.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-209) · [ip6_addr.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=en#line-360) · [LMX adapter: net.lm2:24526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24526)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fbb2e1839d1607d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20696)

  Same as ipaddr_ntoa, but reentrant since a user-supplied buffer is used.

  **Result:** either pointer to buf which now holds the ASCII
  representation of addr or NULL if buf was too small

  **Call shape [`ip6addr_ntoa_r`](../../docs/core_catalog/bindings/net.lm2#L20696):**

  ```lm2
  net\lwip\ip6addr_ntoa_r(input_addr input_buf input_buflen)
  ```

  **C implementation:** [ip6_addr.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-234)

  Source: [ip6_addr.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_addr.c&lang=en#line-224) · [ip6_addr.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_addr.h&lang=en#line-362) · [LMX adapter: net.lm2:20685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20685)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_592b33c7fe421852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L21888)

  **Call shape [`netif_add_ip6_address`](../../docs/core_catalog/bindings/net.lm2#L21888):**

  ```lm2
  net\lwip\netif_add_ip6_address(input_netif input_ip6addr input_chosen_idx)
  ```

  **C implementation:** [netif.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1621)

  Source: [netif.c:1610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1610) · [netif.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-542) · [LMX adapter: net.lm2:21879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21879)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_158dcf23e8be74fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:542 (lwip: netif_add_ip6_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-542) · [LMX adapter: net.lm2:21879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21879)

- [`net\netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L22140)

  **Call shape [`netif_create_ip6_linklocal_address`](../../docs/core_catalog/bindings/net.lm2#L22140):**

  ```lm2
  net\lwip\netif_create_ip6_linklocal_address(input_netif input_from_mac_48bit)
  ```

  **C implementation:** [netif.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1553)

  Source: [netif.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1544) · [netif.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-541) · [LMX adapter: net.lm2:22133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22133)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9d7272d93c0cf265).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:541 (lwip: netif_create_ip6_linklocal_address)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-541) · [LMX adapter: net.lm2:22133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22133)

- [`net\netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L21874)

  Checks if a specific local address is present on the netif and returns its index. Depending on its state, it may or may not be assigned to the interface (as per RFC terminology).

  **Result:** >= 0: address found, this is its index
  -1: address not found on this netif

  **Call shape [`netif_get_ip6_addr_match`](../../docs/core_catalog/bindings/net.lm2#L21874):**

  ```lm2
  net\lwip\netif_get_ip6_addr_match(input_netif input_ip6addr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The given address may or may not be zoned (i.e., have a zone index other
  than IP6_NO_ZONE). If the address is zoned, it must have the correct zone
  for the given netif, or no match will be found.

  </details>

  **C implementation:** [netif.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1520)

  Source: [netif.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1505) · [netif.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-540) · [LMX adapter: net.lm2:21864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21864)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7b60527f0073ecca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:540 (lwip: netif_get_ip6_addr_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-540) · [LMX adapter: net.lm2:21864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21864)

- [`net\netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L22084)

  **Call shape [`netif_ip6_addr_set`](../../docs/core_catalog/bindings/net.lm2#L22084):**

  ```lm2
  net\lwip\netif_ip6_addr_set(input_netif input_addr_idx input_addr6)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: call netif_ip6_addr_set_state() to set the address valid/temptative

  </details>

  **C implementation:** [netif.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1370)

  Source: [netif.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1359) · [netif.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-534) · [LMX adapter: net.lm2:22076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22076)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_83bfd2befb82d702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:536 (lwip: netif_ip6_addr_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-536) · [LMX adapter: net.lm2:22076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22076)

- [`net\netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L22101)

  Change an IPv6 address of a network interface (internal version taking 4 * u32_t)

  **Call shape [`netif_ip6_addr_set_parts`](../../docs/core_catalog/bindings/net.lm2#L22101):**

  ```lm2
  net\lwip\netif_ip6_addr_set_parts(input_netif input_addr_idx input_i0 input_i1 input_i2 input_i3)
  ```

  **C implementation:** [netif.c:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1392)

  Source: [netif.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1381) · [netif.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-537) · [LMX adapter: net.lm2:22089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22089)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f165209ce296f021).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:537 (lwip: netif_ip6_addr_set_parts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-537) · [LMX adapter: net.lm2:22089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22089)

- [`net\netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L22128)

  **Call shape [`netif_ip6_addr_set_state`](../../docs/core_catalog/bindings/net.lm2#L22128):**

  ```lm2
  net\lwip\netif_ip6_addr_set_state(input_netif input_addr_idx input_state)
  ```

  **C implementation:** [netif.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1449)

  Source: [netif.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fnetif.c&lang=en#line-1438) · [netif.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-539) · [LMX adapter: net.lm2:22120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22120)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8a800cd23640b783).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: netif.h:539 (lwip: netif_ip6_addr_set_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fnetif.h&lang=en#line-539) · [LMX adapter: net.lm2:22120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22120)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
