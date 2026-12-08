# IP, ICMP and packets

IP, ICMP and packets — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

IP carries individual packets; ICMP reports network errors and control events. A pbuf holds packet contents, possibly as a chain of chunks. Transfers between handlers retain the buffer ownership rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3604) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18800) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8214) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-ip"></a>
## IP, ICMP and packets

### IP packet processing

Input handling, routing and output connect a packet to the appropriate interface.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `inp`, `netif`, `dest`, `src` | P holds the IP packet. Input takes receiving interface inp; output/frag selects netif and destination dest. Src supplies the source address. |
| `ttl`, `tos`, `proto`, `hl`, `tc`, `nexth` | IP-header fields: ttl/hl is the hop limit, tos/tc the traffic class, and proto/nexth the next protocol. |
| `ip_options`, `optlen`, `netif_hint`, `value` | Ip_options holds optlen bytes of IPv4 options. Netif_hint supplies a routing hint. Value sets the IPv6 Router Alert value. |
| `allocator`, `ip_type`, `type` | Allocator supplies ALTCP layer creation; ip_type/type selects IPv4, IPv6, or both families. |

- [`net\altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L20186)

  **Result:** a new altcp_pcb or NULL on error

  **Call shape [`altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L20186):**

  ```lm2
  net\lwip\altcp_new_ip_type(input_allocator input_ip_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [altcp.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-189)

  Source: [altcp.c:179](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp.c#L179) · [altcp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_96829722bed9bbcf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: altcp_new_ip_type](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L94)

- [`net\altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25620)

  **Call shape [`altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25620):**

  ```lm2
  net\lwip\altcp_tcp_new_ip_type(input_ip_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [altcp_tcp.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-195)

  Source: [altcp_tcp.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_49cb346d6be17ac1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24734)

  Print an IP header by using LWIP_DEBUGF

  **Call shape [`ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24734):**

  ```lm2
  net\lwip\ip4_debug_print(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1137)

  Source: [ip4.c:1133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1133) · [ip4.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db738985f2d4f373).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22277)

  Fragment an IP datagram if too large for the netif.

  **Result:** ERR_OK if sent successfully, err_t otherwise

  **Call shape [`ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22277):**

  ```lm2
  net\lwip\ip4_frag(input_p input_netif input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_frag.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-742)

  Source: [ip4_frag.c:729](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L729) · [ip4_frag.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e46bbe349bd69fea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_input`](../../docs/core_catalog/bindings/net.lm2#L22154)

  This function is called by the network interface device driver when an IP packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip_forward). The IP checksum is always checked.

  **Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
  processed, but currently always returns ERR_OK)

  **Call shape [`ip4_input`](../../docs/core_catalog/bindings/net.lm2#L22154):**

  ```lm2
  net\lwip\ip4_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-460)

  Source: [ip4.c:445](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L445) · [ip4.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_be0731e205be0833).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21995)

  Simple interface to ip_output_if. It finds the outgoing network interface and calls upon ip_output_if to do the actual work.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21995):**

  ```lm2
  net\lwip\ip4_output(input_p input_src input_dest input_ttl input_tos input_proto)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1072)

  Source: [ip4.c:1054](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1054) · [ip4.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c38e663f33522f55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21970)

  Like ip_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip_output_if.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21970):**

  ```lm2
  net\lwip\ip4_output_hinted(input_p input_src input_dest input_ttl input_tos input_proto input_netif_hint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1109)

  Source: [ip4.c:1090](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1090) · [ip4.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_317a2ab6699536d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21890)

  Sends an IP packet on a network interface. This function constructs the IP header and calculates the IP header checksum. If the source IP address is NULL, the IP address of the outgoing network interface is filled in as source address. If the destination IP address is LWIP_IP_HDRINCL, p is assumed to already include an IP header and p->payload points to it instead of the data.

  **Result:** ERR_OK if the packet was sent OK
  ERR_BUF if p doesn't have enough space for IP/LINK headers
  returns errors returned by netif->output

  **Call shape [`ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21890):**

  ```lm2
  net\lwip\ip4_output_if(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-821)

  Source: [ip4.c:795](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L795) · [ip4.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8551d02f3f812191).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21929)

  Same as ip_output_if() but with the possibility to include IP options:

  **Call shape [`ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21929):**

  ```lm2
  net\lwip\ip4_output_if_opt(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-836)

  Source: [ip4.c:829](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L829) · [ip4.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d266a91bb1b358f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21943)

  Same as ip_output_if_opt() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21943):**

  ```lm2
  net\lwip\ip4_output_if_opt_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-874)

  Source: [ip4.c:869](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L869) · [ip4.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_000111d1f01c4315).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21902)

  Same as ip_output_if() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21902):**

  ```lm2
  net\lwip\ip4_output_if_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-861)

  Source: [ip4.c:856](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L856) · [ip4.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_390703fed9889b96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24679)

  Reassembles incoming IP fragments into an IP datagram.

  **Result:** NULL if reassembly is incomplete, ? otherwise

  **Call shape [`ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24679):**

  ```lm2
  net\lwip\ip4_reass(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip4_frag.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-505)

  Source: [ip4_frag.c:498](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L498) · [ip4_frag.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_469e5363547d7fd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24740)

  Print an IPv6 header by using LWIP_DEBUGF

  **Call shape [`ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24740):**

  ```lm2
  net\lwip\ip6_debug_print(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1454)

  Source: [ip6.c:1450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1450) · [ip6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_aba3b774e28f0bb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22293)

  Fragment an IPv6 datagram if too large for the netif or path MTU.

  **Result:** ERR_OK if sent successfully, err_t otherwise

  **Call shape [`ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22293):**

  ```lm2
  net\lwip\ip6_frag(input_p input_netif input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6_frag.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-736)

  Source: [ip6_frag.c:723](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L723) · [ip6_frag.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8cd9e199051e4723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_input`](../../docs/core_catalog/bindings/net.lm2#L22165)

  This function is called by the network interface device driver when an IPv6 packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip6_forward).

  **Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
  processed, but currently always returns ERR_OK)

  **Call shape [`ip6_input`](../../docs/core_catalog/bindings/net.lm2#L22165):**

  ```lm2
  net\lwip\ip6_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-509)

  Source: [ip6.c:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L494) · [ip6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fd1ca293dde9fbe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22590)

  Add a hop-by-hop options header with a router alert option and padding.

  **Result:** ERR_OK if hop-by-hop header was added, ERR_* otherwise

  **Call shape [`ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22590):**

  ```lm2
  net\lwip\ip6_options_add_hbh_ra(input_p input_nexth input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1406)

  Source: [ip6.c:1395](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1395) · [ip6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c92bbe67cd0c77ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output`](../../docs/core_catalog/bindings/net.lm2#L22090)

  Simple interface to ip6_output_if. It finds the outgoing network interface and calls upon ip6_output_if to do the actual work.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip6_output`](../../docs/core_catalog/bindings/net.lm2#L22090):**

  ```lm2
  net\lwip\ip6_output(input_p input_src input_dest input_hl input_tc input_nexth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1292)

  Source: [ip6.c:1273](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1273) · [ip6.h:63](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0593b55f40901873).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L22022)

  Like ip6_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip6_output_if.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L22022):**

  ```lm2
  net\lwip\ip6_output_hinted(input_p input_src input_dest input_hl input_tc input_nexth input_netif_hint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1351)

  Source: [ip6.c:1331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1331) · [ip6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d457ca01e73ccf10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L22053)

  Sends an IPv6 packet on a network interface. This function constructs the IPv6 header. If the source IPv6 address is NULL, the IPv6 "ANY" address is used as source (usually during network startup). If the source IPv6 address it IP6_ADDR_ANY, the most appropriate IPv6 address of the outgoing network interface is filled in as source address. If the destination IPv6 address is LWIP_IP_HDRINCL, p is assumed to already include an IPv6 header and p->payload points to it instead of the data.

  **Result:** ERR_OK if the packet was sent OK
  ERR_BUF if p doesn't have enough space for IPv6/LINK headers
  returns errors returned by netif->output_ip6

  **Call shape [`ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L22053):**

  ```lm2
  net\lwip\ip6_output_if(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1150)

  Source: [ip6.c:1123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1123) · [ip6.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c9e7fb201a0de14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L22065)

  Same as ip6_output_if() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L22065):**

  ```lm2
  net\lwip\ip6_output_if_src(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1174)

  Source: [ip6.c:1169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1169) · [ip6.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_82120e17a4ac46d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24686)

  Reassembles incoming IPv6 fragments into an IPv6 datagram.

  **Result:** NULL if reassembly is incomplete, pbuf pointing to
  IPv6 Header if reassembly is complete

  **Call shape [`ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24686):**

  ```lm2
  net\lwip\ip6_reass(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip6_frag.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-274)

  Source: [ip6_frag.c:266](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L266) · [ip6_frag.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9cff27c3aeb9afe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23832)

  **Call shape [`ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23832):**

  ```lm2
  net\lwip\ip6_reass_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ip6_frag.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-113)

  Source: [ip6_frag.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3fe6644bf6f03c60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_input`](../../docs/core_catalog/bindings/net.lm2#L22171)

  **Call shape [`ip_input`](../../docs/core_catalog/bindings/net.lm2#L22171):**

  ```lm2
  net\lwip\ip_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ip.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-154)

  Source: [ip.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_45f60131d2b8f63d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23837)

  **Call shape [`ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23837):**

  ```lm2
  net\lwip\ip_reass_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ip4_frag.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e72cdd4c95e04778).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23843)

  Reassembly timer base function for both NO_SYS == 0 and 1 (!).

  **Call shape [`ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23843):**

  ```lm2
  net\lwip\ip_reass_tmr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ip4_frag.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-128)

  Source: [ip4_frag.c:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L121) · [ip4_frag.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_08cd8ecac67f1ac8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25652)

  **Call shape [`raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25652):**

  ```lm2
  net\lwip\raw_new_ip_type(input_type input_proto)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [raw.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-636)

  Source: [raw.c:620](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L620) · [raw.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c8802426da16a2ec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25663)

  **Result:** a new tcp_pcb that initially is in state CLOSED

  **Call shape [`tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25663):**

  ```lm2
  net\lwip\tcp_new_ip_type(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tcp.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1971)

  Source: [tcp.c:1958](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1958) · [tcp.h:412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9536ed613bcc31d2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25674)

  **Result:** The UDP PCB which was created. NULL if the PCB data structure
  could not be allocated.

  **Call shape [`udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25674):**

  ```lm2
  net\lwip\udp_new_ip_type(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1265)

  Source: [udp.c:1249](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1249) · [udp.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f7d722e3de73a1e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### Packet buffers

A buffer can contain one block or a chain of chunks; operations manage lengths, headers and ownership.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `packet`, `buf`, `p_to`, `p_from`, `head`, `tail`, `in`, `rest` | P/packet/buf is the packet being processed; copy reads p_from and writes p_to. Head/tail are chains to join; split_64k returns the remainder through rest. |
| `client`, `server`, `client_index`, `conn`, `new_buf`, `was_sent_reliably` | Client/server and client_index select a Cute Net queue. Pop_packet returns packet, size, and was_sent_reliably. Netconn recv returns a received chain through new_buf. |
| `data`, `payload`, `payload_mem`, `dataptr`, `buffer`, `s2`, `mem`, `substr` | Create/reference reads or references input data. Take/fill_chksum copies dataptr into a pbuf; copy_partial writes dataptr. Get_contiguous uses buffer when the span is not contiguous. S2/mem/substr is a search/comparison pattern; put_at writes byte data. |
| `size`, `dataLength`, `length`, `payload_mem_len`, `len`, `offset`, `copy_len`, `start_offset`, `bufsize`, `n`, `mem_len`, `in_offset`, `out_offset` | Sizes and offsets are byte counts. Pop_packet returns its byte length in size. Skip takes chain offset in_offset and returns out_offset within the located pbuf. |
| `l`, `layer`, `type`, `flags`, `apiflags`, `mtu` | L/layer reserves protocol-header space; type/flags selects packet storage. Apiflags controls netconn recv; mtu is the allowed IP-packet size for ICMPv6 Too Big. |
| `chksum` | Fill_chksum updates the supplied checksum while copying. |

- [`net\cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3885)

  **Call shape [`cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3885):**

  ```lm2
  net\cute_net\cn_client_free_packet(input_client input_packet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9030)

  Source: [cute_net.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_86b66e8032b77b4d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4179)

  **Call shape [`cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4179):**

  ```lm2
  net\cute_net\cn_client_get_packet_loss_estimate(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9074)

  Source: [cute_net.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_35b2ed3e009c996c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3903)

  Returns a packet from the server if one is available. You must free this packet when you're done by calling `cn_client_free_packet`.

  **Call shape [`cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3903):**

  ```lm2
  net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9015)

  Source: [cute_net.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L365) · [cute_net.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_15e1535b21b03be7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4068)

  **Call shape [`cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4068):**

  ```lm2
  net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9276)

  Source: [cute_net.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_a3b96de2a6b48baf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4025)

  **Call shape [`cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4025):**

  ```lm2
  net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9316)

  Source: [cute_net.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_bd9073eaade9ba85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8746)

  Creates a packet that may be sent to a peer.

  **Result:** the packet on success, NULL on failure

  **Call shape [`enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8746):**

  ```lm2
  net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [packet.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-20)

  Source: [packet.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L13) · [enet.h:562](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_fb15a872bee1a47c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_packet_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)

- [`net\enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9308)

  Destroys the packet and deallocates its data.

  **Call shape [`enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9308):**

  ```lm2
  net\enet\enet_packet_destroy(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [packet.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-57)

  Source: [packet.c:53](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L53) · [enet.h:563](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_bc4f91bd7cb1a65d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_packet_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)

- [`net\enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8888)

  Attempts to resize the data in the packet to length specified in the dataLength parameter

  **Result:** 0 on success, < 0 on failure

  **Call shape [`enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8888):**

  ```lm2
  net\enet\enet_packet_resize(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [packet.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-77)

  Source: [packet.c:70](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L70) · [enet.h:564](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f5b2ccadcaf39144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_packet_resize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)

- [`net\icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22446)

  Send an icmpv6 'packet too big' packet.

  **Call shape [`icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22446):**

  ```lm2
  net\lwip\icmp6_packet_too_big(input_p input_mtu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp6.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-236)

  Source: [icmp6.c:225](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L225) · [icmp6.h:58](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6acc2670d11c5589).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20984)

  **Call shape [`netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20984):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf(input_conn input_new_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f6ff7b02de6fbe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20998)

  **Call shape [`netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20998):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:338](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_45187cd402e08852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20062)

  Initializes the pbuf module. This call is empty for now, but may not be in future.

  **Result:** the allocated pbuf. If multiple pbufs where allocated, this
  is the first pbuf of a pbuf chain.

  **Call shape [`pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L20062):**

  ```lm2
  net\lwip\pbuf_alloc(input_l input_length input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-226)

  Source: [pbuf.c:193](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L193) · [pbuf.h:272](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d27c9a6134b27af4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_alloc](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L275)

- [`net\pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L20153)

  **Result:** the allocated pbuf.

  **Call shape [`pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L20153):**

  ```lm2
  net\lwip\pbuf_alloc_reference(input_payload input_length input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-329)

  Source: [pbuf.c:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L304) · [pbuf.h:276](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f608665e3e9667c2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_alloc_reference](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L276)

- [`net\pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L20086)

  **Call shape [`pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L20086):**

  ```lm2
  net\lwip\pbuf_alloced_custom(input_l input_length input_type input_p input_payload_mem input_payload_mem_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-365)

  Source: [pbuf.c:347](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L347) · [pbuf.h:278](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_57e08556a47fae8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_alloced_custom](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L278)

- [`net\pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24662)

  **Call shape [`pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24662):**

  ```lm2
  net\lwip\pbuf_cat(input_head input_tail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-857)

  Source: [pbuf.h:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9a0600b62305ce72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_cat](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L295)

- [`net\pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24668)

  **Call shape [`pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24668):**

  ```lm2
  net\lwip\pbuf_chain(input_head input_tail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-900)

  Source: [pbuf.c:882](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L882) · [pbuf.h:296](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c6538354f7bb674f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_chain](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L296)

- [`net\pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24212)

  Count number of pbufs in a chain

  **Result:** the number of pbufs in a chain

  **Call shape [`pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24212):**

  ```lm2
  net\lwip\pbuf_clen(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-813)

  Source: [pbuf.c:806](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L806) · [pbuf.h:294](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5e9b6def63c2017b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_clen](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L294)

- [`net\pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L20038)

  **Result:** a new pbuf or NULL if allocation fails

  **Call shape [`pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L20038):**

  ```lm2
  net\lwip\pbuf_clone(input_l input_type input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1346)

  Source: [pbuf.c:1333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1333) · [pbuf.h:306](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f5eb6af44d0edd77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_clone](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L306)

- [`net\pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21860)

  **Result:** a new, single pbuf (p->next is NULL)
  or the old pbuf if allocation fails

  **Call shape [`pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21860):**

  ```lm2
  net\lwip\pbuf_coalesce(input_p input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1318)

  Source: [pbuf.c:1304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1304) · [pbuf.h:305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2a5185e81d1af10d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_coalesce](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L305)

- [`net\pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L22104)

  **Result:** ERR_OK if pbuf was copied
  ERR_ARG if one of the pbufs is NULL or p_to is not big
  enough to hold p_from
  ERR_VAL if any of the pbufs are part of a queue

  **Call shape [`pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L22104):**

  ```lm2
  net\lwip\pbuf_copy(input_p_to input_p_from)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-962)

  Source: [pbuf.c:947](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L947) · [pbuf.h:298](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5a8e5eaaa2b90886).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_copy](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L298)

- [`net\pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20376)

  **Result:** the number of bytes copied, or 0 on failure

  **Call shape [`pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20376):**

  ```lm2
  net\lwip\pbuf_copy_partial(input_p input_dataptr input_len input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1061)

  Source: [pbuf.c:1048](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1048) · [pbuf.h:300](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc3d521819fc1b48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_copy_partial](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L300)

- [`net\pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L22122)

  **Result:** ERR_OK if copy_len bytes were copied
  ERR_ARG if one of the pbufs is NULL or p_from is shorter than copy_len
  or p_to is not big enough to hold copy_len at offset
  ERR_VAL if any of the pbufs are part of a queue

  **Call shape [`pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L22122):**

  ```lm2
  net\lwip\pbuf_copy_partial_pbuf(input_p_to input_p_from input_copy_len input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-989)

  Source: [pbuf.c:971](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L971) · [pbuf.h:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_853cd65c1eacffcb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_copy_partial_pbuf](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L299)

- [`net\pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24693)

  Dechains the first pbuf from its succeeding pbufs in the chain.

  **Result:** remainder of the pbuf chain, or NULL if it was de-allocated.

  **Call shape [`pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24693):**

  ```lm2
  net\lwip\pbuf_dechain(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-917)

  Source: [pbuf.c:908](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L908) · [pbuf.h:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_38cb854d2ed0a991).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_dechain](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L297)

- [`net\pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22405)

  Copies data into a single pbuf (*not* into a pbuf queue!) and updates the checksum while copying

  **Result:** ERR_OK if successful, another error if the data does not fit
  within the (first) pbuf (no pbuf queues!)

  **Call shape [`pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22405):**

  ```lm2
  net\lwip\pbuf_fill_chksum(input_p input_start_offset input_dataptr input_len input_chksum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1374)

  Source: [pbuf.c:1361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1361) · [pbuf.h:308](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_175eba5d46b20ad3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_fill_chksum](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L308)

- [`net\pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24725)

  examples:

  **Result:** the number of pbufs that were de-allocated
  from the head of the chain.

  **Call shape [`pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24725):**

  ```lm2
  net\lwip\pbuf_free(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-729)

  Source: [pbuf.c:695](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L695) · [pbuf.h:293](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79485116dcb034a4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_free](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L293)

- [`net\pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24703)

  free pbufs or heap memory from another context without blocking

  **Call shape [`pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24703):**

  ```lm2
  net\lwip\pbuf_free_callback(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [tcpip.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L95) · [tcpip.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4b79651837d41363).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23918)

  Attempt to reclaim some memory from queued out-of-sequence TCP segments if we run out of pool pbufs. It's better to give priority to new packets if we're running out.

  **Call shape [`pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23918):**

  ```lm2
  net\lwip\pbuf_free_ooseq()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [pbuf.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-128)

  Source: [pbuf.c:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L116) · [pbuf.h:259](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_74e0b0da2544998e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_free_ooseq](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L259)

- [`net\pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20401)

  **Result:** byte at an offset into p OR ZERO IF 'offset' >= p->tot_len

  **Call shape [`pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20401):**

  ```lm2
  net\lwip\pbuf_get_at(input_p input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1411)

  Source: [pbuf.c:1401](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1401) · [pbuf.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f63d56856f0c5228).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_get_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L315)

- [`net\pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20358)

  **Result:** - pointer into pbuf payload if that is already contiguous (no copy needed)
  - pointer to 'buffer' if data was not contiguous and had to be copied
  - NULL on error

  **Call shape [`pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20358):**

  ```lm2
  net\lwip\pbuf_get_contiguous(input_p input_buffer input_bufsize input_len input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1111)

  Source: [pbuf.c:1093](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1093) · [pbuf.h:301](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7e6686b96054e8a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_get_contiguous](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L301)

- [`net\pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20418)

  **Result:** zero if equal, nonzero otherwise
  (0xffff if p is too short, diffoffset+1 otherwise)

  **Call shape [`pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20418):**

  ```lm2
  net\lwip\pbuf_memcmp(input_p input_offset input_s2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1474)

  Source: [pbuf.c:1462](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1462) · [pbuf.h:318](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1b399559c72437f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_memcmp](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L318)

- [`net\pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20336)

  **Result:** 0xFFFF if substr was not found in p or the index where it was found

  **Call shape [`pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20336):**

  ```lm2
  net\lwip\pbuf_memfind(input_p input_mem input_mem_len input_start_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1516)

  Source: [pbuf.c:1503](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1503) · [pbuf.h:319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8966f2ef2ab887fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_memfind](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L319)

- [`net\pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22433)

  **Call shape [`pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22433):**

  ```lm2
  net\lwip\pbuf_put_at(input_p input_offset input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1451)

  Source: [pbuf.c:1441](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1441) · [pbuf.h:317](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_25cc017e790a1539).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_put_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L317)

- [`net\pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22371)

  **Call shape [`pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22371):**

  ```lm2
  net\lwip\pbuf_realloc(input_p input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-404)

  Source: [pbuf.c:387](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L387) · [pbuf.h:282](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_302077756eac27ea).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_realloc](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L282)

- [`net\pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24745)

  **Call shape [`pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24745):**

  ```lm2
  net\lwip\pbuf_ref(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-833)

  Source: [pbuf.c:825](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L825) · [pbuf.h:292](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_478c20fa9a67a479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_ref](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L292)

- [`net\pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22420)

  **Result:** the pbuf in the queue where the offset is or NULL when the offset is too high

  **Call shape [`pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22420):**

  ```lm2
  net\lwip\pbuf_skip(input_in input_in_offset input_out_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1218)

  Source: [pbuf.c:1208](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1208) · [pbuf.h:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79a5301de8ad5e33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_skip](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L304)

- [`net\pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L22137)

  This method modifies a 'pbuf chain', so that its total length is smaller than 64K. The remainder of the original pbuf chain is stored in *rest. This function never creates new pbufs, but splits an existing chain in two parts. The tot_len of the modified packet queue will likely be smaller than 64K. 'packet queues' are not supported by this function.

  **Call shape [`pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L22137):**

  ```lm2
  net\lwip\pbuf_split_64k(input_p input_rest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1153)

  Source: [pbuf.c:1141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1141) · [pbuf.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6b24b62f7330f10c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_split_64k](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L312)

- [`net\pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20318)

  Find occurrence of substr with length substr_len in pbuf p, start at offset start_offset WARNING: in contrast to strstr(), this one does not stop at the first \0 in the pbuf/source string!

  **Result:** 0xFFFF if substr was not found in p or the index where it was found

  **Call shape [`pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20318):**

  ```lm2
  net\lwip\pbuf_strstr(input_p input_substr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1543)

  Source: [pbuf.c:1531](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1531) · [pbuf.h:320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7f93c6095a920279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_strstr](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L320)

- [`net\pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21745)

  **Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

  **Call shape [`pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21745):**

  ```lm2
  net\lwip\pbuf_take(input_buf input_dataptr input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1236)

  Source: [pbuf.c:1224](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1224) · [pbuf.h:302](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_050ea0600c0429ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_take](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L302)

- [`net\pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21762)

  **Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

  **Call shape [`pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21762):**

  ```lm2
  net\lwip\pbuf_take_at(input_buf input_dataptr input_len input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1280)

  Source: [pbuf.c:1268](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1268) · [pbuf.h:303](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a1c04e49e5046863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_take_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L303)

- [`net\pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20389)

  **Result:** byte at an offset into p [0..0xFF] OR negative if 'offset' >= p->tot_len

  **Call shape [`pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20389):**

  ```lm2
  net\lwip\pbuf_try_get_at(input_p input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1429)

  Source: [pbuf.c:1420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1420) · [pbuf.h:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a245512420a255a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_try_get_at](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L316)

### ICMP control messages

ICMP handles control replies and reports problems delivering IP packets.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P holds the original packet; inp is its receiving interface. C/t selects the ICMP response reason. Pointer identifies the offending field within the packet for Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp compares two strings case-insensitively; strnicmp limits comparison to the first len characters. |

- [`net\icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21775)

  Send an icmpv6 'destination unreachable' packet.

  **Call shape [`icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21775):**

  ```lm2
  net\lwip\icmp6_dest_unreach(input_p input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp6.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-220)

  Source: [icmp6.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L209) · [icmp6.h:57](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e0f7e133891d07de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22194)

  Process an input ICMPv6 message. Called by ip6_input.

  **Call shape [`icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22194):**

  ```lm2
  net\lwip\icmp6_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp6.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-83)

  Source: [icmp6.c:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L73) · [icmp6.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1dbae10803df6da4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21790)

  Send an icmpv6 'parameter problem' packet.

  **Call shape [`icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21790):**

  ```lm2
  net\lwip\icmp6_param_problem(input_p input_c input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp6.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-292)

  Source: [icmp6.c:279](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L279) · [icmp6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_96278acbbd4cf6d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21803)

  Send an icmpv6 'time exceeded' packet.

  **Call shape [`icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21803):**

  ```lm2
  net\lwip\icmp6_time_exceeded(input_p input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp6.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-252)

  Source: [icmp6.c:241](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L241) · [icmp6.h:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4cae3309a27a2b12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21834)

  Send an icmp 'destination unreachable' packet, called from ip_input() if the transport layer protocol is unknown and from udp_input() if the local port is not bound.

  **Call shape [`icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21834):**

  ```lm2
  net\lwip\icmp_dest_unreach(input_p input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-309)

  Source: [icmp.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L299) · [icmp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_69f73d57ce8bb236).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22201)

  Processes ICMP input packets, called from ip_input().

  **Call shape [`icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22201):**

  ```lm2
  net\lwip\icmp_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-80)

  Source: [icmp.c:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L70) · [icmp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c30869c7733ea0ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21847)

  Send a 'time exceeded' packet, called from ip_forward() if TTL is 0.

  **Call shape [`icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21847):**

  ```lm2
  net\lwip\icmp_time_exceeded(input_p input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [icmp.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-324)

  Source: [icmp.c:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L316) · [icmp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_266640a1ab188ae2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18941)

  This can be #defined to stricmp() or strcasecmp() depending on your platform

  **Call shape [`lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18941):**

  ```lm2
  net\lwip\lwip_stricmp(input_str1 input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [def.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-151)

  Source: [def.h:140](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L140) · [def.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_94ca03ca4947524c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19436)

  This can be #defined to strnicmp() or strncasecmp() depending on your platform

  **Call shape [`lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19436):**

  ```lm2
  net\lwip\lwip_strnicmp(input_str1 input_str2 input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [def.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-186)

  Source: [def.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L136) · [def.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_77649a155705ca9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
