# IP, ICMP and packets

IP, ICMP and packets — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

IP carries individual packets; ICMP reports network errors and control events. A pbuf holds packet contents, possibly as a chain of chunks. Transfers between handlers retain the buffer ownership rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3662) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18701) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_enet.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8240) | Reliable packet delivery over UDP and connection management. |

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

- [`net\altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L19969)

  **Result:** a new altcp_pcb or NULL on error

  **Call shape [`altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L19969):**

  ```lm2
  net\lwip\altcp_new_ip_type(input_allocator input_ip_type)
  ```

  **C implementation:** [altcp.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-189)

  Source: [altcp.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-179) · [altcp.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-94) · [LMX adapter: net.lm2:19961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19961)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_96829722bed9bbcf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:94 (lwip: altcp_new_ip_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-94) · [LMX adapter: net.lm2:19961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19961)

- [`net\altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25463)

  **Call shape [`altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25463):**

  ```lm2
  net\lwip\altcp_tcp_new_ip_type(input_ip_type)
  ```

  **C implementation:** [altcp_tcp.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-195)

  Source: [altcp_tcp.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=en#line-56) · [LMX adapter: net.lm2:25458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25458)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_49cb346d6be17ac1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24554)

  Print an IP header by using LWIP_DEBUGF

  **Call shape [`ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24554):**

  ```lm2
  net\lwip\ip4_debug_print(input_p)
  ```

  **C implementation:** [ip4.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1137)

  Source: [ip4.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1133) · [ip4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-98) · [LMX adapter: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24549)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db738985f2d4f373).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22083)

  Fragment an IP datagram if too large for the netif.

  **Result:** ERR_OK if sent successfully, err_t otherwise

  **Call shape [`ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L22083):**

  ```lm2
  net\lwip\ip4_frag(input_p input_netif input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Chop the datagram in MTU sized chunks and send them in order
  by pointing PBUF_REFs into p.

  </details>

  **C implementation:** [ip4_frag.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-742)

  Source: [ip4_frag.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-729) · [ip4_frag.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-91) · [LMX adapter: net.lm2:22072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22072)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e46bbe349bd69fea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_input`](../../docs/core_catalog/bindings/net.lm2#L21960)

  This function is called by the network interface device driver when an IP packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip_forward). The IP checksum is always checked.

  **Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
  processed, but currently always returns ERR_OK)

  **Call shape [`ip4_input`](../../docs/core_catalog/bindings/net.lm2#L21960):**

  ```lm2
  net\lwip\ip4_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finally, the packet is sent to the upper layer protocol input function.

  </details>

  **C implementation:** [ip4.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-460)

  Source: [ip4.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-445) · [ip4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-71) · [LMX adapter: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21948)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_be0731e205be0833).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21801)

  Simple interface to ip_output_if. It finds the outgoing network interface and calls upon ip_output_if to do the actual work.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21801):**

  ```lm2
  net\lwip\ip4_output(input_p input_src input_dest input_ttl input_tos input_proto)
  ```

  **C implementation:** [ip4.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1072)

  Source: [ip4.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1054) · [ip4.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-72) · [LMX adapter: net.lm2:21781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21781)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c38e663f33522f55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21776)

  Like ip_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip_output_if.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21776):**

  ```lm2
  net\lwip\ip4_output_hinted(input_p input_src input_dest input_ttl input_tos input_proto input_netif_hint)
  ```

  **C implementation:** [ip4.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1109)

  Source: [ip4.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1090) · [ip4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-79) · [LMX adapter: net.lm2:21754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21754)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_317a2ab6699536d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21696)

  Sends an IP packet on a network interface. This function constructs the IP header and calculates the IP header checksum. If the source IP address is NULL, the IP address of the outgoing network interface is filled in as source address. If the destination IP address is LWIP_IP_HDRINCL, p is assumed to already include an IP header and p->payload points to it instead of the data.

  **Result:** ERR_OK if the packet was sent OK
  ERR_BUF if p doesn't have enough space for IP/LINK headers
  returns errors returned by netif->output

  **Call shape [`ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21696):**

  ```lm2
  net\lwip\ip4_output_if(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: ip_id: RFC791 "some host may be able to simply use
  unique identifiers independent of destination"

  </details>

  **C implementation:** [ip4.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-821)

  Source: [ip4.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-795) · [ip4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-74) · [LMX adapter: net.lm2:21671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21671)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8551d02f3f812191).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21735)

  Same as ip_output_if() but with the possibility to include IP options:

  **Call shape [`ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21735):**

  ```lm2
  net\lwip\ip4_output_if_opt(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  @ param ip_options pointer to the IP options, copied into the IP header
  @ param optlen length of ip_options

  </details>

  **C implementation:** [ip4.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-836)

  Source: [ip4.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-829) · [ip4.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-83) · [LMX adapter: net.lm2:21713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21713)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d266a91bb1b358f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21749)

  Same as ip_output_if_opt() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21749):**

  ```lm2
  net\lwip\ip4_output_if_opt_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  **C implementation:** [ip4.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-874)

  Source: [ip4.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-869) · [ip4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-86) · [LMX adapter: net.lm2:21713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21713)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_000111d1f01c4315).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21708)

  Same as ip_output_if() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21708):**

  ```lm2
  net\lwip\ip4_output_if_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  **C implementation:** [ip4.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-861)

  Source: [ip4.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-856) · [ip4.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-76) · [LMX adapter: net.lm2:21671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21671)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_390703fed9889b96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24499)

  Reassembles incoming IP fragments into an IP datagram.

  **Result:** NULL if reassembly is incomplete, ? otherwise

  **Call shape [`ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L24499):**

  ```lm2
  net\lwip\ip4_reass(input_p)
  ```

  <a id="worked-capi_469e5363547d7fd6"></a>
  **LMX example · `ip4_reass`**

  Save the address returned by `ip4_reass` and check it before accessing the data.

  ```lm2
  @net\lwip\struct_pbuf: address := net\lwip\ip4_reass(p)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ip4_frag.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-505)

  Source: [ip4_frag.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-498) · [ip4_frag.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-72) · [LMX adapter: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24492)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_469e5363547d7fd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24560)

  Print an IPv6 header by using LWIP_DEBUGF

  **Call shape [`ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24560):**

  ```lm2
  net\lwip\ip6_debug_print(input_p)
  ```

  **C implementation:** [ip6.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1454)

  Source: [ip6.c:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1450) · [ip6.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-81) · [LMX adapter: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24549)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_aba3b774e28f0bb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22099)

  Fragment an IPv6 datagram if too large for the netif or path MTU.

  **Result:** ERR_OK if sent successfully, err_t otherwise

  **Call shape [`ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L22099):**

  ```lm2
  net\lwip\ip6_frag(input_p input_netif input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Chop the datagram in MTU sized chunks and send them in order
  by pointing PBUF_REFs into p

  </details>

  **C implementation:** [ip6_frag.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-736)

  Source: [ip6_frag.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-723) · [ip6_frag.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=en#line-145) · [LMX adapter: net.lm2:22088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22088)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8cd9e199051e4723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_input`](../../docs/core_catalog/bindings/net.lm2#L21971)

  This function is called by the network interface device driver when an IPv6 packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip6_forward).

  **Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
  processed, but currently always returns ERR_OK)

  **Call shape [`ip6_input`](../../docs/core_catalog/bindings/net.lm2#L21971):**

  ```lm2
  net\lwip\ip6_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finally, the packet is sent to the upper layer protocol input function.

  </details>

  **C implementation:** [ip6.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-509)

  Source: [ip6.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-494) · [ip6.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-62) · [LMX adapter: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21948)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fd1ca293dde9fbe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22397)

  Add a hop-by-hop options header with a router alert option and padding.

  **Result:** ERR_OK if hop-by-hop header was added, ERR_* otherwise

  **Call shape [`ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22397):**

  ```lm2
  net\lwip\ip6_options_add_hbh_ra(input_p input_nexth input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Used by MLD when sending a Multicast listener report/done message.

  </details>

  **C implementation:** [ip6.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1406)

  Source: [ip6.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1395) · [ip6.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-74) · [LMX adapter: net.lm2:22386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22386)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c92bbe67cd0c77ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output`](../../docs/core_catalog/bindings/net.lm2#L21896)

  Simple interface to ip6_output_if. It finds the outgoing network interface and calls upon ip6_output_if to do the actual work.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip6_output`](../../docs/core_catalog/bindings/net.lm2#L21896):**

  ```lm2
  net\lwip\ip6_output(input_p input_src input_dest input_hl input_tc input_nexth)
  ```

  **C implementation:** [ip6.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1292)

  Source: [ip6.c:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1273) · [ip6.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-63) · [LMX adapter: net.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21876)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0593b55f40901873).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21828)

  Like ip6_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip6_output_if.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21828):**

  ```lm2
  net\lwip\ip6_output_hinted(input_p input_src input_dest input_hl input_tc input_nexth input_netif_hint)
  ```

  **C implementation:** [ip6.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1351)

  Source: [ip6.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1331) · [ip6.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-70) · [LMX adapter: net.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21806)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d457ca01e73ccf10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L21859)

  Sends an IPv6 packet on a network interface. This function constructs the IPv6 header. If the source IPv6 address is NULL, the IPv6 "ANY" address is used as source (usually during network startup). If the source IPv6 address it IP6_ADDR_ANY, the most appropriate IPv6 address of the outgoing network interface is filled in as source address. If the destination IPv6 address is LWIP_IP_HDRINCL, p is assumed to already include an IPv6 header and p->payload points to it instead of the data.

  **Result:** ERR_OK if the packet was sent OK
  ERR_BUF if p doesn't have enough space for IPv6/LINK headers
  returns errors returned by netif->output_ip6

  **Call shape [`ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L21859):**

  ```lm2
  net\lwip\ip6_output_if(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  **C implementation:** [ip6.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1150)

  Source: [ip6.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1123) · [ip6.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-65) · [LMX adapter: net.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21833)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c9e7fb201a0de14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21871)

  Same as ip6_output_if() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21871):**

  ```lm2
  net\lwip\ip6_output_if_src(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  **C implementation:** [ip6.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1174)

  Source: [ip6.c:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1169) · [ip6.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-67) · [LMX adapter: net.lm2:21833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21833)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_82120e17a4ac46d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24506)

  Reassembles incoming IPv6 fragments into an IPv6 datagram.

  **Result:** NULL if reassembly is incomplete, pbuf pointing to
  IPv6 Header if reassembly is complete

  **Call shape [`ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L24506):**

  ```lm2
  net\lwip\ip6_reass(input_p)
  ```

  **C implementation:** [ip6_frag.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-274)

  Source: [ip6_frag.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-266) · [ip6_frag.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=en#line-126) · [LMX adapter: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24492)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9cff27c3aeb9afe2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23649)

  **Call shape [`ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23649):**

  ```lm2
  net\lwip\ip6_reass_tmr()
  ```

  **C implementation:** [ip6_frag.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-113)

  Source: [ip6_frag.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=en#line-125) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3fe6644bf6f03c60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_input`](../../docs/core_catalog/bindings/net.lm2#L21977)

  **Call shape [`ip_input`](../../docs/core_catalog/bindings/net.lm2#L21977):**

  ```lm2
  net\lwip\ip_input(input_p input_inp)
  ```

  **C implementation:** [ip.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-154)

  Source: [ip.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip.h&lang=en#line-286) · [LMX adapter: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21948)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_45f60131d2b8f63d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23654)

  **Call shape [`ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23654):**

  ```lm2
  net\lwip\ip_reass_init()
  ```

  Source: [ip4_frag.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-70) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e72cdd4c95e04778).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23660)

  Reassembly timer base function for both NO_SYS == 0 and 1 (!).

  **Call shape [`ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23660):**

  ```lm2
  net\lwip\ip_reass_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should be called every 1000 msec (defined by IP_TMR_INTERVAL).

  </details>

  **C implementation:** [ip4_frag.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-128)

  Source: [ip4_frag.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-121) · [ip4_frag.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-71) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_08cd8ecac67f1ac8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25495)

  **Call shape [`raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25495):**

  ```lm2
  net\lwip\raw_new_ip_type(input_type input_proto)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: raw_remove()

  </details>

  **C implementation:** [raw.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-636)

  Source: [raw.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-620) · [raw.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-105) · [LMX adapter: net.lm2:25487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25487)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c8802426da16a2ec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25506)

  **Result:** a new tcp_pcb that initially is in state CLOSED

  **Call shape [`tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25506):**

  ```lm2
  net\lwip\tcp_new_ip_type(input_type)
  ```

  **C implementation:** [tcp.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1971)

  Source: [tcp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1958) · [tcp.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-412) · [LMX adapter: net.lm2:25499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25499)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9536ed613bcc31d2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25517)

  **Result:** The UDP PCB which was created. NULL if the PCB data structure
  could not be allocated.

  **Call shape [`udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L25517):**

  ```lm2
  net\lwip\udp_new_ip_type(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_remove()

  </details>

  **C implementation:** [udp.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1265)

  Source: [udp.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1249) · [udp.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-120) · [LMX adapter: net.lm2:25510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25510)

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

- [`net\cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3923)

  **Call shape [`cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3923):**

  ```lm2
  net\cute_net\cn_client_free_packet(input_client input_packet)
  ```

  **Implementation in header:** [cute_net.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9030) · [LMX adapter: net.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3916)

  Source: [cute_net.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-370) · [LMX adapter: net.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3916)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_86b66e8032b77b4d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4226)

  **Call shape [`cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4226):**

  ```lm2
  net\cute_net\cn_client_get_packet_loss_estimate(input_client)
  ```

  **Implementation in header:** [cute_net.h:9074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9074) · [LMX adapter: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

  Source: [cute_net.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-416) · [LMX adapter: net.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_35b2ed3e009c996c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3942)

  Returns a packet from the server if one is available. You must free this packet when you're done by calling `cn_client_free_packet`.

  **Call shape [`cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3942):**

  ```lm2
  net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
  ```

  **Implementation in header:** [cute_net.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9015) · [LMX adapter: net.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3928)

  Source: [cute_net.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-365) · [LMX adapter: net.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3928) · [cute_net.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-369) · [LMX adapter: net.lm2:3928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3928)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_15e1535b21b03be7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4111)

  **Call shape [`cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L4111):**

  ```lm2
  net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
  ```

  **Implementation in header:** [cute_net.h:9276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9276) · [LMX adapter: net.lm2:4103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4103)

  Source: [cute_net.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-507) · [LMX adapter: net.lm2:4103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4103)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_a3b96de2a6b48baf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4068)

  **Call shape [`cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4068):**

  ```lm2
  net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
  ```

  **Implementation in header:** [cute_net.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9316) · [LMX adapter: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

  Source: [cute_net.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-558) · [LMX adapter: net.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_bd9073eaade9ba85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8744)

  Creates a packet that may be sent to a peer.

  **Result:** the packet on success, NULL on failure

  **Call shape [`enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8744):**

  ```lm2
  net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [packet.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-20)

  Source: [packet.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-13) · [enet.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-562) · [LMX adapter: net.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8732)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_fb15a872bee1a47c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:562 (enet: enet_packet_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-562) · [LMX adapter: net.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8732)

  <a id="scenario-more_systems_enet_packet_resize"></a>
  **Extend an ENet packet before sending it**

  Create a reliable four-byte packet and expand it to six bytes. The packet owns a copy of its payload; no network connection is needed.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_enet.lm2"

  MoreSystemsEnetPacketResize:
      return: int
      run:
          []uchar: first := [1 2 3 4]
          @net\enet\ENetPacket: packet := net\enet\enet_packet_create(@first[0] 4 EnetNative\ENET_PACKET_FLAG_RELIABLE())
          Standard\assert(packet != 0 && packet\dataLength = 4)
          Standard\assert(net\enet\enet_packet_resize(packet 6) = 0)
          Standard\assert(packet\dataLength = 6 && Standard\memcmp(packet\data @first[0] 4) = 0)
          packet\data[4] := 5
          packet\data[5] := 6
          Standard\assert(packet\data[0] = 1 && packet\data[5] = 6)
          Standard\assert(packet\flags & EnetNative\ENET_PACKET_FLAG_RELIABLE())
          net\enet\enet_packet_destroy(packet)
          Standard\puts("ENet packet: 6 bytes, reliable flag preserved")
          return: 0
  ```

  The first four bytes survive resizing and the application fills the final two. Check the length and contents, then destroy the packet.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.lm3&lang=en&ref=main#line-1)

- [`net\enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9320)

  Destroys the packet and deallocates its data.

  **Call shape [`enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9320):**

  ```lm2
  net\enet\enet_packet_destroy(input_arg1)
  ```

  **C implementation:** [packet.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-57)

  Source: [packet.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-53) · [enet.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-563) · [LMX adapter: net.lm2:9315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9315)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_bc4f91bd7cb1a65d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:563 (enet: enet_packet_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-563) · [LMX adapter: net.lm2:9315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9315)

- [`net\enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8886)

  Attempts to resize the data in the packet to length specified in the dataLength parameter

  **Result:** 0 on success, < 0 on failure

  **Call shape [`enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8886):**

  ```lm2
  net\enet\enet_packet_resize(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f5b2ccadcaf39144"></a>
  **LMX example · `enet_packet_resize`**

  Check whether `enet_packet_resize` succeeded.

  ```lm2
  int: status := net\enet\enet_packet_resize(inputENetPacket1 inputSizeT2)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [packet.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-77)

  Source: [packet.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-70) · [enet.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-564) · [LMX adapter: net.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8877)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f5b2ccadcaf39144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:564 (enet: enet_packet_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-564) · [LMX adapter: net.lm2:8877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8877)

- [`net\icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22253)

  Send an icmpv6 'packet too big' packet.

  **Call shape [`icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L22253):**

  ```lm2
  net\lwip\icmp6_packet_too_big(input_p input_mtu)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost.

  </details>

  **C implementation:** [icmp6.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-236)

  Source: [icmp6.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-225) · [icmp6.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-58) · [LMX adapter: net.lm2:22245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22245)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6acc2670d11c5589).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20781)

  **Call shape [`netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20781):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf(input_conn input_new_buf)
  ```

  Source: [api.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-337) · [LMX adapter: net.lm2:20774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20774)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f6ff7b02de6fbe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20796)

  **Call shape [`netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20796):**

  ```lm2
  net\lwip\netconn_recv_tcp_pbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Source: [api.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-338) · [LMX adapter: net.lm2:20786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20786)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_45187cd402e08852).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L19845)

  Initializes the pbuf module. This call is empty for now, but may not be in future.

  **Result:** the allocated pbuf. If multiple pbufs where allocated, this
  is the first pbuf of a pbuf chain.

  **Call shape [`pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L19845):**

  ```lm2
  net\lwip\pbuf_alloc(input_l input_length input_type)
  ```

  **C implementation:** [pbuf.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-226)

  Source: [pbuf.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-193) · [pbuf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-272) · [LMX adapter: net.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19826)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d27c9a6134b27af4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:275 (lwip: pbuf_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-275) · [LMX adapter: net.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19826)

- [`net\pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L19936)

  **Result:** the allocated pbuf.

  **Call shape [`pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L19936):**

  ```lm2
  net\lwip\pbuf_alloc_reference(input_payload input_length input_type)
  ```

  **C implementation:** [pbuf.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-329)

  Source: [pbuf.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-304) · [pbuf.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-276) · [LMX adapter: net.lm2:19922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19922)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f608665e3e9667c2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:276 (lwip: pbuf_alloc_reference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-276) · [LMX adapter: net.lm2:19922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19922)

- [`net\pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L19869)

  **Call shape [`pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L19869):**

  ```lm2
  net\lwip\pbuf_alloced_custom(input_l input_length input_type input_p input_payload_mem input_payload_mem_len)
  ```

  **C implementation:** [pbuf.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-365)

  Source: [pbuf.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-347) · [pbuf.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-278) · [LMX adapter: net.lm2:19850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19850)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_57e08556a47fae8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:278 (lwip: pbuf_alloced_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-278) · [LMX adapter: net.lm2:19850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19850)

- [`net\pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24482)

  **Call shape [`pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L24482):**

  ```lm2
  net\lwip\pbuf_cat(input_head input_tail)
  ```

  **C implementation:** [pbuf.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-857)

  Source: [pbuf.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-295) · [LMX adapter: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24476)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9a0600b62305ce72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:295 (lwip: pbuf_cat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-295) · [LMX adapter: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24476)

- [`net\pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24488)

  **Call shape [`pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L24488):**

  ```lm2
  net\lwip\pbuf_chain(input_head input_tail)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The pbufs MUST belong to the same packet.
  note: MAY NOT be called on a packet queue.

  The ->tot_len fields of all pbufs of the head chain are adjusted.
  The ->next field of the last pbuf of the head chain is adjusted.
  The ->ref field of the first pbuf of the tail chain is adjusted.

  </details>

  **C implementation:** [pbuf.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-900)

  Source: [pbuf.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-882) · [pbuf.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-296) · [LMX adapter: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24476)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c6538354f7bb674f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:296 (lwip: pbuf_chain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-296) · [LMX adapter: net.lm2:24476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24476)

- [`net\pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24029)

  Count number of pbufs in a chain

  **Result:** the number of pbufs in a chain

  **Call shape [`pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L24029):**

  ```lm2
  net\lwip\pbuf_clen(input_p)
  ```

  **C implementation:** [pbuf.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-813)

  Source: [pbuf.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-806) · [pbuf.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-294) · [LMX adapter: net.lm2:24022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24022)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5e9b6def63c2017b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:294 (lwip: pbuf_clen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-294) · [LMX adapter: net.lm2:24022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24022)

- [`net\pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L19821)

  **Result:** a new pbuf or NULL if allocation fails

  **Call shape [`pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L19821):**

  ```lm2
  net\lwip\pbuf_clone(input_l input_type input_p)
  ```

  **C implementation:** [pbuf.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1346)

  Source: [pbuf.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1333) · [pbuf.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-306) · [LMX adapter: net.lm2:19811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19811)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f5eb6af44d0edd77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:306 (lwip: pbuf_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-306) · [LMX adapter: net.lm2:19811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19811)

- [`net\pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21666)

  **Result:** a new, single pbuf (p->next is NULL)
  or the old pbuf if allocation fails

  **Call shape [`pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21666):**

  ```lm2
  net\lwip\pbuf_coalesce(input_p input_layer)
  ```

  **C implementation:** [pbuf.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1318)

  Source: [pbuf.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1304) · [pbuf.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-305) · [LMX adapter: net.lm2:21658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21658)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2a5185e81d1af10d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:305 (lwip: pbuf_coalesce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-305) · [LMX adapter: net.lm2:21658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21658)

- [`net\pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L21910)

  **Result:** ERR_OK if pbuf was copied
  ERR_ARG if one of the pbufs is NULL or p_to is not big
  enough to hold p_from
  ERR_VAL if any of the pbufs are part of a queue

  **Call shape [`pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L21910):**

  ```lm2
  net\lwip\pbuf_copy(input_p_to input_p_from)
  ```

  **C implementation:** [pbuf.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-962)

  Source: [pbuf.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-947) · [pbuf.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-298) · [LMX adapter: net.lm2:21901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21901)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5a8e5eaaa2b90886).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:298 (lwip: pbuf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-298) · [LMX adapter: net.lm2:21901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21901)

- [`net\pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20159)

  **Result:** the number of bytes copied, or 0 on failure

  **Call shape [`pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L20159):**

  ```lm2
  net\lwip\pbuf_copy_partial(input_p input_dataptr input_len input_offset)
  ```

  **C implementation:** [pbuf.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1061)

  Source: [pbuf.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1048) · [pbuf.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-300) · [LMX adapter: net.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20146)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc3d521819fc1b48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:300 (lwip: pbuf_copy_partial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-300) · [LMX adapter: net.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20146)

- [`net\pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L21928)

  **Result:** ERR_OK if copy_len bytes were copied
  ERR_ARG if one of the pbufs is NULL or p_from is shorter than copy_len
  or p_to is not big enough to hold copy_len at offset
  ERR_VAL if any of the pbufs are part of a queue

  **Call shape [`pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L21928):**

  ```lm2
  net\lwip\pbuf_copy_partial_pbuf(input_p_to input_p_from input_copy_len input_offset)
  ```

  **C implementation:** [pbuf.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-989)

  Source: [pbuf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-971) · [pbuf.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-299) · [LMX adapter: net.lm2:21915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21915)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_853cd65c1eacffcb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:299 (lwip: pbuf_copy_partial_pbuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-299) · [LMX adapter: net.lm2:21915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21915)

- [`net\pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24513)

  Dechains the first pbuf from its succeeding pbufs in the chain.

  **Result:** remainder of the pbuf chain, or NULL if it was de-allocated.

  **Call shape [`pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24513):**

  ```lm2
  net\lwip\pbuf_dechain(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Makes p->tot_len field equal to p->len.

  note: May not be called on a packet queue.

  </details>

  **C implementation:** [pbuf.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-917)

  Source: [pbuf.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-908) · [pbuf.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-297) · [LMX adapter: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24492)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_38cb854d2ed0a991).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:297 (lwip: pbuf_dechain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-297) · [LMX adapter: net.lm2:24492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24492)

- [`net\pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22212)

  Copies data into a single pbuf (*not* into a pbuf queue!) and updates the checksum while copying

  **Result:** ERR_OK if successful, another error if the data does not fit
  within the (first) pbuf (no pbuf queues!)

  **Call shape [`pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L22212):**

  ```lm2
  net\lwip\pbuf_fill_chksum(input_p input_start_offset input_dataptr input_len input_chksum)
  ```

  **C implementation:** [pbuf.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1374)

  Source: [pbuf.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1361) · [pbuf.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-308) · [LMX adapter: net.lm2:22197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22197)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_175eba5d46b20ad3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:308 (lwip: pbuf_fill_chksum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-308) · [LMX adapter: net.lm2:22197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22197)

- [`net\pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24545)

  examples:

  **Result:** the number of pbufs that were de-allocated
  from the head of the chain.

  **Call shape [`pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24545):**

  ```lm2
  net\lwip\pbuf_free(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Assuming existing chains a->b->c with the following reference
  counts, calling pbuf_free(a) results in:

  1->2->3 becomes ...1->3
  3->3->3 becomes 2->3->3
  1->1->2 becomes ......1
  2->1->1 becomes 1->1->1
  1->1->1 becomes .......

  note: the reference counter of a pbuf equals the number of pointers
  that refer to the pbuf (or into the pbuf).

  </details>

  **C implementation:** [pbuf.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-729)

  Source: [pbuf.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-695) · [pbuf.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-293) · [LMX adapter: net.lm2:24538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24538)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79485116dcb034a4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:293 (lwip: pbuf_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-293) · [LMX adapter: net.lm2:24538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24538)

- [`net\pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24523)

  free pbufs or heap memory from another context without blocking

  **Call shape [`pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24523):**

  ```lm2
  net\lwip\pbuf_free_callback(input_p)
  ```

  Source: [tcpip.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-95) · [LMX adapter: net.lm2:24517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24517) · [tcpip.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-96) · [LMX adapter: net.lm2:24517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24517)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4b79651837d41363).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23735)

  Attempt to reclaim some memory from queued out-of-sequence TCP segments if we run out of pool pbufs. It's better to give priority to new packets if we're running out.

  **Call shape [`pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23735):**

  ```lm2
  net\lwip\pbuf_free_ooseq()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This must be done in the correct thread context therefore this function
  can only be used with NO_SYS=0 and through tcpip_callback.

  </details>

  **C implementation:** [pbuf.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-128)

  Source: [pbuf.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-116) · [pbuf.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-259) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_74e0b0da2544998e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:259 (lwip: pbuf_free_ooseq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-259) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

- [`net\pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20184)

  **Result:** byte at an offset into p OR ZERO IF 'offset' >= p->tot_len

  **Call shape [`pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L20184):**

  ```lm2
  net\lwip\pbuf_get_at(input_p input_offset)
  ```

  **C implementation:** [pbuf.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1411)

  Source: [pbuf.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1401) · [pbuf.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-315) · [LMX adapter: net.lm2:20176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20176)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f63d56856f0c5228).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:315 (lwip: pbuf_get_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-315) · [LMX adapter: net.lm2:20176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20176)

- [`net\pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20141)

  **Result:** - pointer into pbuf payload if that is already contiguous (no copy needed)
  - pointer to 'buffer' if data was not contiguous and had to be copied
  - NULL on error

  **Call shape [`pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L20141):**

  ```lm2
  net\lwip\pbuf_get_contiguous(input_p input_buffer input_bufsize input_len input_offset)
  ```

  **C implementation:** [pbuf.c:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1111)

  Source: [pbuf.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1093) · [pbuf.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-301) · [LMX adapter: net.lm2:20124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20124)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7e6686b96054e8a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:301 (lwip: pbuf_get_contiguous)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-301) · [LMX adapter: net.lm2:20124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20124)

- [`net\pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20201)

  **Result:** zero if equal, nonzero otherwise
  (0xffff if p is too short, diffoffset+1 otherwise)

  **Call shape [`pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L20201):**

  ```lm2
  net\lwip\pbuf_memcmp(input_p input_offset input_s2 input_n)
  ```

  **C implementation:** [pbuf.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1474)

  Source: [pbuf.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1462) · [pbuf.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-318) · [LMX adapter: net.lm2:20189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20189)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1b399559c72437f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:318 (lwip: pbuf_memcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-318) · [LMX adapter: net.lm2:20189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20189)

- [`net\pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20119)

  **Result:** 0xFFFF if substr was not found in p or the index where it was found

  **Call shape [`pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L20119):**

  ```lm2
  net\lwip\pbuf_memfind(input_p input_mem input_mem_len input_start_offset)
  ```

  **C implementation:** [pbuf.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1516)

  Source: [pbuf.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1503) · [pbuf.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-319) · [LMX adapter: net.lm2:20106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20106)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8966f2ef2ab887fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:319 (lwip: pbuf_memfind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-319) · [LMX adapter: net.lm2:20106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20106)

- [`net\pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22240)

  **Call shape [`pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L22240):**

  ```lm2
  net\lwip\pbuf_put_at(input_p input_offset input_data)
  ```

  **C implementation:** [pbuf.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1451)

  Source: [pbuf.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1441) · [pbuf.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-317) · [LMX adapter: net.lm2:22232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22232)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_25cc017e790a1539).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:317 (lwip: pbuf_put_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-317) · [LMX adapter: net.lm2:22232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22232)

- [`net\pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22178)

  **Call shape [`pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L22178):**

  ```lm2
  net\lwip\pbuf_realloc(input_p input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If the pbuf is ROM/REF, only the ->tot_len and ->len fields are adjusted.
  note: May not be called on a packet queue.

  note: Despite its name, pbuf_realloc cannot grow the size of a pbuf (chain).

  </details>

  **C implementation:** [pbuf.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-404)

  Source: [pbuf.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-387) · [pbuf.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-282) · [LMX adapter: net.lm2:22170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22170)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_302077756eac27ea).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:282 (lwip: pbuf_realloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-282) · [LMX adapter: net.lm2:22170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22170)

- [`net\pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24565)

  **Call shape [`pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24565):**

  ```lm2
  net\lwip\pbuf_ref(input_p)
  ```

  **C implementation:** [pbuf.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-833)

  Source: [pbuf.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-825) · [pbuf.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-292) · [LMX adapter: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24549)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_478c20fa9a67a479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:292 (lwip: pbuf_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-292) · [LMX adapter: net.lm2:24549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24549)

- [`net\pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22227)

  **Result:** the pbuf in the queue where the offset is or NULL when the offset is too high

  **Call shape [`pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L22227):**

  ```lm2
  net\lwip\pbuf_skip(input_in input_in_offset input_out_offset)
  ```

  **C implementation:** [pbuf.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1218)

  Source: [pbuf.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1208) · [pbuf.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-304) · [LMX adapter: net.lm2:22217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22217)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79a5301de8ad5e33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:304 (lwip: pbuf_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-304) · [LMX adapter: net.lm2:22217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22217)

- [`net\pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L21943)

  This method modifies a 'pbuf chain', so that its total length is smaller than 64K. The remainder of the original pbuf chain is stored in *rest. This function never creates new pbufs, but splits an existing chain in two parts. The tot_len of the modified packet queue will likely be smaller than 64K. 'packet queues' are not supported by this function.

  **Call shape [`pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L21943):**

  ```lm2
  net\lwip\pbuf_split_64k(input_p input_rest)
  ```

  **C implementation:** [pbuf.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1153)

  Source: [pbuf.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1141) · [pbuf.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-312) · [LMX adapter: net.lm2:21933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21933)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6b24b62f7330f10c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:312 (lwip: pbuf_split_64k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-312) · [LMX adapter: net.lm2:21933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21933)

- [`net\pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20101)

  Find occurrence of substr with length substr_len in pbuf p, start at offset start_offset WARNING: in contrast to strstr(), this one does not stop at the first \0 in the pbuf/source string!

  **Result:** 0xFFFF if substr was not found in p or the index where it was found

  **Call shape [`pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L20101):**

  ```lm2
  net\lwip\pbuf_strstr(input_p input_substr)
  ```

  **C implementation:** [pbuf.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1543)

  Source: [pbuf.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1531) · [pbuf.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-320) · [LMX adapter: net.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20090)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7f93c6095a920279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:320 (lwip: pbuf_strstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-320) · [LMX adapter: net.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20090)

- [`net\pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21551)

  **Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

  **Call shape [`pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21551):**

  ```lm2
  net\lwip\pbuf_take(input_buf input_dataptr input_len)
  ```

  **C implementation:** [pbuf.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1236)

  Source: [pbuf.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1224) · [pbuf.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-302) · [LMX adapter: net.lm2:21541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21541)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_050ea0600c0429ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:302 (lwip: pbuf_take)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-302) · [LMX adapter: net.lm2:21541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21541)

- [`net\pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21568)

  **Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

  **Call shape [`pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21568):**

  ```lm2
  net\lwip\pbuf_take_at(input_buf input_dataptr input_len input_offset)
  ```

  **C implementation:** [pbuf.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1280)

  Source: [pbuf.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1268) · [pbuf.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-303) · [LMX adapter: net.lm2:21556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21556)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a1c04e49e5046863).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:303 (lwip: pbuf_take_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-303) · [LMX adapter: net.lm2:21556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21556)

- [`net\pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20172)

  **Result:** byte at an offset into p [0..0xFF] OR negative if 'offset' >= p->tot_len

  **Call shape [`pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L20172):**

  ```lm2
  net\lwip\pbuf_try_get_at(input_p input_offset)
  ```

  **C implementation:** [pbuf.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1429)

  Source: [pbuf.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1420) · [pbuf.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-316) · [LMX adapter: net.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20164)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a245512420a255a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: pbuf.h:316 (lwip: pbuf_try_get_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-316) · [LMX adapter: net.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20164)

### ICMP control messages

ICMP handles control replies and reports problems delivering IP packets.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P holds the original packet; inp is its receiving interface. C/t selects the ICMP response reason. Pointer identifies the offending field within the packet for Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp compares two strings case-insensitively; strnicmp limits comparison to the first len characters. |

- [`net\icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21581)

  Send an icmpv6 'destination unreachable' packet.

  **Call shape [`icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21581):**

  ```lm2
  net\lwip\icmp6_dest_unreach(input_p input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost.

  </details>

  **C implementation:** [icmp6.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-220)

  Source: [icmp6.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-209) · [icmp6.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-57) · [LMX adapter: net.lm2:21573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21573)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e0f7e133891d07de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22000)

  Process an input ICMPv6 message. Called by ip6_input.

  **Call shape [`icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L22000):**

  ```lm2
  net\lwip\icmp6_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Will generate a reply for echo requests. Other messages are forwarded
  to nd6_input, or mld6_input.

  </details>

  **C implementation:** [icmp6.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-83)

  Source: [icmp6.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-73) · [icmp6.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-56) · [LMX adapter: net.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21993)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1dbae10803df6da4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21596)

  Send an icmpv6 'parameter problem' packet.

  **Call shape [`icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21596):**

  ```lm2
  net\lwip\icmp6_param_problem(input_p input_c input_pointer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost and the calculated
  offset would be wrong (calculated against ip6_current_header()).

  </details>

  **C implementation:** [icmp6.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-292)

  Source: [icmp6.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-279) · [icmp6.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-62) · [LMX adapter: net.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21586)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_96278acbbd4cf6d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21609)

  Send an icmpv6 'time exceeded' packet.

  **Call shape [`icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21609):**

  ```lm2
  net\lwip\icmp6_time_exceeded(input_p input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost.

  </details>

  **C implementation:** [icmp6.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-252)

  Source: [icmp6.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-241) · [icmp6.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-59) · [LMX adapter: net.lm2:21601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21601)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4cae3309a27a2b12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21640)

  Send an icmp 'destination unreachable' packet, called from ip_input() if the transport layer protocol is unknown and from udp_input() if the local port is not bound.

  **Call shape [`icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21640):**

  ```lm2
  net\lwip\icmp_dest_unreach(input_p input_t)
  ```

  **C implementation:** [icmp.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-309)

  Source: [icmp.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-299) · [icmp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=en#line-81) · [LMX adapter: net.lm2:21631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21631)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_69f73d57ce8bb236).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22007)

  Processes ICMP input packets, called from ip_input().

  **Call shape [`icmp_input`](../../docs/core_catalog/bindings/net.lm2#L22007):**

  ```lm2
  net\lwip\icmp_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Currently only processes icmp echo requests and sends
  out the echo response.

  </details>

  **C implementation:** [icmp.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-80)

  Source: [icmp.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-70) · [icmp.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=en#line-80) · [LMX adapter: net.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21993)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c30869c7733ea0ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21653)

  Send a 'time exceeded' packet, called from ip_forward() if TTL is 0.

  **Call shape [`icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21653):**

  ```lm2
  net\lwip\icmp_time_exceeded(input_p input_t)
  ```

  **C implementation:** [icmp.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-324)

  Source: [icmp.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-316) · [icmp.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=en#line-82) · [LMX adapter: net.lm2:21645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21645)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_266640a1ab188ae2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18842)

  This can be #defined to stricmp() or strcasecmp() depending on your platform

  **Call shape [`lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18842):**

  ```lm2
  net\lwip\lwip_stricmp(input_str1 input_str2)
  ```

  <a id="worked-capi_94ca03ca4947524c"></a>
  **LMX example · `lwip_stricmp`**

  Compare the host names Example.ORG and example.org ignoring ASCII case.

  ```lm2
  int: order := net\lwip\lwip_stricmp(host canonical)
  int: sameHost := order = 0
  ```

  Both names identify the same host.

  **C implementation:** [def.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-151)

  Source: [def.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-140) · [LMX adapter: net.lm2:18834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18834) · [def.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-141) · [LMX adapter: net.lm2:18834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18834)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_94ca03ca4947524c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19208)

  This can be #defined to strnicmp() or strncasecmp() depending on your platform

  **Call shape [`lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L19208):**

  ```lm2
  net\lwip\lwip_strnicmp(input_str1 input_str2 input_len)
  ```

  **C implementation:** [def.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-186)

  Source: [def.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-136) · [LMX adapter: net.lm2:19198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19198) · [def.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-137) · [LMX adapter: net.lm2:19198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19198)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_77649a155705ca9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
