# IP, ICMP and packets

IP, ICMP and packets — the cute_net, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

IP carries individual packets; ICMP reports network errors and control events. A pbuf holds packet contents, possibly as a chain of chunks. Transfers between handlers retain the buffer ownership rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3640) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18605) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_enet.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8191) | Reliable packet delivery over UDP and connection management. |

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

- [`net.altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L19665)

  **Result:** a new altcp_pcb or NULL on error

  **Call shape [`altcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L19665):**

  ```lm2
  net.lwip\altcp_new_ip_type(input_allocator input_ip_type)
  ```

  **C implementation:** [altcp.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-189)

  Source: [altcp.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-179) · [altcp.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-94) · [LMX adapter: net.lm2:19657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19657)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_96829722bed9bbcf).

  <a id="reading-method-capi_96829722bed9bbcf"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24396)

  **Call shape [`altcp_tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24396):**

  ```lm2
  net.lwip\altcp_tcp_new_ip_type(input_ip_type)
  ```

  **C implementation:** [altcp_tcp.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-195)

  Source: [altcp_tcp.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=en#line-56) · [LMX adapter: net.lm2:24391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24391)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_49cb346d6be17ac1).

  <a id="reading-method-capi_49cb346d6be17ac1"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24047)

  Print an IP header by using LWIP_DEBUGF

  **Call shape [`ip4_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24047):**

  ```lm2
  net.lwip\ip4_debug_print(input_p)
  ```

  **C implementation:** [ip4.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1137)

  Source: [ip4.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1133) · [ip4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-98) · [LMX adapter: net.lm2:24042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24042)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_db738985f2d4f373).

  <a id="reading-method-capi_db738985f2d4f373"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L21734)

  Fragment an IP datagram if too large for the netif.

  **Result:** ERR_OK if sent successfully, err_t otherwise

  **Call shape [`ip4_frag`](../../docs/core_catalog/bindings/net.lm2#L21734):**

  ```lm2
  net.lwip\ip4_frag(input_p input_netif input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Chop the datagram in MTU sized chunks and send them in order
  by pointing PBUF_REFs into p.

  </details>

  **C implementation:** [ip4_frag.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-742)

  Source: [ip4_frag.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-729) · [ip4_frag.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-91) · [LMX adapter: net.lm2:21723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21723)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e46bbe349bd69fea).

  <a id="reading-method-capi_e46bbe349bd69fea"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_input`](../../docs/core_catalog/bindings/net.lm2#L21611)

  This function is called by the network interface device driver when an IP packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip_forward). The IP checksum is always checked.

  **Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
  processed, but currently always returns ERR_OK)

  **Call shape [`ip4_input`](../../docs/core_catalog/bindings/net.lm2#L21611):**

  ```lm2
  net.lwip\ip4_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finally, the packet is sent to the upper layer protocol input function.

  </details>

  **C implementation:** [ip4.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-460)

  Source: [ip4.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-445) · [ip4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-71) · [LMX adapter: net.lm2:21599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21599)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_be0731e205be0833).

  <a id="reading-method-capi_be0731e205be0833"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21462)

  Simple interface to ip_output_if. It finds the outgoing network interface and calls upon ip_output_if to do the actual work.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip4_output`](../../docs/core_catalog/bindings/net.lm2#L21462):**

  ```lm2
  net.lwip\ip4_output(input_p input_src input_dest input_ttl input_tos input_proto)
  ```

  **C implementation:** [ip4.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1072)

  Source: [ip4.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1054) · [ip4.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-72) · [LMX adapter: net.lm2:21445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21445)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c38e663f33522f55).

  <a id="reading-method-capi_c38e663f33522f55"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21440)

  Like ip_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip_output_if.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip4_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21440):**

  ```lm2
  net.lwip\ip4_output_hinted(input_p input_src input_dest input_ttl input_tos input_proto input_netif_hint)
  ```

  **C implementation:** [ip4.c:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1109)

  Source: [ip4.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-1090) · [ip4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-79) · [LMX adapter: net.lm2:21421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21421)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_317a2ab6699536d7).

  <a id="reading-method-capi_317a2ab6699536d7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21366)

  Sends an IP packet on a network interface. This function constructs the IP header and calculates the IP header checksum. If the source IP address is NULL, the IP address of the outgoing network interface is filled in as source address. If the destination IP address is LWIP_IP_HDRINCL, p is assumed to already include an IP header and p->payload points to it instead of the data.

  **Result:** ERR_OK if the packet was sent OK
  ERR_BUF if p doesn't have enough space for IP/LINK headers
  returns errors returned by netif->output

  **Call shape [`ip4_output_if`](../../docs/core_catalog/bindings/net.lm2#L21366):**

  ```lm2
  net.lwip\ip4_output_if(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: ip_id: RFC791 "some host may be able to simply use
  unique identifiers independent of destination"

  </details>

  **C implementation:** [ip4.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-821)

  Source: [ip4.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-795) · [ip4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-74) · [LMX adapter: net.lm2:21344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21344)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8551d02f3f812191).

  <a id="reading-method-capi_8551d02f3f812191"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21402)

  Same as ip_output_if() but with the possibility to include IP options:

  **Call shape [`ip4_output_if_opt`](../../docs/core_catalog/bindings/net.lm2#L21402):**

  ```lm2
  net.lwip\ip4_output_if_opt(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  @ param ip_options pointer to the IP options, copied into the IP header
  @ param optlen length of ip_options

  </details>

  **C implementation:** [ip4.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-836)

  Source: [ip4.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-829) · [ip4.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-83) · [LMX adapter: net.lm2:21383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21383)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d266a91bb1b358f).

  <a id="reading-method-capi_5d266a91bb1b358f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21416)

  Same as ip_output_if_opt() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip4_output_if_opt_src`](../../docs/core_catalog/bindings/net.lm2#L21416):**

  ```lm2
  net.lwip\ip4_output_if_opt_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
  ```

  **C implementation:** [ip4.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-874)

  Source: [ip4.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-869) · [ip4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-86) · [LMX adapter: net.lm2:21383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21383)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_000111d1f01c4315).

  <a id="reading-method-capi_000111d1f01c4315"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21378)

  Same as ip_output_if() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip4_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21378):**

  ```lm2
  net.lwip\ip4_output_if_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
  ```

  **C implementation:** [ip4.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-861)

  Source: [ip4.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4.c&lang=en#line-856) · [ip4.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4.h&lang=en#line-76) · [LMX adapter: net.lm2:21344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21344)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_390703fed9889b96).

  <a id="reading-method-capi_390703fed9889b96"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L23992)

  Reassembles incoming IP fragments into an IP datagram.

  **Result:** NULL if reassembly is incomplete, ? otherwise

  **Call shape [`ip4_reass`](../../docs/core_catalog/bindings/net.lm2#L23992):**

  ```lm2
  net.lwip\ip4_reass(input_p)
  ```

  <a id="worked-capi_469e5363547d7fd6"></a>
  **LMX example · `ip4_reass`**

  Save the address returned by `ip4_reass` and check it before accessing the data.

  ```lm2
  address :@net.lwip\struct_pbuf net.lwip\ip4_reass(p)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ip4_frag.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-505)

  Source: [ip4_frag.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-498) · [ip4_frag.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-72) · [LMX adapter: net.lm2:23985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23985)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_469e5363547d7fd6).

  <a id="reading-method-capi_469e5363547d7fd6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24053)

  Print an IPv6 header by using LWIP_DEBUGF

  **Call shape [`ip6_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24053):**

  ```lm2
  net.lwip\ip6_debug_print(input_p)
  ```

  **C implementation:** [ip6.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1454)

  Source: [ip6.c:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1450) · [ip6.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-81) · [LMX adapter: net.lm2:24042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24042)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_aba3b774e28f0bb9).

  <a id="reading-method-capi_aba3b774e28f0bb9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L21750)

  Fragment an IPv6 datagram if too large for the netif or path MTU.

  **Result:** ERR_OK if sent successfully, err_t otherwise

  **Call shape [`ip6_frag`](../../docs/core_catalog/bindings/net.lm2#L21750):**

  ```lm2
  net.lwip\ip6_frag(input_p input_netif input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Chop the datagram in MTU sized chunks and send them in order
  by pointing PBUF_REFs into p

  </details>

  **C implementation:** [ip6_frag.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-736)

  Source: [ip6_frag.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-723) · [ip6_frag.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=en#line-145) · [LMX adapter: net.lm2:21739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21739)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8cd9e199051e4723).

  <a id="reading-method-capi_8cd9e199051e4723"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_input`](../../docs/core_catalog/bindings/net.lm2#L21622)

  This function is called by the network interface device driver when an IPv6 packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip6_forward).

  **Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
  processed, but currently always returns ERR_OK)

  **Call shape [`ip6_input`](../../docs/core_catalog/bindings/net.lm2#L21622):**

  ```lm2
  net.lwip\ip6_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finally, the packet is sent to the upper layer protocol input function.

  </details>

  **C implementation:** [ip6.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-509)

  Source: [ip6.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-494) · [ip6.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-62) · [LMX adapter: net.lm2:21599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21599)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fd1ca293dde9fbe9).

  <a id="reading-method-capi_fd1ca293dde9fbe9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22038)

  Add a hop-by-hop options header with a router alert option and padding.

  **Result:** ERR_OK if hop-by-hop header was added, ERR_* otherwise

  **Call shape [`ip6_options_add_hbh_ra`](../../docs/core_catalog/bindings/net.lm2#L22038):**

  ```lm2
  net.lwip\ip6_options_add_hbh_ra(input_p input_nexth input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Used by MLD when sending a Multicast listener report/done message.

  </details>

  **C implementation:** [ip6.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1406)

  Source: [ip6.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1395) · [ip6.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-74) · [LMX adapter: net.lm2:22028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22028)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c92bbe67cd0c77ae).

  <a id="reading-method-capi_c92bbe67cd0c77ae"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_output`](../../docs/core_catalog/bindings/net.lm2#L21548)

  Simple interface to ip6_output_if. It finds the outgoing network interface and calls upon ip6_output_if to do the actual work.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip6_output`](../../docs/core_catalog/bindings/net.lm2#L21548):**

  ```lm2
  net.lwip\ip6_output(input_p input_src input_dest input_hl input_tc input_nexth)
  ```

  **C implementation:** [ip6.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1292)

  Source: [ip6.c:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1273) · [ip6.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-63) · [LMX adapter: net.lm2:21531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21531)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0593b55f40901873).

  <a id="reading-method-capi_0593b55f40901873"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21486)

  Like ip6_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip6_output_if.

  **Result:** ERR_RTE if no route is found
  see ip_output_if() for more return values

  **Call shape [`ip6_output_hinted`](../../docs/core_catalog/bindings/net.lm2#L21486):**

  ```lm2
  net.lwip\ip6_output_hinted(input_p input_src input_dest input_hl input_tc input_nexth input_netif_hint)
  ```

  **C implementation:** [ip6.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1351)

  Source: [ip6.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1331) · [ip6.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-70) · [LMX adapter: net.lm2:21467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21467)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d457ca01e73ccf10).

  <a id="reading-method-capi_d457ca01e73ccf10"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L21514)

  Sends an IPv6 packet on a network interface. This function constructs the IPv6 header. If the source IPv6 address is NULL, the IPv6 "ANY" address is used as source (usually during network startup). If the source IPv6 address it IP6_ADDR_ANY, the most appropriate IPv6 address of the outgoing network interface is filled in as source address. If the destination IPv6 address is LWIP_IP_HDRINCL, p is assumed to already include an IPv6 header and p->payload points to it instead of the data.

  **Result:** ERR_OK if the packet was sent OK
  ERR_BUF if p doesn't have enough space for IPv6/LINK headers
  returns errors returned by netif->output_ip6

  **Call shape [`ip6_output_if`](../../docs/core_catalog/bindings/net.lm2#L21514):**

  ```lm2
  net.lwip\ip6_output_if(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  **C implementation:** [ip6.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1150)

  Source: [ip6.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1123) · [ip6.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-65) · [LMX adapter: net.lm2:21491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21491)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c9e7fb201a0de14).

  <a id="reading-method-capi_1c9e7fb201a0de14"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21526)

  Same as ip6_output_if() but 'src' address is not replaced by netif address when it is 'any'.

  **Call shape [`ip6_output_if_src`](../../docs/core_catalog/bindings/net.lm2#L21526):**

  ```lm2
  net.lwip\ip6_output_if_src(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
  ```

  **C implementation:** [ip6.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1174)

  Source: [ip6.c:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6.c&lang=en#line-1169) · [ip6.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6.h&lang=en#line-67) · [LMX adapter: net.lm2:21491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21491)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_82120e17a4ac46d7).

  <a id="reading-method-capi_82120e17a4ac46d7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L23999)

  Reassembles incoming IPv6 fragments into an IPv6 datagram.

  **Result:** NULL if reassembly is incomplete, pbuf pointing to
  IPv6 Header if reassembly is complete

  **Call shape [`ip6_reass`](../../docs/core_catalog/bindings/net.lm2#L23999):**

  ```lm2
  net.lwip\ip6_reass(input_p)
  ```

  **C implementation:** [ip6_frag.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-274)

  Source: [ip6_frag.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-266) · [ip6_frag.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=en#line-126) · [LMX adapter: net.lm2:23985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23985)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9cff27c3aeb9afe2).

  <a id="reading-method-capi_9cff27c3aeb9afe2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23179)

  **Call shape [`ip6_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23179):**

  ```lm2
  net.lwip\ip6_reass_tmr()
  ```

  **C implementation:** [ip6_frag.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Fip6_frag.c&lang=en#line-113)

  Source: [ip6_frag.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip6_frag.h&lang=en#line-125) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3fe6644bf6f03c60).

  <a id="reading-method-capi_3fe6644bf6f03c60"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip_input`](../../docs/core_catalog/bindings/net.lm2#L21628)

  **Call shape [`ip_input`](../../docs/core_catalog/bindings/net.lm2#L21628):**

  ```lm2
  net.lwip\ip_input(input_p input_inp)
  ```

  **C implementation:** [ip.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fip.c&lang=en#line-154)

  Source: [ip.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip.h&lang=en#line-286) · [LMX adapter: net.lm2:21599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21599)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_45f60131d2b8f63d).

  <a id="reading-method-capi_45f60131d2b8f63d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23184)

  **Call shape [`ip_reass_init`](../../docs/core_catalog/bindings/net.lm2#L23184):**

  ```lm2
  net.lwip\ip_reass_init()
  ```

  Source: [ip4_frag.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-70) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e72cdd4c95e04778).

  <a id="reading-method-capi_e72cdd4c95e04778"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23190)

  Reassembly timer base function for both NO_SYS == 0 and 1 (!).

  **Call shape [`ip_reass_tmr`](../../docs/core_catalog/bindings/net.lm2#L23190):**

  ```lm2
  net.lwip\ip_reass_tmr()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Should be called every 1000 msec (defined by IP_TMR_INTERVAL).

  </details>

  **C implementation:** [ip4_frag.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-128)

  Source: [ip4_frag.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Fip4_frag.c&lang=en#line-121) · [ip4_frag.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fip4_frag.h&lang=en#line-71) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_08cd8ecac67f1ac8).

  <a id="reading-method-capi_08cd8ecac67f1ac8"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24427)

  **Call shape [`raw_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24427):**

  ```lm2
  net.lwip\raw_new_ip_type(input_type input_proto)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: raw_remove()

  </details>

  **C implementation:** [raw.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-636)

  Source: [raw.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-620) · [raw.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-105) · [LMX adapter: net.lm2:24420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24420)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c8802426da16a2ec).

  <a id="reading-method-capi_c8802426da16a2ec"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24438)

  **Result:** a new tcp_pcb that initially is in state CLOSED

  **Call shape [`tcp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24438):**

  ```lm2
  net.lwip\tcp_new_ip_type(input_type)
  ```

  **C implementation:** [tcp.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1971)

  Source: [tcp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1958) · [tcp.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-412) · [LMX adapter: net.lm2:24431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24431)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9536ed613bcc31d2).

  <a id="reading-method-capi_9536ed613bcc31d2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24449)

  **Result:** The UDP PCB which was created. NULL if the PCB data structure
  could not be allocated.

  **Call shape [`udp_new_ip_type`](../../docs/core_catalog/bindings/net.lm2#L24449):**

  ```lm2
  net.lwip\udp_new_ip_type(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_remove()

  </details>

  **C implementation:** [udp.c:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1265)

  Source: [udp.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1249) · [udp.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-120) · [LMX adapter: net.lm2:24442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24442)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f7d722e3de73a1e6).

  <a id="reading-method-capi_f7d722e3de73a1e6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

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

- [`net.cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3798)

  **Call shape [`cn_client_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3798):**

  ```lm2
  net.cute_net\cn_client_free_packet(input_client input_packet)
  ```

  **Implementation in header:** [cute_net.h:9030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9030) · [LMX adapter: net.lm2:3791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3791)

  Source: [cute_net.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-370) · [LMX adapter: net.lm2:3791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3791)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_86b66e8032b77b4d).

  <a id="reading-method-capi_86b66e8032b77b4d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4095)

  **Call shape [`cn_client_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L4095):**

  ```lm2
  net.cute_net\cn_client_get_packet_loss_estimate(input_client)
  ```

  **Implementation in header:** [cute_net.h:9074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9074) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  Source: [cute_net.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-416) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_35b2ed3e009c996c).

  <a id="reading-method-capi_35b2ed3e009c996c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3817)

  Returns a packet from the server if one is available. You must free this packet when you're done by calling `cn_client_free_packet`.

  **Call shape [`cn_client_pop_packet`](../../docs/core_catalog/bindings/net.lm2#L3817):**

  ```lm2
  net.cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
  ```

  **Implementation in header:** [cute_net.h:9015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9015) · [LMX adapter: net.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3803)

  Source: [cute_net.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-365) · [LMX adapter: net.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3803) · [cute_net.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-369) · [LMX adapter: net.lm2:3803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3803)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_15e1535b21b03be7).

  <a id="reading-method-capi_15e1535b21b03be7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3982)

  **Call shape [`cn_server_free_packet`](../../docs/core_catalog/bindings/net.lm2#L3982):**

  ```lm2
  net.cute_net\cn_server_free_packet(input_server input_client_index input_data)
  ```

  **Implementation in header:** [cute_net.h:9276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9276) · [LMX adapter: net.lm2:3974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3974)

  Source: [cute_net.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-507) · [LMX adapter: net.lm2:3974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3974)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_a3b96de2a6b48baf).

  <a id="reading-method-capi_a3b96de2a6b48baf"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L3939)

  **Call shape [`cn_server_get_packet_loss_estimate`](../../docs/core_catalog/bindings/net.lm2#L3939):**

  ```lm2
  net.cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
  ```

  **Implementation in header:** [cute_net.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9316) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  Source: [cute_net.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-558) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_bd9073eaade9ba85).

  <a id="reading-method-capi_bd9073eaade9ba85"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8664)

  Creates a packet that may be sent to a peer.

  **Result:** the packet on success, NULL on failure

  **Call shape [`enet_packet_create`](../../docs/core_catalog/bindings/net.lm2#L8664):**

  ```lm2
  net.enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [packet.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-20)

  Source: [packet.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-13) · [enet.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-562) · [LMX adapter: net.lm2:8652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8652)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_fb15a872bee1a47c).

  <a id="reading-method-capi_fb15a872bee1a47c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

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
          first :[]uchar [1 2 3 4]
          packet :@net.enet\ENetPacket net.enet\enet_packet_create(@first[0] 4 systems_enet.ENET_PACKET_FLAG_RELIABLE())
          standard.assert(packet != 0 && packet\dataLength = 4)
          standard.assert(net.enet\enet_packet_resize(packet 6) = 0)
          standard.assert(packet\dataLength = 6 && standard.memcmp(packet\data @first[0] 4) = 0)
          packet\data[4] := 5
          packet\data[5] := 6
          standard.assert(packet\data[0] = 1 && packet\data[5] = 6)
          standard.assert(packet\flags & systems_enet.ENET_PACKET_FLAG_RELIABLE())
          net.enet\enet_packet_destroy(packet)
          standard.puts("ENet packet: 6 bytes, reliable flag preserved")
          return: 0
  ```

  The first four bytes survive resizing and the application fills the final two. Check the length and contents, then destroy the packet.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.lm3&lang=en&ref=main#line-1)

- [`net.enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9233)

  Destroys the packet and deallocates its data.

  **Call shape [`enet_packet_destroy`](../../docs/core_catalog/bindings/net.lm2#L9233):**

  ```lm2
  net.enet\enet_packet_destroy(input_arg1)
  ```

  **C implementation:** [packet.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-57)

  Source: [packet.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-53) · [enet.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-563) · [LMX adapter: net.lm2:9228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9228)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_bc4f91bd7cb1a65d).

  <a id="reading-method-capi_bc4f91bd7cb1a65d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8805)

  Attempts to resize the data in the packet to length specified in the dataLength parameter

  **Result:** 0 on success, < 0 on failure

  **Call shape [`enet_packet_resize`](../../docs/core_catalog/bindings/net.lm2#L8805):**

  ```lm2
  net.enet\enet_packet_resize(input_arg1 input_arg2)
  ```

  <a id="worked-capi_f5b2ccadcaf39144"></a>
  **LMX example · `enet_packet_resize`**

  Check whether `enet_packet_resize` succeeded.

  ```lm2
  int:
      status := net.enet\enet_packet_resize(inputENetPacket1 inputSizeT2)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [packet.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-77)

  Source: [packet.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-70) · [enet.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-564) · [LMX adapter: net.lm2:8796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8796)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f5b2ccadcaf39144).

  <a id="reading-method-capi_f5b2ccadcaf39144"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L21904)

  Send an icmpv6 'packet too big' packet.

  **Call shape [`icmp6_packet_too_big`](../../docs/core_catalog/bindings/net.lm2#L21904):**

  ```lm2
  net.lwip\icmp6_packet_too_big(input_p input_mtu)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost.

  </details>

  **C implementation:** [icmp6.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-236)

  Source: [icmp6.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-225) · [icmp6.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-58) · [LMX adapter: net.lm2:21896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21896)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6acc2670d11c5589).

  <a id="reading-method-capi_6acc2670d11c5589"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20470)

  **Call shape [`netconn_recv_tcp_pbuf`](../../docs/core_catalog/bindings/net.lm2#L20470):**

  ```lm2
  net.lwip\netconn_recv_tcp_pbuf(input_conn input_new_buf)
  ```

  Source: [api.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-337) · [LMX adapter: net.lm2:20463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20463)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f6ff7b02de6fbe5).

  <a id="reading-method-capi_4f6ff7b02de6fbe5"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20485)

  **Call shape [`netconn_recv_tcp_pbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20485):**

  ```lm2
  net.lwip\netconn_recv_tcp_pbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Source: [api.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-338) · [LMX adapter: net.lm2:20475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20475)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_45187cd402e08852).

  <a id="reading-method-capi_45187cd402e08852"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L19541)

  Initializes the pbuf module. This call is empty for now, but may not be in future.

  **Result:** the allocated pbuf. If multiple pbufs where allocated, this
  is the first pbuf of a pbuf chain.

  **Call shape [`pbuf_alloc`](../../docs/core_catalog/bindings/net.lm2#L19541):**

  ```lm2
  net.lwip\pbuf_alloc(input_l input_length input_type)
  ```

  **C implementation:** [pbuf.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-226)

  Source: [pbuf.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-193) · [pbuf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-272) · [LMX adapter: net.lm2:19522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19522)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d27c9a6134b27af4).

  <a id="reading-method-capi_d27c9a6134b27af4"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L19632)

  **Result:** the allocated pbuf.

  **Call shape [`pbuf_alloc_reference`](../../docs/core_catalog/bindings/net.lm2#L19632):**

  ```lm2
  net.lwip\pbuf_alloc_reference(input_payload input_length input_type)
  ```

  **C implementation:** [pbuf.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-329)

  Source: [pbuf.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-304) · [pbuf.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-276) · [LMX adapter: net.lm2:19618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19618)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f608665e3e9667c2).

  <a id="reading-method-capi_f608665e3e9667c2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L19565)

  **Call shape [`pbuf_alloced_custom`](../../docs/core_catalog/bindings/net.lm2#L19565):**

  ```lm2
  net.lwip\pbuf_alloced_custom(input_l input_length input_type input_p input_payload_mem input_payload_mem_len)
  ```

  **C implementation:** [pbuf.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-365)

  Source: [pbuf.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-347) · [pbuf.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-278) · [LMX adapter: net.lm2:19546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19546)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_57e08556a47fae8e).

  <a id="reading-method-capi_57e08556a47fae8e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L23975)

  **Call shape [`pbuf_cat`](../../docs/core_catalog/bindings/net.lm2#L23975):**

  ```lm2
  net.lwip\pbuf_cat(input_head input_tail)
  ```

  **C implementation:** [pbuf.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-857)

  Source: [pbuf.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-295) · [LMX adapter: net.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23970)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9a0600b62305ce72).

  <a id="reading-method-capi_9a0600b62305ce72"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L23981)

  **Call shape [`pbuf_chain`](../../docs/core_catalog/bindings/net.lm2#L23981):**

  ```lm2
  net.lwip\pbuf_chain(input_head input_tail)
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

  Source: [pbuf.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-882) · [pbuf.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-296) · [LMX adapter: net.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23970)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c6538354f7bb674f).

  <a id="reading-method-capi_c6538354f7bb674f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L23524)

  Count number of pbufs in a chain

  **Result:** the number of pbufs in a chain

  **Call shape [`pbuf_clen`](../../docs/core_catalog/bindings/net.lm2#L23524):**

  ```lm2
  net.lwip\pbuf_clen(input_p)
  ```

  **C implementation:** [pbuf.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-813)

  Source: [pbuf.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-806) · [pbuf.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-294) · [LMX adapter: net.lm2:23517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23517)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5e9b6def63c2017b).

  <a id="reading-method-capi_5e9b6def63c2017b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L19517)

  **Result:** a new pbuf or NULL if allocation fails

  **Call shape [`pbuf_clone`](../../docs/core_catalog/bindings/net.lm2#L19517):**

  ```lm2
  net.lwip\pbuf_clone(input_l input_type input_p)
  ```

  **C implementation:** [pbuf.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1346)

  Source: [pbuf.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1333) · [pbuf.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-306) · [LMX adapter: net.lm2:19507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19507)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f5eb6af44d0edd77).

  <a id="reading-method-capi_f5eb6af44d0edd77"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21339)

  **Result:** a new, single pbuf (p->next is NULL)
  or the old pbuf if allocation fails

  **Call shape [`pbuf_coalesce`](../../docs/core_catalog/bindings/net.lm2#L21339):**

  ```lm2
  net.lwip\pbuf_coalesce(input_p input_layer)
  ```

  **C implementation:** [pbuf.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1318)

  Source: [pbuf.c:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1304) · [pbuf.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-305) · [LMX adapter: net.lm2:21331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21331)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2a5185e81d1af10d).

  <a id="reading-method-capi_2a5185e81d1af10d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L21562)

  **Result:** ERR_OK if pbuf was copied
  ERR_ARG if one of the pbufs is NULL or p_to is not big
  enough to hold p_from
  ERR_VAL if any of the pbufs are part of a queue

  **Call shape [`pbuf_copy`](../../docs/core_catalog/bindings/net.lm2#L21562):**

  ```lm2
  net.lwip\pbuf_copy(input_p_to input_p_from)
  ```

  **C implementation:** [pbuf.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-962)

  Source: [pbuf.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-947) · [pbuf.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-298) · [LMX adapter: net.lm2:21553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21553)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5a8e5eaaa2b90886).

  <a id="reading-method-capi_5a8e5eaaa2b90886"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L19852)

  **Result:** the number of bytes copied, or 0 on failure

  **Call shape [`pbuf_copy_partial`](../../docs/core_catalog/bindings/net.lm2#L19852):**

  ```lm2
  net.lwip\pbuf_copy_partial(input_p input_dataptr input_len input_offset)
  ```

  **C implementation:** [pbuf.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1061)

  Source: [pbuf.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1048) · [pbuf.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-300) · [LMX adapter: net.lm2:19840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19840)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc3d521819fc1b48).

  <a id="reading-method-capi_fc3d521819fc1b48"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L21579)

  **Result:** ERR_OK if copy_len bytes were copied
  ERR_ARG if one of the pbufs is NULL or p_from is shorter than copy_len
  or p_to is not big enough to hold copy_len at offset
  ERR_VAL if any of the pbufs are part of a queue

  **Call shape [`pbuf_copy_partial_pbuf`](../../docs/core_catalog/bindings/net.lm2#L21579):**

  ```lm2
  net.lwip\pbuf_copy_partial_pbuf(input_p_to input_p_from input_copy_len input_offset)
  ```

  **C implementation:** [pbuf.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-989)

  Source: [pbuf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-971) · [pbuf.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-299) · [LMX adapter: net.lm2:21567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21567)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_853cd65c1eacffcb).

  <a id="reading-method-capi_853cd65c1eacffcb"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24006)

  Dechains the first pbuf from its succeeding pbufs in the chain.

  **Result:** remainder of the pbuf chain, or NULL if it was de-allocated.

  **Call shape [`pbuf_dechain`](../../docs/core_catalog/bindings/net.lm2#L24006):**

  ```lm2
  net.lwip\pbuf_dechain(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Makes p->tot_len field equal to p->len.

  note: May not be called on a packet queue.

  </details>

  **C implementation:** [pbuf.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-917)

  Source: [pbuf.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-908) · [pbuf.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-297) · [LMX adapter: net.lm2:23985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23985)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_38cb854d2ed0a991).

  <a id="reading-method-capi_38cb854d2ed0a991"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L21863)

  Copies data into a single pbuf (*not* into a pbuf queue!) and updates the checksum while copying

  **Result:** ERR_OK if successful, another error if the data does not fit
  within the (first) pbuf (no pbuf queues!)

  **Call shape [`pbuf_fill_chksum`](../../docs/core_catalog/bindings/net.lm2#L21863):**

  ```lm2
  net.lwip\pbuf_fill_chksum(input_p input_start_offset input_dataptr input_len input_chksum)
  ```

  **C implementation:** [pbuf.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1374)

  Source: [pbuf.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1361) · [pbuf.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-308) · [LMX adapter: net.lm2:21848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21848)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_175eba5d46b20ad3).

  <a id="reading-method-capi_175eba5d46b20ad3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24038)

  examples:

  **Result:** the number of pbufs that were de-allocated
  from the head of the chain.

  **Call shape [`pbuf_free`](../../docs/core_catalog/bindings/net.lm2#L24038):**

  ```lm2
  net.lwip\pbuf_free(input_p)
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

  Source: [pbuf.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-695) · [pbuf.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-293) · [LMX adapter: net.lm2:24031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24031)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79485116dcb034a4).

  <a id="reading-method-capi_79485116dcb034a4"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24016)

  free pbufs or heap memory from another context without blocking

  **Call shape [`pbuf_free_callback`](../../docs/core_catalog/bindings/net.lm2#L24016):**

  ```lm2
  net.lwip\pbuf_free_callback(input_p)
  ```

  Source: [tcpip.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-95) · [LMX adapter: net.lm2:24010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24010) · [tcpip.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-96) · [LMX adapter: net.lm2:24010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24010)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4b79651837d41363).

  <a id="reading-method-capi_4b79651837d41363"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23265)

  Attempt to reclaim some memory from queued out-of-sequence TCP segments if we run out of pool pbufs. It's better to give priority to new packets if we're running out.

  **Call shape [`pbuf_free_ooseq`](../../docs/core_catalog/bindings/net.lm2#L23265):**

  ```lm2
  net.lwip\pbuf_free_ooseq()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This must be done in the correct thread context therefore this function
  can only be used with NO_SYS=0 and through tcpip_callback.

  </details>

  **C implementation:** [pbuf.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-128)

  Source: [pbuf.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-116) · [pbuf.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-259) · [LMX adapter: net.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_74e0b0da2544998e).

  <a id="reading-method-capi_74e0b0da2544998e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L19877)

  **Result:** byte at an offset into p OR ZERO IF 'offset' >= p->tot_len

  **Call shape [`pbuf_get_at`](../../docs/core_catalog/bindings/net.lm2#L19877):**

  ```lm2
  net.lwip\pbuf_get_at(input_p input_offset)
  ```

  **C implementation:** [pbuf.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1411)

  Source: [pbuf.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1401) · [pbuf.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-315) · [LMX adapter: net.lm2:19869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19869)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f63d56856f0c5228).

  <a id="reading-method-capi_f63d56856f0c5228"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L19835)

  **Result:** - pointer into pbuf payload if that is already contiguous (no copy needed)
  - pointer to 'buffer' if data was not contiguous and had to be copied
  - NULL on error

  **Call shape [`pbuf_get_contiguous`](../../docs/core_catalog/bindings/net.lm2#L19835):**

  ```lm2
  net.lwip\pbuf_get_contiguous(input_p input_buffer input_bufsize input_len input_offset)
  ```

  **C implementation:** [pbuf.c:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1111)

  Source: [pbuf.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1093) · [pbuf.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-301) · [LMX adapter: net.lm2:19819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19819)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7e6686b96054e8a3).

  <a id="reading-method-capi_7e6686b96054e8a3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L19894)

  **Result:** zero if equal, nonzero otherwise
  (0xffff if p is too short, diffoffset+1 otherwise)

  **Call shape [`pbuf_memcmp`](../../docs/core_catalog/bindings/net.lm2#L19894):**

  ```lm2
  net.lwip\pbuf_memcmp(input_p input_offset input_s2 input_n)
  ```

  **C implementation:** [pbuf.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1474)

  Source: [pbuf.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1462) · [pbuf.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-318) · [LMX adapter: net.lm2:19882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19882)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1b399559c72437f7).

  <a id="reading-method-capi_1b399559c72437f7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L19814)

  **Result:** 0xFFFF if substr was not found in p or the index where it was found

  **Call shape [`pbuf_memfind`](../../docs/core_catalog/bindings/net.lm2#L19814):**

  ```lm2
  net.lwip\pbuf_memfind(input_p input_mem input_mem_len input_start_offset)
  ```

  **C implementation:** [pbuf.c:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1516)

  Source: [pbuf.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1503) · [pbuf.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-319) · [LMX adapter: net.lm2:19802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19802)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8966f2ef2ab887fb).

  <a id="reading-method-capi_8966f2ef2ab887fb"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L21891)

  **Call shape [`pbuf_put_at`](../../docs/core_catalog/bindings/net.lm2#L21891):**

  ```lm2
  net.lwip\pbuf_put_at(input_p input_offset input_data)
  ```

  **C implementation:** [pbuf.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1451)

  Source: [pbuf.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1441) · [pbuf.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-317) · [LMX adapter: net.lm2:21883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21883)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_25cc017e790a1539).

  <a id="reading-method-capi_25cc017e790a1539"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L21829)

  **Call shape [`pbuf_realloc`](../../docs/core_catalog/bindings/net.lm2#L21829):**

  ```lm2
  net.lwip\pbuf_realloc(input_p input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If the pbuf is ROM/REF, only the ->tot_len and ->len fields are adjusted.
  note: May not be called on a packet queue.

  note: Despite its name, pbuf_realloc cannot grow the size of a pbuf (chain).

  </details>

  **C implementation:** [pbuf.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-404)

  Source: [pbuf.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-387) · [pbuf.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-282) · [LMX adapter: net.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21821)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_302077756eac27ea).

  <a id="reading-method-capi_302077756eac27ea"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24058)

  **Call shape [`pbuf_ref`](../../docs/core_catalog/bindings/net.lm2#L24058):**

  ```lm2
  net.lwip\pbuf_ref(input_p)
  ```

  **C implementation:** [pbuf.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-833)

  Source: [pbuf.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-825) · [pbuf.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-292) · [LMX adapter: net.lm2:24042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24042)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_478c20fa9a67a479).

  <a id="reading-method-capi_478c20fa9a67a479"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L21878)

  **Result:** the pbuf in the queue where the offset is or NULL when the offset is too high

  **Call shape [`pbuf_skip`](../../docs/core_catalog/bindings/net.lm2#L21878):**

  ```lm2
  net.lwip\pbuf_skip(input_in input_in_offset input_out_offset)
  ```

  **C implementation:** [pbuf.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1218)

  Source: [pbuf.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1208) · [pbuf.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-304) · [LMX adapter: net.lm2:21868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21868)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79a5301de8ad5e33).

  <a id="reading-method-capi_79a5301de8ad5e33"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L21594)

  This method modifies a 'pbuf chain', so that its total length is smaller than 64K. The remainder of the original pbuf chain is stored in *rest. This function never creates new pbufs, but splits an existing chain in two parts. The tot_len of the modified packet queue will likely be smaller than 64K. 'packet queues' are not supported by this function.

  **Call shape [`pbuf_split_64k`](../../docs/core_catalog/bindings/net.lm2#L21594):**

  ```lm2
  net.lwip\pbuf_split_64k(input_p input_rest)
  ```

  **C implementation:** [pbuf.c:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1153)

  Source: [pbuf.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1141) · [pbuf.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-312) · [LMX adapter: net.lm2:21584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6b24b62f7330f10c).

  <a id="reading-method-capi_6b24b62f7330f10c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L19797)

  Find occurrence of substr with length substr_len in pbuf p, start at offset start_offset WARNING: in contrast to strstr(), this one does not stop at the first \0 in the pbuf/source string!

  **Result:** 0xFFFF if substr was not found in p or the index where it was found

  **Call shape [`pbuf_strstr`](../../docs/core_catalog/bindings/net.lm2#L19797):**

  ```lm2
  net.lwip\pbuf_strstr(input_p input_substr)
  ```

  **C implementation:** [pbuf.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1543)

  Source: [pbuf.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1531) · [pbuf.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-320) · [LMX adapter: net.lm2:19786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19786)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7f93c6095a920279).

  <a id="reading-method-capi_7f93c6095a920279"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21226)

  **Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

  **Call shape [`pbuf_take`](../../docs/core_catalog/bindings/net.lm2#L21226):**

  ```lm2
  net.lwip\pbuf_take(input_buf input_dataptr input_len)
  ```

  **C implementation:** [pbuf.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1236)

  Source: [pbuf.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1224) · [pbuf.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-302) · [LMX adapter: net.lm2:21216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21216)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_050ea0600c0429ae).

  <a id="reading-method-capi_050ea0600c0429ae"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21242)

  **Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

  **Call shape [`pbuf_take_at`](../../docs/core_catalog/bindings/net.lm2#L21242):**

  ```lm2
  net.lwip\pbuf_take_at(input_buf input_dataptr input_len input_offset)
  ```

  **C implementation:** [pbuf.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1280)

  Source: [pbuf.c:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1268) · [pbuf.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-303) · [LMX adapter: net.lm2:21231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21231)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a1c04e49e5046863).

  <a id="reading-method-capi_a1c04e49e5046863"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L19865)

  **Result:** byte at an offset into p [0..0xFF] OR negative if 'offset' >= p->tot_len

  **Call shape [`pbuf_try_get_at`](../../docs/core_catalog/bindings/net.lm2#L19865):**

  ```lm2
  net.lwip\pbuf_try_get_at(input_p input_offset)
  ```

  **C implementation:** [pbuf.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1429)

  Source: [pbuf.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-1420) · [pbuf.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fpbuf.h&lang=en#line-316) · [LMX adapter: net.lm2:19857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19857)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a245512420a255a9).

  <a id="reading-method-capi_a245512420a255a9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### ICMP control messages

ICMP handles control replies and reports problems delivering IP packets.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `inp`, `c`, `t`, `pointer` | P holds the original packet; inp is its receiving interface. C/t selects the ICMP response reason. Pointer identifies the offending field within the packet for Parameter Problem. |
| `str1`, `str2`, `len` | Stricmp compares two strings case-insensitively; strnicmp limits comparison to the first len characters. |

- [`net.icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21255)

  Send an icmpv6 'destination unreachable' packet.

  **Call shape [`icmp6_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21255):**

  ```lm2
  net.lwip\icmp6_dest_unreach(input_p input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost.

  </details>

  **C implementation:** [icmp6.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-220)

  Source: [icmp6.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-209) · [icmp6.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-57) · [LMX adapter: net.lm2:21247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21247)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e0f7e133891d07de).

  <a id="reading-method-capi_e0f7e133891d07de"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L21651)

  Process an input ICMPv6 message. Called by ip6_input.

  **Call shape [`icmp6_input`](../../docs/core_catalog/bindings/net.lm2#L21651):**

  ```lm2
  net.lwip\icmp6_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Will generate a reply for echo requests. Other messages are forwarded
  to nd6_input, or mld6_input.

  </details>

  **C implementation:** [icmp6.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-83)

  Source: [icmp6.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-73) · [icmp6.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-56) · [LMX adapter: net.lm2:21644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21644)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1dbae10803df6da4).

  <a id="reading-method-capi_1dbae10803df6da4"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21270)

  Send an icmpv6 'parameter problem' packet.

  **Call shape [`icmp6_param_problem`](../../docs/core_catalog/bindings/net.lm2#L21270):**

  ```lm2
  net.lwip\icmp6_param_problem(input_p input_c input_pointer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost and the calculated
  offset would be wrong (calculated against ip6_current_header()).

  </details>

  **C implementation:** [icmp6.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-292)

  Source: [icmp6.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-279) · [icmp6.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-62) · [LMX adapter: net.lm2:21260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21260)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_96278acbbd4cf6d3).

  <a id="reading-method-capi_96278acbbd4cf6d3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21283)

  Send an icmpv6 'time exceeded' packet.

  **Call shape [`icmp6_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21283):**

  ```lm2
  net.lwip\icmp6_time_exceeded(input_p input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function must be used only in direct response to a packet that is being
  received right now. Otherwise, address zones would be lost.

  </details>

  **C implementation:** [icmp6.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-252)

  Source: [icmp6.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv6%2Ficmp6.c&lang=en#line-241) · [icmp6.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp6.h&lang=en#line-59) · [LMX adapter: net.lm2:21275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21275)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4cae3309a27a2b12).

  <a id="reading-method-capi_4cae3309a27a2b12"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21313)

  Send an icmp 'destination unreachable' packet, called from ip_input() if the transport layer protocol is unknown and from udp_input() if the local port is not bound.

  **Call shape [`icmp_dest_unreach`](../../docs/core_catalog/bindings/net.lm2#L21313):**

  ```lm2
  net.lwip\icmp_dest_unreach(input_p input_t)
  ```

  **C implementation:** [icmp.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-309)

  Source: [icmp.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-299) · [icmp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=en#line-81) · [LMX adapter: net.lm2:21304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21304)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_69f73d57ce8bb236).

  <a id="reading-method-capi_69f73d57ce8bb236"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.icmp_input`](../../docs/core_catalog/bindings/net.lm2#L21658)

  Processes ICMP input packets, called from ip_input().

  **Call shape [`icmp_input`](../../docs/core_catalog/bindings/net.lm2#L21658):**

  ```lm2
  net.lwip\icmp_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Currently only processes icmp echo requests and sends
  out the echo response.

  </details>

  **C implementation:** [icmp.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-80)

  Source: [icmp.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-70) · [icmp.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=en#line-80) · [LMX adapter: net.lm2:21644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21644)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c30869c7733ea0ba).

  <a id="reading-method-capi_c30869c7733ea0ba"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21326)

  Send a 'time exceeded' packet, called from ip_forward() if TTL is 0.

  **Call shape [`icmp_time_exceeded`](../../docs/core_catalog/bindings/net.lm2#L21326):**

  ```lm2
  net.lwip\icmp_time_exceeded(input_p input_t)
  ```

  **C implementation:** [icmp.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-324)

  Source: [icmp.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fipv4%2Ficmp.c&lang=en#line-316) · [icmp.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ficmp.h&lang=en#line-82) · [LMX adapter: net.lm2:21318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21318)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_266640a1ab188ae2).

  <a id="reading-method-capi_266640a1ab188ae2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18746)

  This can be #defined to stricmp() or strcasecmp() depending on your platform

  **Call shape [`lwip_stricmp`](../../docs/core_catalog/bindings/net.lm2#L18746):**

  ```lm2
  net.lwip\lwip_stricmp(input_str1 input_str2)
  ```

  <a id="worked-capi_94ca03ca4947524c"></a>
  **LMX example · `lwip_stricmp`**

  Compare the host names Example.ORG and example.org ignoring ASCII case.

  ```lm2
  int:
      order := net.lwip\lwip_stricmp(host canonical), sameHost := order = 0
  ```

  Both names identify the same host.

  **C implementation:** [def.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-151)

  Source: [def.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-140) · [LMX adapter: net.lm2:18739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18739) · [def.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-141) · [LMX adapter: net.lm2:18739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18739)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_94ca03ca4947524c).

  <a id="reading-method-capi_94ca03ca4947524c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L18912)

  This can be #defined to strnicmp() or strncasecmp() depending on your platform

  **Call shape [`lwip_strnicmp`](../../docs/core_catalog/bindings/net.lm2#L18912):**

  ```lm2
  net.lwip\lwip_strnicmp(input_str1 input_str2 input_len)
  ```

  **C implementation:** [def.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fdef.c&lang=en#line-186)

  Source: [def.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-136) · [LMX adapter: net.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903) · [def.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fdef.h&lang=en#line-137) · [LMX adapter: net.lm2:18903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18903)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_77649a155705ca9a).

  <a id="reading-method-capi_77649a155705ca9a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
