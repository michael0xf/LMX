# Network operations

Network operations — the Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP and Mbed TLS libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

Network communication includes addressing, connection or datagram setup, transfer and event handling. This page contains shared operations; TCP, sockets, HTTP and other large families have separate pages.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L26399) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3662) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18701) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_enet.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8240) | Reliable packet delivery over UDP and connection management. |

## Related groups

- [CAN communication](net-can.en.md) — `net\can`.
- [Network service discovery](net-discovery.en.md) — `net\discovery`.
- [DNS name resolution](net-dns.en.md) — `net\dns`.
- [Network events](net-event.en.md) — `net\event`.
- [HTTP requests](net-http.en.md) — `net\http`.
- [Modbus communication](net-modbus.en.md) — `net\modbus`.
- [MQTT messaging](net-mqtt.en.md) — `net\mqtt`.
- [SSH connections](net-ssh.en.md) — `net\ssh`.
- [TLS connections](net-tls.en.md) — `net\tls`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Addresses and name resolution](net--address.en.md) | 84 |
| [Network interfaces and routing](net--interfaces.en.md) | 125 |
| [IP, ICMP and packets](net--ip.en.md) | 77 |
| [TCP connections](net--tcp.en.md) | 71 |
| [Sockets and connection operations](net--sockets.en.md) | 130 |
| [Peer communication](net--peer.en.md) | 62 |
| [Data transfers and requests](net--http-transfer.en.md) | 166 |
| [Buffers, timers and system services](net--runtime.en.md) | 89 |

## Contents

- [UDP datagrams](#purpose-udp)
- [Multicast and node groups](#purpose-multicast)
- [Secure connections](#purpose-tls)
- [Packet compression and checksums](#purpose-packet-coding)

<a id="purpose-udp"></a>
## UDP datagrams

Each send transmits a separate datagram; destination addresses and message boundaries remain explicit.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb` | The netconn connection or UDP PCB whose address and datagram handler are configured. |
| `p`, `new_buf`, `udphdr`, `inp`, `netif` | Send reads packet p; input takes p and receiving interface inp. Recv_netbuf returns a received packet through new_buf. Netif selects the sending interface; udphdr is the header to print. |
| `ipaddr`, `port`, `dst_ip`, `dst_port`, `src_ip` | Bind sets the local address/port; connect sets the recipient address/port. Sendto takes dst_ip/dst_port as its destination; src_ip explicitly selects the source address. |
| `recv`, `recv_arg`, `apiflags` | Recv installs a callback and its recv_arg user data. Apiflags controls netbuf reception, including whether to wait for data. |
| `have_chksum`, `chksum` | Have_chksum indicates that the payload checksum has already been computed; chksum supplies its value. |

- [`net\netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/net.lm2#L20742)

  **Call shape [`netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/net.lm2#L20742):**

  ```lm2
  net\lwip\netconn_recv_udp_raw_netbuf(input_conn input_new_buf)
  ```

  Source: [api.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-335) · [LMX adapter: net.lm2:20729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20729)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6728fa767630c70f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20757)

  **Call shape [`netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20757):**

  ```lm2
  net\lwip\netconn_recv_udp_raw_netbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Source: [api.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-336) · [LMX adapter: net.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20747)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_39fa1bc4a67904cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_bind`](../../docs/core_catalog/bindings/net.lm2#L22803)

  **Result:** lwIP error code.
  - ERR_OK. Successful. No error occurred.
  - ERR_USE. The specified ipaddr and port are already bound to by
  another UDP PCB.

  **Call shape [`udp_bind`](../../docs/core_catalog/bindings/net.lm2#L22803):**

  ```lm2
  net\lwip\udp_bind(input_pcb input_ipaddr input_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_disconnect()

  </details>

  **C implementation:** [udp.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-935)

  Source: [udp.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-914) · [udp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-122) · [LMX adapter: net.lm2:22790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22790)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e96c949063a35562).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_connect`](../../docs/core_catalog/bindings/net.lm2#L22812)

  **Result:** lwIP error code

  ipaddr & port are expected to be in the same byte order as in the pcb.

  The udp pcb is bound to a random local port if not already bound.

  **Call shape [`udp_connect`](../../docs/core_catalog/bindings/net.lm2#L22812):**

  ```lm2
  net\lwip\udp_connect(input_pcb input_ipaddr input_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_disconnect()

  </details>

  **C implementation:** [udp.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1078)

  Source: [udp.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1060) · [udp.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-125) · [LMX adapter: net.lm2:22790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22790)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f09cdadf09fb4ec6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24669)

  Print UDP header information for debug purposes.

  **Call shape [`udp_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24669):**

  ```lm2
  net\lwip\udp_debug_print(input_udphdr)
  ```

  <a id="worked-capi_2bf2071efba9a608"></a>
  **LMX example · `udp_debug_print`**

  Count calls to `udp_debug_print` while processing the next item.

  ```lm2
  if: hasItem
      net\lwip\udp_debug_print(udphdr)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [udp.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1311)

  Source: [udp.c:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1305) · [udp.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-182) · [LMX adapter: net.lm2:24664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24664)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2bf2071efba9a608).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24689)

  **Call shape [`udp_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24689):**

  ```lm2
  net\lwip\udp_disconnect(input_pcb)
  ```

  **C implementation:** [udp.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1133)

  Source: [udp.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1125) · [udp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-127) · [LMX adapter: net.lm2:24674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24674)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6c50bb06dc7e4bbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_input`](../../docs/core_catalog/bindings/net.lm2#L22028)

  The following functions are the lower layer interface to UDP.

  **Call shape [`udp_input`](../../docs/core_catalog/bindings/net.lm2#L22028):**

  ```lm2
  net\lwip\udp_input(input_p input_inp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Process an incoming UDP datagram.

  Given an incoming UDP datagram (as a chain of pbufs) this function
  finds a corresponding UDP PCB and hands over the pbuf to the pcbs
  recv function. If no pcb is found or the datagram is incorrect, the
  pbuf is freed.

  </details>

  **C implementation:** [udp.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-194)

  Source: [udp.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-181) · [udp.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-162) · [LMX adapter: net.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21993)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f0d4ff27fdfa45a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_recv`](../../docs/core_catalog/bindings/net.lm2#L22994)

  **Call shape [`udp_recv`](../../docs/core_catalog/bindings/net.lm2#L22994):**

  ```lm2
  net\lwip\udp_recv(input_pcb input_recv input_recv_arg)
  ```

  **C implementation:** [udp.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1165)

  Source: [udp.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1155) · [udp.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-128) · [LMX adapter: net.lm2:22986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22986)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e558485fcdcbeccc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_remove`](../../docs/core_catalog/bindings/net.lm2#L24695)

  **Call shape [`udp_remove`](../../docs/core_catalog/bindings/net.lm2#L24695):**

  ```lm2
  net\lwip\udp_remove(input_pcb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_new()

  </details>

  **C implementation:** [udp.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1186)

  Source: [udp.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1176) · [udp.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-121) · [LMX adapter: net.lm2:24674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24674)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e8ab36ff27849b98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_send`](../../docs/core_catalog/bindings/net.lm2#L22839)

  **Result:** lwIP error code.
  - ERR_OK. Successful. No error occurred.
  - ERR_MEM. Out of memory.
  - ERR_RTE. Could not find route to destination address.
  - ERR_VAL. No PCB or PCB is dual-stack
  - More errors could be returned by lower protocol layers.

  **Call shape [`udp_send`](../../docs/core_catalog/bindings/net.lm2#L22839):**

  ```lm2
  net\lwip\udp_send(input_pcb input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_disconnect() udp_sendto()

  </details>

  **C implementation:** [udp.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-470)

  Source: [udp.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-448) · [udp.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-138) · [LMX adapter: net.lm2:22828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22828)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fba1e764bd9b8982).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_send_chksum`](../../docs/core_catalog/bindings/net.lm2#L22981)

  **Call shape [`udp_send_chksum`](../../docs/core_catalog/bindings/net.lm2#L22981):**

  ```lm2
  net\lwip\udp_send_chksum(input_pcb input_p input_have_chksum input_chksum)
  ```

  **C implementation:** [udp.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-488)

  Source: [udp.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-148) · [LMX adapter: net.lm2:22970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22970)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e8cdb8831a351295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto`](../../docs/core_catalog/bindings/net.lm2#L22857)

  **Result:** lwIP error code (@see udp_send for possible error codes)

  **Call shape [`udp_sendto`](../../docs/core_catalog/bindings/net.lm2#L22857):**

  ```lm2
  net\lwip\udp_sendto(input_pcb input_p input_dst_ip input_dst_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_disconnect() udp_send()

  </details>

  **C implementation:** [udp.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-523)

  Source: [udp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-504) · [udp.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-136) · [LMX adapter: net.lm2:22844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22844)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_12c93c42cc5730e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_chksum`](../../docs/core_catalog/bindings/net.lm2#L22965)

  **Call shape [`udp_sendto_chksum`](../../docs/core_catalog/bindings/net.lm2#L22965):**

  ```lm2
  net\lwip\udp_sendto_chksum(input_pcb input_p input_dst_ip input_dst_port input_have_chksum input_chksum)
  ```

  **C implementation:** [udp.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-533)

  Source: [udp.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-145) · [LMX adapter: net.lm2:22950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22950)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d5b6ee42e005a972).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if`](../../docs/core_catalog/bindings/net.lm2#L22945)

  **Result:** lwIP error code (@see udp_send for possible error codes)

  **Call shape [`udp_sendto_if`](../../docs/core_catalog/bindings/net.lm2#L22945):**

  ```lm2
  net\lwip\udp_sendto_if(input_pcb input_p input_dst_ip input_dst_port input_netif)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: udp_disconnect() udp_send()

  </details>

  **C implementation:** [udp.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-627)

  Source: [udp.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-606) · [udp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-130) · [LMX adapter: net.lm2:22930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22930)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_705dcf3a60ad77b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_chksum`](../../docs/core_catalog/bindings/net.lm2#L22880)

  Same as udp_sendto_if(), but with checksum

  **Call shape [`udp_sendto_if_chksum`](../../docs/core_catalog/bindings/net.lm2#L22880):**

  ```lm2
  net\lwip\udp_sendto_if_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum)
  ```

  **C implementation:** [udp.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-636)

  Source: [udp.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-634) · [udp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-141) · [LMX adapter: net.lm2:22862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22862)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2d2902bc5ddf8dad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22925)

  **Call shape [`udp_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22925):**

  ```lm2
  net\lwip\udp_sendto_if_src(input_pcb input_p input_dst_ip input_dst_port input_netif input_src_ip)
  ```

  **C implementation:** [udp.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-702)

  Source: [udp.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-133) · [LMX adapter: net.lm2:22910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22910)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_114f3e69e2b9cf65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/net.lm2#L22905)

  Same as udp_sendto_if_src(), but with checksum

  **Call shape [`udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/net.lm2#L22905):**

  ```lm2
  net\lwip\udp_sendto_if_src_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum input_src_ip)
  ```

  **C implementation:** [udp.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-711)

  Source: [udp.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-709) · [udp.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-150) · [LMX adapter: net.lm2:22885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22885)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e4081ea1c771b898).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

There are no arguments: udp_init prepares the UDP subsystem, and udp_new returns a new UDP PCB.

- [`net\udp_init`](../../docs/core_catalog/bindings/net.lm2#L23771)

  Initialize this module.

  **Call shape [`udp_init`](../../docs/core_catalog/bindings/net.lm2#L23771):**

  ```lm2
  net\lwip\udp_init()
  ```

  **C implementation:** [udp.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-87)

  Source: [udp.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-83) · [udp.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-165) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_01a3a4a6f191116d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_new`](../../docs/core_catalog/bindings/net.lm2#L23538)

  The following functions is the application layer interface to the UDP code.

  **Call shape [`udp_new`](../../docs/core_catalog/bindings/net.lm2#L23538):**

  ```lm2
  net\lwip\udp_new()
  ```

  <a id="worked-capi_2e8dccff359f2ffa"></a>
  **LMX example · `udp_new`**

  Save the address returned by `udp_new` and check it before accessing the data.

  ```lm2
  @net\lwip\struct_udp_pcb: address := net\lwip\udp_new()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [udp.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1226)

  Source: [udp.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-117) · [LMX adapter: net.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23532) · [udp.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fudp.h&lang=en#line-119) · [LMX adapter: net.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23532)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2e8dccff359f2ffa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

<a id="purpose-multicast"></a>
## Multicast and node groups

Group membership determines which multicast messages an interface receives.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `conn` | The APR socket or netconn whose multicast behavior is configured. |
| `join`, `addr`, `multiaddr`, `source` | Join/addr/multiaddr selects the multicast group. Source restricts membership to a specified sender when supplied. |
| `iface`, `netif_addr`, `if_idx` | The membership interface, specified by its address or index. |
| `ttl`, `opt`, `join_or_leave` | Ttl limits packet hops; opt enables multicast loopback. Join_or_leave selects joining or leaving the group. |

- [`net\mcast_hops`](../../docs/core_catalog/bindings/net.lm2#L273)

  Set the Multicast Time to Live (ttl) for a multicast transmission. If the TTL is 0, packets will only be seen by sockets on the local machine, and only when multicast loopback is enabled.

  **Call shape [`apr_mcast_hops`](../../docs/core_catalog/bindings/net.lm2#L273):**

  ```lm2
  net\apr\mcast_hops(input_sock input_ttl)
  ```

  **C implementation:** [multicast.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-265)

  Source: [apr_network_io.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-917) · [LMX adapter: net.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-264) · [apr_network_io.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-924) · [LMX adapter: net.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_48b2b3ca93f52e41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_interface`](../../docs/core_catalog/bindings/net.lm2#L442)

  Set the Interface to be used for outgoing Multicast Transmissions.

  **Call shape [`apr_mcast_interface`](../../docs/core_catalog/bindings/net.lm2#L442):**

  ```lm2
  net\apr\mcast_interface(input_sock input_iface)
  ```

  **C implementation:** [multicast.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-284)

  Source: [apr_network_io.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-936) · [LMX adapter: net.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-434) · [apr_network_io.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-941) · [LMX adapter: net.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dae6b0fe645c8d5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_join`](../../docs/core_catalog/bindings/net.lm2#L517)

  Join a Multicast Group

  **Call shape [`apr_mcast_join`](../../docs/core_catalog/bindings/net.lm2#L517):**

  ```lm2
  net\apr\mcast_join(input_sock input_join input_iface input_source)
  ```

  **C implementation:** [multicast.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-241)

  Source: [apr_network_io.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-888) · [LMX adapter: net.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-503) · [apr_network_io.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-897) · [LMX adapter: net.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-503)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8c5fc94e10bc8139).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_leave`](../../docs/core_catalog/bindings/net.lm2#L499)

  Leave a Multicast Group. All arguments must be the same as apr_mcast_join.

  **Call shape [`apr_mcast_leave`](../../docs/core_catalog/bindings/net.lm2#L499):**

  ```lm2
  net\apr\mcast_leave(input_sock input_addr input_iface input_source)
  ```

  **C implementation:** [multicast.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-253)

  Source: [apr_network_io.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-902) · [LMX adapter: net.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-485) · [apr_network_io.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-912) · [LMX adapter: net.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-485)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_98b532e76cbbeb59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_loopback`](../../docs/core_catalog/bindings/net.lm2#L260)

  Toggle IP Multicast Loopback

  **Call shape [`apr_mcast_loopback`](../../docs/core_catalog/bindings/net.lm2#L260):**

  ```lm2
  net\apr\mcast_loopback(input_sock input_opt)
  ```

  <a id="worked-capi_ba2ca022e9b87077"></a>
  **LMX example · `apr_mcast_loopback`**

  Call `mcast_loopback` once and compare the status with the one expected for this case.

  ```lm2
  net\apr\apr_status_t: observed := net\apr\mcast_loopback(sock opt)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [multicast.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-274)

  Source: [apr_network_io.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-927) · [LMX adapter: net.lm2:252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-252) · [apr_network_io.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-932) · [LMX adapter: net.lm2:252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ba2ca022e9b87077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\netconn_join_leave_group`](../../docs/core_catalog/bindings/net.lm2#L20670)

  **Call shape [`netconn_join_leave_group`](../../docs/core_catalog/bindings/net.lm2#L20670):**

  ```lm2
  net\lwip\netconn_join_leave_group(input_conn input_multiaddr input_netif_addr input_join_or_leave)
  ```

  Source: [api.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-354) · [LMX adapter: net.lm2:20659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20659)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_077b6ee95632a86f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/net.lm2#L20707)

  **Call shape [`netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/net.lm2#L20707):**

  ```lm2
  net\lwip\netconn_join_leave_group_netif(input_conn input_multiaddr input_if_idx input_join_or_leave)
  ```

  Source: [api.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-356) · [LMX adapter: net.lm2:20696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20696)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5ff804526499c886).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

<a id="purpose-tls"></a>
## Secure connections

Secure-channel settings connect a transport with keys and peer verification.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `arg`, `config`, `ip_type` | Config is the prepared ALTCP TLS configuration; alloc receives it as arg. Ip_type selects IPv4/IPv6 for the new PCB. |
| `ca`, `ca_len`, `cert`, `cert_len` | Certificates and their byte lengths. In create_config_client, cert is a trusted CA; in variants with an own key, cert is the local certificate and ca holds trusted CAs. |
| `privkey`, `privkey_len`, `privkey_pass`, `privkey_pass_len` | Private-key data and length; an encrypted key password is a separate byte array with its length. |
| `cert_count`, `dest`, `ctx` | Cert_count sets the number of key/certificate pairs in a server configuration. Dest is the TLS session to initialize; ctx is the Mbed TLS network context to initialize. |

- [`net\altcp_tls_alloc`](../../docs/core_catalog/bindings/net.lm2#L19956)

  altcp_allocator_t / `altcp_new`. 'arg' must contain a struct altcp_tls_config *.

  **Call shape [`altcp_tls_alloc`](../../docs/core_catalog/bindings/net.lm2#L19956):**

  ```lm2
  net\lwip\altcp_tls_alloc(input_arg input_ip_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This standard allocator function creates an altcp pcb for
  TLS over TCP

  </details>

  **C implementation:** [altcp_alloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=en#line-80)

  Source: [altcp_alloc.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=en#line-77) · [altcp_tls.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-139) · [LMX adapter: net.lm2:19941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19941)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ccbf318900e82b72).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_client`](../../docs/core_catalog/bindings/net.lm2#L20227)

  **Call shape [`altcp_tls_create_config_client`](../../docs/core_catalog/bindings/net.lm2#L20227):**

  ```lm2
  net\lwip\altcp_tls_create_config_client(input_cert input_cert_len)
  ```

  Source: [altcp_tls.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-92) · [LMX adapter: net.lm2:20219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20219) · [altcp_tls.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-95) · [LMX adapter: net.lm2:20219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20219)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fcefb326e4b4cf56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/net.lm2#L20253)

  **Call shape [`altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/net.lm2#L20253):**

  ```lm2
  net\lwip\altcp_tls_create_config_client_2wayauth(input_ca input_ca_len input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Source: [altcp_tls.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-97) · [LMX adapter: net.lm2:20232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20232) · [altcp_tls.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-100) · [LMX adapter: net.lm2:20232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20232)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0829e8439f9b638c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_server`](../../docs/core_catalog/bindings/net.lm2#L25434)

  **Call shape [`altcp_tls_create_config_server`](../../docs/core_catalog/bindings/net.lm2#L25434):**

  ```lm2
  net\lwip\altcp_tls_create_config_server(input_cert_count)
  ```

  Source: [altcp_tls.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-70) · [LMX adapter: net.lm2:25429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25429) · [altcp_tls.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-73) · [LMX adapter: net.lm2:25429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25429)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b6bf686c183d2aad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20275)

  altcp_tls_config_server_add_privkey_cert)

  **Call shape [`altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20275):**

  ```lm2
  net\lwip\altcp_tls_create_config_server_privkey_cert(input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Source: [altcp_tls.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-83) · [LMX adapter: net.lm2:20258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20258) · [altcp_tls.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-88) · [LMX adapter: net.lm2:20258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20258)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_39413472d0a59ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_init_session`](../../docs/core_catalog/bindings/net.lm2#L24167)

  **Call shape [`altcp_tls_init_session`](../../docs/core_catalog/bindings/net.lm2#L24167):**

  ```lm2
  net\lwip\altcp_tls_init_session(input_dest)
  ```

  Source: [altcp_tls.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-164) · [LMX adapter: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24156) · [altcp_tls.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-168) · [LMX adapter: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24156)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0881a614d35461ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_new`](../../docs/core_catalog/bindings/net.lm2#L20595)

  This standard allocator function creates an altcp pcb for TLS over TCP

  **Call shape [`altcp_tls_new`](../../docs/core_catalog/bindings/net.lm2#L20595):**

  ```lm2
  net\lwip\altcp_tls_new(input_config input_ip_type)
  ```

  **C implementation:** [altcp_alloc.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=en#line-61)

  Source: [altcp_alloc.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=en#line-58) · [altcp_tls.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-134) · [LMX adapter: net.lm2:20586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20586)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f6dab84e2a4e7cda).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_init`](../../docs/core_catalog/bindings/net.lm2#L26582)

  Initialize a context Just makes the context ready to be used or freed safely.

  **Call shape [`mbedtls_net_init`](../../docs/core_catalog/bindings/net.lm2#L26582):**

  ```lm2
  net\mbedtls\mbedtls_net_init(input_ctx)
  ```

  <a id="worked-capi_8cd877f4e5b94e37"></a>
  **LMX example · `mbedtls_net_init`**

  Call `mbedtls_net_init` only after a settings change.

  ```lm2
  if: settingsChanged
      net\mbedtls\mbedtls_net_init(ctx)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  Initialize a context

  </details>

  **C implementation:** [net_sockets.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-148)

  Source: [net_sockets.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-145) · [net_sockets.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-94) · [LMX adapter: net.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8cd877f4e5b94e37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `config`, `conf`, `privkey`, `privkey_len`, `privkey_pass`, `privkey_pass_len`, `cert`, `cert_len` | Config/conf receives a private-key/certificate pair and an optional key password; associated lengths are byte counts. |
| `protos` | A NULL-terminated list of ALPN protocol names in preference order. |
| `conn`, `from` | Conn is the ALTCP TLS connection; from holds a saved session to resume. |
| `ctx` | The Mbed TLS network context to switch into blocking or nonblocking mode. |

- [`net\altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20567)

  **Call shape [`altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20567):**

  ```lm2
  net\lwip\altcp_tls_config_server_add_privkey_cert(input_config input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Source: [altcp_tls.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-75) · [LMX adapter: net.lm2:20548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20548) · [altcp_tls.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-78) · [LMX adapter: net.lm2:20548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20548)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d6f4dec4153c00cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L20543)

  **Call shape [`altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L20543):**

  ```lm2
  net\lwip\altcp_tls_configure_alpn_protocols(input_conf input_protos)
  ```

  Source: [altcp_tls.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-104) · [LMX adapter: net.lm2:20535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20535) · [altcp_tls.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-111) · [LMX adapter: net.lm2:20535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20535)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1eda2fe7a4e9d468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_set_session`](../../docs/core_catalog/bindings/net.lm2#L20478)

  **Call shape [`altcp_tls_set_session`](../../docs/core_catalog/bindings/net.lm2#L20478):**

  ```lm2
  net\lwip\altcp_tls_set_session(input_conn input_from)
  ```

  Source: [altcp_tls.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-177) · [LMX adapter: net.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20471) · [altcp_tls.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-182) · [LMX adapter: net.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20471)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bd7fe033d1045c6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_set_block`](../../docs/core_catalog/bindings/net.lm2#L26554)

  Set the socket blocking

  **Result:** 0 if successful, or a non-zero error code

  **Call shape [`mbedtls_net_set_block`](../../docs/core_catalog/bindings/net.lm2#L26554):**

  ```lm2
  net\mbedtls\mbedtls_net_set_block(input_ctx)
  ```

  <a id="worked-capi_8d04b65ac68cfe7e"></a>
  **LMX example · `mbedtls_net_set_block`**

  Check whether `mbedtls_net_set_block` succeeded.

  ```lm2
  int: status := net\mbedtls\mbedtls_net_set_block(ctx)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Set the socket blocking or non-blocking

  </details>

  **C implementation:** [net_sockets.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-425)

  Source: [net_sockets.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-422) · [net_sockets.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-188) · [LMX adapter: net.lm2:26547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26547)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d04b65ac68cfe7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/net.lm2#L26561)

  Set the socket non-blocking

  **Result:** 0 if successful, or a non-zero error code

  **Call shape [`mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/net.lm2#L26561):**

  ```lm2
  net\mbedtls\mbedtls_net_set_nonblock(input_ctx)
  ```

  **C implementation:** [net_sockets.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-436)

  Source: [net_sockets.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-197) · [LMX adapter: net.lm2:26547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26547) · [net_sockets.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-204) · [LMX adapter: net.lm2:26547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26547)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7828e60ef93aeca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `config`, `inner_pcb`, `ctx` | Conn/ctx selects the connection. Wrap creates a TLS layer configured by config over an existing inner_pcb. |
| `bind_ctx`, `client_ctx`, `client_ip`, `buf_size`, `cip_len` | Accept receives a connection from bind_ctx into client_ctx. Client_ip receives the client address, buf_size is its byte capacity, and cip_len receives the address length. |
| `bind_ip`, `host`, `port`, `proto` | Bind_ip selects a local address, host a remote peer; port is a port/service string, and proto selects TCP or UDP. |
| `buf`, `len` | Send reads len bytes from buf; recv writes at most len bytes into buf. A successful return value gives the actual transferred byte count. |
| `rw`, `timeout`, `usec` | Rw selects read/write readiness. Poll and recv_timeout use millisecond timeouts; net_usleep takes microseconds in usec. |
| `public_key`, `secret_key` | Output objects for a Cute Net signing-key pair; sign_keygen fills both. |

- [`net\altcp_tls_context`](../../docs/core_catalog/bindings/net.lm2#L24099)

  **Call shape [`altcp_tls_context`](../../docs/core_catalog/bindings/net.lm2#L24099):**

  ```lm2
  net\lwip\altcp_tls_context(input_conn)
  ```

  Source: [altcp_tls.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-147) · [LMX adapter: net.lm2:24094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24094) · [altcp_tls.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-151) · [LMX adapter: net.lm2:24094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24094)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d84052a48628292d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_wrap`](../../docs/core_catalog/bindings/net.lm2#L20581)

  **Call shape [`altcp_tls_wrap`](../../docs/core_catalog/bindings/net.lm2#L20581):**

  ```lm2
  net\lwip\altcp_tls_wrap(input_config input_inner_pcb)
  ```

  Source: [altcp_tls.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-129) · [LMX adapter: net.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20572) · [altcp_tls.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-132) · [LMX adapter: net.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20572)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_feac1cc97b36d2fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_crypto_generate_key`](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_fcfea6b32cc1ad85)

  Generates a cryptography key in a cryptographically secure way.

  **Call form `cn_crypto_generate_key`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_net.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5388) · [LMX description: bundles_extra_cute_net.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=en#line-180)

  Source: [cute_net.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-287) · [LMX description: bundles_extra_cute_net.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=en#line-180) · [cute_net.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-290) · [LMX description: bundles_extra_cute_net.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=en#line-180)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_fcfea6b32cc1ad85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/net.lm2#L3955)

  Generates a cryptographically secure keypair, used for facilitating connect tokens.

  **Call shape [`cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/net.lm2#L3955):**

  ```lm2
  net\cute_net\cn_crypto_sign_keygen(input_public_key input_secret_key)
  ```

  **Implementation in header:** [cute_net.h:5402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5402) · [LMX adapter: net.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3947)

  Source: [cute_net.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-297) · [LMX adapter: net.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3947) · [cute_net.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-300) · [LMX adapter: net.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3947)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5fd95a1d11d639ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\mbedtls_net_accept`](../../docs/core_catalog/bindings/net.lm2#L26521)

  Accept a connection from a remote client

  **Result:** 0 if successful, or
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_BIND_FAILED,
  MBEDTLS_ERR_NET_ACCEPT_FAILED, or
  MBEDTLS_ERR_NET_BUFFER_TOO_SMALL if buf_size is too small,
  MBEDTLS_ERR_SSL_WANT_READ if bind_fd was set to
  non-blocking and accept() would block.

  **Call shape [`mbedtls_net_accept`](../../docs/core_catalog/bindings/net.lm2#L26521):**

  ```lm2
  net\mbedtls\mbedtls_net_accept(input_bind_ctx input_client_ctx input_client_ip input_buf_size input_cip_len)
  ```

  **C implementation:** [net_sockets.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-315)

  Source: [net_sockets.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-139) · [LMX adapter: net.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26504) · [net_sockets.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-157) · [LMX adapter: net.lm2:26504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26504)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a973079749e50d31).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_bind`](../../docs/core_catalog/bindings/net.lm2#L26481)

  Create a receiving socket on bind_ip:port in the chosen protocol. If bind_ip == NULL, all interfaces are bound.

  **Result:** 0 if successful, or one of:
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_UNKNOWN_HOST,
  MBEDTLS_ERR_NET_BIND_FAILED,
  MBEDTLS_ERR_NET_LISTEN_FAILED

  **Call shape [`mbedtls_net_bind`](../../docs/core_catalog/bindings/net.lm2#L26481):**

  ```lm2
  net\mbedtls\mbedtls_net_bind(input_ctx input_bind_ip input_port input_proto)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a listening socket on bind_ip:port

  note: Regardless of the protocol, opens the sockets and binds it.
  In addition, make the socket listening if protocol is TCP.

  </details>

  **C implementation:** [net_sockets.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-203)

  Source: [net_sockets.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-200) · [net_sockets.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-119) · [LMX adapter: net.lm2:26467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_debfc513d1a2f0f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_connect`](../../docs/core_catalog/bindings/net.lm2#L26499)

  Initiate a connection with host:port in the given protocol

  **Result:** 0 if successful, or one of:
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_UNKNOWN_HOST,
  MBEDTLS_ERR_NET_CONNECT_FAILED

  **Call shape [`mbedtls_net_connect`](../../docs/core_catalog/bindings/net.lm2#L26499):**

  ```lm2
  net\mbedtls\mbedtls_net_connect(input_ctx input_host input_port input_proto)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initiate a TCP connection with host:port and the given protocol

  note: Sets the socket in connected mode even with UDP.

  </details>

  **C implementation:** [net_sockets.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-156)

  Source: [net_sockets.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-153) · [net_sockets.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-102) · [LMX adapter: net.lm2:26485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26485)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_42573b1194730912).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_poll`](../../docs/core_catalog/bindings/net.lm2#L26542)

  Check and wait for the context to be ready for read/write

  **Result:** Bitmask composed of MBEDTLS_NET_POLL_READ/WRITE
  on success or timeout, or a negative return code otherwise.

  **Call shape [`mbedtls_net_poll`](../../docs/core_catalog/bindings/net.lm2#L26542):**

  ```lm2
  net\mbedtls\mbedtls_net_poll(input_ctx input_rw input_timeout)
  ```

  <a id="worked-capi_413f233c225db932"></a>
  **LMX example · `mbedtls_net_poll`**

  Compare the result of `mbedtls_net_poll` with a reference value `expected` of the same type.

  ```lm2
  int: observed := net\mbedtls\mbedtls_net_poll(ctx rw timeout)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Check if data is available on the socket

  note: The current implementation of this function uses
  select() and returns an error if the file descriptor
  is `FD_SETSIZE` or greater.

  </details>

  **C implementation:** [net_sockets.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-451)

  Source: [net_sockets.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-447) · [net_sockets.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-161) · [LMX adapter: net.lm2:26526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26526)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_413f233c225db932).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_recv`](../../docs/core_catalog/bindings/net.lm2#L26441)

  Read at most 'len' characters. If no error occurs, the actual amount read is returned.

  **Result:** the number of bytes received,
  or a non-zero error code; with a non-blocking socket,
  MBEDTLS_ERR_SSL_WANT_READ indicates read() would block.

  **Call shape [`mbedtls_net_recv`](../../docs/core_catalog/bindings/net.lm2#L26441):**

  ```lm2
  net\mbedtls\mbedtls_net_recv(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read at most 'len' characters

  </details>

  **C implementation:** [net_sockets.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-538)

  Source: [net_sockets.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-535) · [net_sockets.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-216) · [LMX adapter: net.lm2:26429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26429)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d512b3e29e5dd99b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/net.lm2#L26462)

  Read at most 'len' characters, blocking for at most 'timeout' seconds. If no error occurs, the actual amount read is returned.

  **Result:** The number of bytes received if successful.
  MBEDTLS_ERR_SSL_TIMEOUT if the operation timed out.
  MBEDTLS_ERR_SSL_WANT_READ if interrupted by a signal.
  Another negative error code (MBEDTLS_ERR_NET_xxx)
  for other failures.

  **Call shape [`mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/net.lm2#L26462):**

  ```lm2
  net\mbedtls\mbedtls_net_recv_timeout(input_ctx input_buf input_len input_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read at most 'len' characters, blocking for at most 'timeout' ms

  note: The current implementation of this function uses
  select() and returns an error if the file descriptor
  is `FD_SETSIZE` or greater.

  note: This function will block (until data becomes available or
  timeout is reached) even if the socket is set to
  non-blocking. Handling timeouts with non-blocking reads
  requires a different strategy.

  </details>

  **C implementation:** [net_sockets.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-579)

  Source: [net_sockets.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-576) · [net_sockets.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-244) · [LMX adapter: net.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26446)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_70a01f87cb518a1c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_send`](../../docs/core_catalog/bindings/net.lm2#L26424)

  Write at most 'len' characters. If no error occurs, the actual amount written is returned.

  **Result:** the number of bytes sent,
  or a non-zero error code; with a non-blocking socket,
  MBEDTLS_ERR_SSL_WANT_WRITE indicates write() would block.

  **Call shape [`mbedtls_net_send`](../../docs/core_catalog/bindings/net.lm2#L26424):**

  ```lm2
  net\mbedtls\mbedtls_net_send(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write at most 'len' characters

  </details>

  **C implementation:** [net_sockets.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-627)

  Source: [net_sockets.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-624) · [net_sockets.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-230) · [LMX adapter: net.lm2:26412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5fbedf1fd49f124c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_usleep`](../../docs/core_catalog/bindings/net.lm2#L26592)

  Portable usleep helper

  **Call shape [`mbedtls_net_usleep`](../../docs/core_catalog/bindings/net.lm2#L26592):**

  ```lm2
  net\mbedtls\mbedtls_net_usleep(input_usec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Real amount of time slept will not be less than
  select()'s timeout granularity (typically, 10ms).

  </details>

  **C implementation:** [net_sockets.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-518)

  Source: [net_sockets.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-206) · [LMX adapter: net.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26587) · [net_sockets.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-214) · [LMX adapter: net.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26587)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_78e24bf05d300383).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conf` is an ALT TCP TLS configuration, `dest` is a saved TLS session, and `ctx` is an Mbed TLS network context. The corresponding free/close operation ends use of that object.

- [`net\altcp_tls_free_config`](../../docs/core_catalog/bindings/net.lm2#L24151)

  **Call shape [`altcp_tls_free_config`](../../docs/core_catalog/bindings/net.lm2#L24151):**

  ```lm2
  net\lwip\altcp_tls_free_config(input_conf)
  ```

  Source: [altcp_tls.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-113) · [LMX adapter: net.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24146) · [altcp_tls.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-116) · [LMX adapter: net.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24146)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d2c8dc56eaa9a276).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_free_entropy`](../../docs/core_catalog/bindings/net.lm2#L23594)

  **Call shape [`altcp_tls_free_entropy`](../../docs/core_catalog/bindings/net.lm2#L23594):**

  ```lm2
  net\lwip\altcp_tls_free_entropy()
  ```

  Source: [altcp_tls.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-118) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584) · [altcp_tls.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-127) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_761a3fc95ad5e325).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_free_session`](../../docs/core_catalog/bindings/net.lm2#L24161)

  **Call shape [`altcp_tls_free_session`](../../docs/core_catalog/bindings/net.lm2#L24161):**

  ```lm2
  net\lwip\altcp_tls_free_session(input_dest)
  ```

  Source: [altcp_tls.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-184) · [LMX adapter: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24156) · [altcp_tls.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-188) · [LMX adapter: net.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24156)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f87be717a1d614d2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_close`](../../docs/core_catalog/bindings/net.lm2#L26570)

  Closes down the connection and free associated data

  **Call shape [`mbedtls_net_close`](../../docs/core_catalog/bindings/net.lm2#L26570):**

  ```lm2
  net\mbedtls\mbedtls_net_close(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Close the connection

  note: This function frees and clears data associated with the
  context but does not free the memory pointed to by `ctx.`
  This memory is the responsibility of the caller.

  </details>

  **C implementation:** [net_sockets.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-668)

  Source: [net_sockets.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-665) · [net_sockets.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-273) · [LMX adapter: net.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad7d4e7f6446a0bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_free`](../../docs/core_catalog/bindings/net.lm2#L26576)

  Gracefully shutdown the connection and free associated data

  **Call shape [`mbedtls_net_free`](../../docs/core_catalog/bindings/net.lm2#L26576):**

  ```lm2
  net\mbedtls\mbedtls_net_free(input_ctx)
  ```

  <a id="worked-capi_6007b5bdcced1ee3"></a>
  **LMX example · `mbedtls_net_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net\mbedtls\mbedtls_net_free(ctx)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mbedtls_net_free`.

  <details>
  <summary>Details from the library documentation</summary>

  Gracefully close the connection

  note: This function frees and clears data associated with the
  context but does not free the memory pointed to by `ctx.`
  This memory is the responsibility of the caller.

  </details>

  **C implementation:** [net_sockets.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-682)

  Source: [net_sockets.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-679) · [net_sockets.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnet_sockets.h&lang=en#line-284) · [LMX adapter: net.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-26565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6007b5bdcced1ee3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `dest` | Conn is an active ALTCP TLS connection; get_session writes its session into dest. |
| `data`, `byte_count` | Random_bytes fills data with byte_count random bytes. |

- [`net\altcp_tls_get_session`](../../docs/core_catalog/bindings/net.lm2#L20467)

  **Call shape [`altcp_tls_get_session`](../../docs/core_catalog/bindings/net.lm2#L20467):**

  ```lm2
  net\lwip\altcp_tls_get_session(input_conn input_dest)
  ```

  Source: [altcp_tls.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-170) · [LMX adapter: net.lm2:20459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20459) · [altcp_tls.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tls.h&lang=en#line-175) · [LMX adapter: net.lm2:20459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20459)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b1ba81215c310ac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_crypto_random_bytes`](../../docs/core_catalog/bindings/net.lm2#L3838)

  Fills a buffer in a cryptographically secure way (i.e. a slow way).

  **Call shape [`cn_crypto_random_bytes`](../../docs/core_catalog/bindings/net.lm2#L3838):**

  ```lm2
  net\cute_net\cn_crypto_random_bytes(input_data input_byte_count)
  ```

  <a id="worked-capi_289e8abe792de50c"></a>
  **LMX example · `cn_crypto_random_bytes`**

  Count calls to `cn_crypto_random_bytes` while processing the next item.

  ```lm2
  if: hasItem
      net\cute_net\cn_crypto_random_bytes(data byte_count)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [cute_net.h:5396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5396) · [LMX adapter: net.lm2:3831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3831)

  Source: [cute_net.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-292) · [LMX adapter: net.lm2:3831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3831) · [cute_net.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-295) · [LMX adapter: net.lm2:3831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3831)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_289e8abe792de50c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

<a id="purpose-packet-coding"></a>
## Packet compression and checksums

Compression changes the representation of a transmitted block; a check value validates its contents.

| Arguments | Purpose and use |
| --- | --- |
| `context` | The range-coder context returned by create; compress/decompress uses it, and destroy releases it. |
| `buffers`, `bufferCount` | For crc32, buffers is the input ENetBuffer array and bufferCount is its element count. |
| `inBuffers`, `inBufferCount`, `inLimit`, `inData` | Compress reads inBufferCount input spans, up to inLimit bytes in total. Decompress reads contiguous inData of inLimit bytes. |
| `outData`, `outLimit` | Output storage and its byte capacity. Compress/decompress returns the written length. |
| `commandNumber` | The ENet command code whose protocol representation size is queried. |

- [`net\enet_crc32`](../../docs/core_catalog/bindings/net.lm2#L9184)

  **Call shape [`enet_crc32`](../../docs/core_catalog/bindings/net.lm2#L9184):**

  ```lm2
  net\enet\enet_crc32(input_arg1 input_arg2)
  ```

  **C implementation:** [packet.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-138)

  Source: [enet.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-565) · [LMX adapter: net.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9177) · [packet.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-138)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b3a8b3aa63ccd350).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:565 (enet: enet_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-565) · [LMX adapter: net.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9177)

- [`net\enet_protocol_command_size`](../../docs/core_catalog/bindings/net.lm2#L8527)

  **Call shape [`enet_protocol_command_size`](../../docs/core_catalog/bindings/net.lm2#L8527):**

  ```lm2
  net\enet\enet_protocol_command_size(input_arg1)
  ```

  <a id="worked-capi_b5516530af5164eb"></a>
  **LMX example · `enet_protocol_command_size`**

  Compare the result of `enet_protocol_command_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := net\enet\enet_protocol_command_size(inputEnetUint81)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [protocol.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-30)

  Source: [enet.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-609) · [LMX adapter: net.lm2:8522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8522) · [protocol.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b5516530af5164eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:609 (enet: enet_protocol_command_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-609) · [LMX adapter: net.lm2:8522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8522)

- [`net\enet_range_coder_compress`](../../docs/core_catalog/bindings/net.lm2#L9105)

  **Call shape [`enet_range_coder_compress`](../../docs/core_catalog/bindings/net.lm2#L9105):**

  ```lm2
  net\enet\enet_range_coder_compress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [compress.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-247)

  Source: [enet.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-606) · [LMX adapter: net.lm2:9089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9089)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b2897c3dec76974c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:606 (enet: enet_range_coder_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-606) · [LMX adapter: net.lm2:9089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9089)

- [`net\enet_range_coder_create`](../../docs/core_catalog/bindings/net.lm2#L9227)

  **Call shape [`enet_range_coder_create`](../../docs/core_catalog/bindings/net.lm2#L9227):**

  ```lm2
  net\enet\enet_range_coder_create()
  ```

  **C implementation:** [compress.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-49)

  Source: [enet.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-604) · [LMX adapter: net.lm2:9222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_dec1cb83e989efbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:604 (enet: enet_range_coder_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-604) · [LMX adapter: net.lm2:9222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9222)

- [`net\enet_range_coder_decompress`](../../docs/core_catalog/bindings/net.lm2#L9123)

  **Call shape [`enet_range_coder_decompress`](../../docs/core_catalog/bindings/net.lm2#L9123):**

  ```lm2
  net\enet\enet_range_coder_decompress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [compress.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-499)

  Source: [enet.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-607) · [LMX adapter: net.lm2:9110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9110) · [compress.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-499)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_4d9398543313e134).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:607 (enet: enet_range_coder_decompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-607) · [LMX adapter: net.lm2:9110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9110)

- [`net\enet_range_coder_destroy`](../../docs/core_catalog/bindings/net.lm2#L9249)

  **Call shape [`enet_range_coder_destroy`](../../docs/core_catalog/bindings/net.lm2#L9249):**

  ```lm2
  net\enet\enet_range_coder_destroy(input_arg1)
  ```

  **C implementation:** [compress.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-59)

  Source: [enet.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-605) · [LMX adapter: net.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9240) · [compress.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-59)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b425c33a8661a454).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:605 (enet: enet_range_coder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-605) · [LMX adapter: net.lm2:9240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9240)

[All operator groups](../operators.en.md)
