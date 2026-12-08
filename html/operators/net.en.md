# Network operations

Network operations — the Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP and Mbed TLS libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

Network communication includes addressing, connection or datagram setup, transfer and event handling. This page contains shared operations; TCP, sockets, HTTP and other large families have separate pages.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L26556) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3604) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18800) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8214) | Reliable packet delivery over UDP and connection management. |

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

- [`net\netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/net.lm2#L20946)

  **Call shape [`netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/net.lm2#L20946):**

  ```lm2
  net\lwip\netconn_recv_udp_raw_netbuf(input_conn input_new_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:335](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6728fa767630c70f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20960)

  **Call shape [`netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/net.lm2#L20960):**

  ```lm2
  net\lwip\netconn_recv_udp_raw_netbuf_flags(input_conn input_new_buf input_apiflags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:336](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_39fa1bc4a67904cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_bind`](../../docs/core_catalog/bindings/net.lm2#L22996)

  **Result:** lwIP error code.
  - ERR_OK. Successful. No error occurred.
  - ERR_USE. The specified ipaddr and port are already bound to by
  another UDP PCB.

  **Call shape [`udp_bind`](../../docs/core_catalog/bindings/net.lm2#L22996):**

  ```lm2
  net\lwip\udp_bind(input_pcb input_ipaddr input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-935)

  Source: [udp.c:914](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L914) · [udp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e96c949063a35562).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_connect`](../../docs/core_catalog/bindings/net.lm2#L23005)

  **Result:** lwIP error code

  ipaddr & port are expected to be in the same byte order as in the pcb.

  The udp pcb is bound to a random local port if not already bound.

  **Call shape [`udp_connect`](../../docs/core_catalog/bindings/net.lm2#L23005):**

  ```lm2
  net\lwip\udp_connect(input_pcb input_ipaddr input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1078)

  Source: [udp.c:1060](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1060) · [udp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f09cdadf09fb4ec6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24846)

  Print UDP header information for debug purposes.

  **Call shape [`udp_debug_print`](../../docs/core_catalog/bindings/net.lm2#L24846):**

  ```lm2
  net\lwip\udp_debug_print(input_udphdr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1311)

  Source: [udp.c:1305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1305) · [udp.h:182](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2bf2071efba9a608).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24866)

  **Call shape [`udp_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24866):**

  ```lm2
  net\lwip\udp_disconnect(input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1133)

  Source: [udp.c:1125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1125) · [udp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6c50bb06dc7e4bbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_input`](../../docs/core_catalog/bindings/net.lm2#L22222)

  The following functions are the lower layer interface to UDP.

  **Call shape [`udp_input`](../../docs/core_catalog/bindings/net.lm2#L22222):**

  ```lm2
  net\lwip\udp_input(input_p input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-194)

  Source: [udp.c:181](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L181) · [udp.h:162](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f0d4ff27fdfa45a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_recv`](../../docs/core_catalog/bindings/net.lm2#L23187)

  **Call shape [`udp_recv`](../../docs/core_catalog/bindings/net.lm2#L23187):**

  ```lm2
  net\lwip\udp_recv(input_pcb input_recv input_recv_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1165)

  Source: [udp.c:1155](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1155) · [udp.h:128](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e558485fcdcbeccc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_remove`](../../docs/core_catalog/bindings/net.lm2#L24872)

  **Call shape [`udp_remove`](../../docs/core_catalog/bindings/net.lm2#L24872):**

  ```lm2
  net\lwip\udp_remove(input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1186)

  Source: [udp.c:1176](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1176) · [udp.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e8ab36ff27849b98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_send`](../../docs/core_catalog/bindings/net.lm2#L23032)

  **Result:** lwIP error code.
  - ERR_OK. Successful. No error occurred.
  - ERR_MEM. Out of memory.
  - ERR_RTE. Could not find route to destination address.
  - ERR_VAL. No PCB or PCB is dual-stack
  - More errors could be returned by lower protocol layers.

  **Call shape [`udp_send`](../../docs/core_catalog/bindings/net.lm2#L23032):**

  ```lm2
  net\lwip\udp_send(input_pcb input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-470)

  Source: [udp.c:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L448) · [udp.h:138](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fba1e764bd9b8982).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_send_chksum`](../../docs/core_catalog/bindings/net.lm2#L23174)

  **Call shape [`udp_send_chksum`](../../docs/core_catalog/bindings/net.lm2#L23174):**

  ```lm2
  net\lwip\udp_send_chksum(input_pcb input_p input_have_chksum input_chksum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-488)

  Source: [udp.h:148](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e8cdb8831a351295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto`](../../docs/core_catalog/bindings/net.lm2#L23050)

  **Result:** lwIP error code (@see udp_send for possible error codes)

  **Call shape [`udp_sendto`](../../docs/core_catalog/bindings/net.lm2#L23050):**

  ```lm2
  net\lwip\udp_sendto(input_pcb input_p input_dst_ip input_dst_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-523)

  Source: [udp.c:504](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L504) · [udp.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_12c93c42cc5730e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_chksum`](../../docs/core_catalog/bindings/net.lm2#L23158)

  **Call shape [`udp_sendto_chksum`](../../docs/core_catalog/bindings/net.lm2#L23158):**

  ```lm2
  net\lwip\udp_sendto_chksum(input_pcb input_p input_dst_ip input_dst_port input_have_chksum input_chksum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-533)

  Source: [udp.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d5b6ee42e005a972).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if`](../../docs/core_catalog/bindings/net.lm2#L23138)

  **Result:** lwIP error code (@see udp_send for possible error codes)

  **Call shape [`udp_sendto_if`](../../docs/core_catalog/bindings/net.lm2#L23138):**

  ```lm2
  net\lwip\udp_sendto_if(input_pcb input_p input_dst_ip input_dst_port input_netif)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-627)

  Source: [udp.c:606](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L606) · [udp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_705dcf3a60ad77b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_chksum`](../../docs/core_catalog/bindings/net.lm2#L23073)

  Same as udp_sendto_if(), but with checksum

  **Call shape [`udp_sendto_if_chksum`](../../docs/core_catalog/bindings/net.lm2#L23073):**

  ```lm2
  net\lwip\udp_sendto_if_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-636)

  Source: [udp.c:634](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L634) · [udp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2d2902bc5ddf8dad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L23118)

  **Call shape [`udp_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L23118):**

  ```lm2
  net\lwip\udp_sendto_if_src(input_pcb input_p input_dst_ip input_dst_port input_netif input_src_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-702)

  Source: [udp.h:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_114f3e69e2b9cf65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/net.lm2#L23098)

  Same as udp_sendto_if_src(), but with checksum

  **Call shape [`udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/net.lm2#L23098):**

  ```lm2
  net\lwip\udp_sendto_if_src_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum input_src_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [udp.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-711)

  Source: [udp.c:709](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L709) · [udp.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e4081ea1c771b898).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

There are no arguments: udp_init prepares the UDP subsystem, and udp_new returns a new UDP PCB.

- [`net\udp_init`](../../docs/core_catalog/bindings/net.lm2#L23954)

  Initialize this module.

  **Call shape [`udp_init`](../../docs/core_catalog/bindings/net.lm2#L23954):**

  ```lm2
  net\lwip\udp_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [udp.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-87)

  Source: [udp.c:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L83) · [udp.h:165](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_01a3a4a6f191116d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\udp_new`](../../docs/core_catalog/bindings/net.lm2#L23721)

  The following functions is the application layer interface to the UDP code.

  **Call shape [`udp_new`](../../docs/core_catalog/bindings/net.lm2#L23721):**

  ```lm2
  net\lwip\udp_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [udp.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fudp.c&lang=en#line-1226)

  Source: [udp.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L117) · [udp.h:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L119)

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

- [`net\mcast_hops`](../../docs/core_catalog/bindings/net.lm2#L293)

  Set the Multicast Time to Live (ttl) for a multicast transmission. If the TTL is 0, packets will only be seen by sockets on the local machine, and only when multicast loopback is enabled.

  **Call shape [`apr_mcast_hops`](../../docs/core_catalog/bindings/net.lm2#L293):**

  ```lm2
  net\apr\mcast_hops(input_sock input_ttl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multicast.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-265)

  Source: [apr_network_io.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L917) · [apr_network_io.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_48b2b3ca93f52e41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_interface`](../../docs/core_catalog/bindings/net.lm2#L462)

  Set the Interface to be used for outgoing Multicast Transmissions.

  **Call shape [`apr_mcast_interface`](../../docs/core_catalog/bindings/net.lm2#L462):**

  ```lm2
  net\apr\mcast_interface(input_sock input_iface)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multicast.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-284)

  Source: [apr_network_io.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L936) · [apr_network_io.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dae6b0fe645c8d5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_join`](../../docs/core_catalog/bindings/net.lm2#L537)

  Join a Multicast Group

  **Call shape [`apr_mcast_join`](../../docs/core_catalog/bindings/net.lm2#L537):**

  ```lm2
  net\apr\mcast_join(input_sock input_join input_iface input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multicast.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-241)

  Source: [apr_network_io.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L888) · [apr_network_io.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8c5fc94e10bc8139).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_leave`](../../docs/core_catalog/bindings/net.lm2#L519)

  Leave a Multicast Group. All arguments must be the same as apr_mcast_join.

  **Call shape [`apr_mcast_leave`](../../docs/core_catalog/bindings/net.lm2#L519):**

  ```lm2
  net\apr\mcast_leave(input_sock input_addr input_iface input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multicast.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-253)

  Source: [apr_network_io.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L902) · [apr_network_io.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L912)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_98b532e76cbbeb59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\mcast_loopback`](../../docs/core_catalog/bindings/net.lm2#L280)

  Toggle IP Multicast Loopback

  **Call shape [`apr_mcast_loopback`](../../docs/core_catalog/bindings/net.lm2#L280):**

  ```lm2
  net\apr\mcast_loopback(input_sock input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multicast.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fmulticast.c&lang=en#line-274)

  Source: [apr_network_io.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L927) · [apr_network_io.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ba2ca022e9b87077).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\netconn_join_leave_group`](../../docs/core_catalog/bindings/net.lm2#L20874)

  **Call shape [`netconn_join_leave_group`](../../docs/core_catalog/bindings/net.lm2#L20874):**

  ```lm2
  net\lwip\netconn_join_leave_group(input_conn input_multiaddr input_netif_addr input_join_or_leave)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:354](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_077b6ee95632a86f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/net.lm2#L20911)

  **Call shape [`netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/net.lm2#L20911):**

  ```lm2
  net\lwip\netconn_join_leave_group_netif(input_conn input_multiaddr input_if_idx input_join_or_leave)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:356](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L356)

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

- [`net\altcp_tls_alloc`](../../docs/core_catalog/bindings/net.lm2#L20173)

  altcp_allocator_t / `altcp_new`. 'arg' must contain a struct altcp_tls_config *.

  **Call shape [`altcp_tls_alloc`](../../docs/core_catalog/bindings/net.lm2#L20173):**

  ```lm2
  net\lwip\altcp_tls_alloc(input_arg input_ip_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [altcp_alloc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=en#line-80)

  Source: [altcp_alloc.c:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_alloc.c#L77) · [altcp_tls.h:139](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ccbf318900e82b72).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_client`](../../docs/core_catalog/bindings/net.lm2#L20443)

  **Call shape [`altcp_tls_create_config_client`](../../docs/core_catalog/bindings/net.lm2#L20443):**

  ```lm2
  net\lwip\altcp_tls_create_config_client(input_cert input_cert_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L92) · [altcp_tls.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fcefb326e4b4cf56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/net.lm2#L20467)

  **Call shape [`altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/net.lm2#L20467):**

  ```lm2
  net\lwip\altcp_tls_create_config_client_2wayauth(input_ca input_ca_len input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L97) · [altcp_tls.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0829e8439f9b638c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_server`](../../docs/core_catalog/bindings/net.lm2#L25591)

  **Call shape [`altcp_tls_create_config_server`](../../docs/core_catalog/bindings/net.lm2#L25591):**

  ```lm2
  net\lwip\altcp_tls_create_config_server(input_cert_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L70) · [altcp_tls.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b6bf686c183d2aad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20488)

  altcp_tls_config_server_add_privkey_cert)

  **Call shape [`altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20488):**

  ```lm2
  net\lwip\altcp_tls_create_config_server_privkey_cert(input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L83) · [altcp_tls.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_39413472d0a59ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_init_session`](../../docs/core_catalog/bindings/net.lm2#L24347)

  **Call shape [`altcp_tls_init_session`](../../docs/core_catalog/bindings/net.lm2#L24347):**

  ```lm2
  net\lwip\altcp_tls_init_session(input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:164](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L164) · [altcp_tls.h:168](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0881a614d35461ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_new`](../../docs/core_catalog/bindings/net.lm2#L20800)

  This standard allocator function creates an altcp pcb for TLS over TCP

  **Call shape [`altcp_tls_new`](../../docs/core_catalog/bindings/net.lm2#L20800):**

  ```lm2
  net\lwip\altcp_tls_new(input_config input_ip_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [altcp_alloc.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_alloc.c&lang=en#line-61)

  Source: [altcp_alloc.c:58](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_alloc.c#L58) · [altcp_tls.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f6dab84e2a4e7cda).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_init`](../../docs/core_catalog/bindings/net.lm2#L26739)

  Initialize a context Just makes the context ready to be used or freed safely.

  **Call shape [`mbedtls_net_init`](../../docs/core_catalog/bindings/net.lm2#L26739):**

  ```lm2
  net\mbedtls\mbedtls_net_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-148)

  Source: [net_sockets.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L145) · [net_sockets.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L94)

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

- [`net\altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20775)

  **Call shape [`altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/net.lm2#L20775):**

  ```lm2
  net\lwip\altcp_tls_config_server_add_privkey_cert(input_config input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L75) · [altcp_tls.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d6f4dec4153c00cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L20753)

  **Call shape [`altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L20753):**

  ```lm2
  net\lwip\altcp_tls_configure_alpn_protocols(input_conf input_protos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L104) · [altcp_tls.h:111](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1eda2fe7a4e9d468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_set_session`](../../docs/core_catalog/bindings/net.lm2#L20689)

  **Call shape [`altcp_tls_set_session`](../../docs/core_catalog/bindings/net.lm2#L20689):**

  ```lm2
  net\lwip\altcp_tls_set_session(input_conn input_from)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:177](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L177) · [altcp_tls.h:182](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bd7fe033d1045c6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_set_block`](../../docs/core_catalog/bindings/net.lm2#L26711)

  Set the socket blocking

  **Result:** 0 if successful, or a non-zero error code

  **Call shape [`mbedtls_net_set_block`](../../docs/core_catalog/bindings/net.lm2#L26711):**

  ```lm2
  net\mbedtls\mbedtls_net_set_block(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-425)

  Source: [net_sockets.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L422) · [net_sockets.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d04b65ac68cfe7e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/net.lm2#L26718)

  Set the socket non-blocking

  **Result:** 0 if successful, or a non-zero error code

  **Call shape [`mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/net.lm2#L26718):**

  ```lm2
  net\mbedtls\mbedtls_net_set_nonblock(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-436)

  Source: [net_sockets.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L197) · [net_sockets.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L204)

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

- [`net\altcp_tls_context`](../../docs/core_catalog/bindings/net.lm2#L24282)

  **Call shape [`altcp_tls_context`](../../docs/core_catalog/bindings/net.lm2#L24282):**

  ```lm2
  net\lwip\altcp_tls_context(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L147) · [altcp_tls.h:151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d84052a48628292d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_wrap`](../../docs/core_catalog/bindings/net.lm2#L20787)

  **Call shape [`altcp_tls_wrap`](../../docs/core_catalog/bindings/net.lm2#L20787):**

  ```lm2
  net\lwip\altcp_tls_wrap(input_config input_inner_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L129) · [altcp_tls.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_feac1cc97b36d2fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_crypto_generate_key`](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_fcfea6b32cc1ad85)

  Generates a cryptography key in a cryptographically secure way.

  **Call form `cn_crypto_generate_key`:** C99 f() does not establish the argument contract

  **Implementation in header:** [cute_net.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5388)

  Source: [cute_net.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L287) · [cute_net.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_fcfea6b32cc1ad85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/net.lm2#L3915)

  Generates a cryptographically secure keypair, used for facilitating connect tokens.

  **Call shape [`cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/net.lm2#L3915):**

  ```lm2
  net\cute_net\cn_crypto_sign_keygen(input_public_key input_secret_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:5402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5402)

  Source: [cute_net.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L297) · [cute_net.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5fd95a1d11d639ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\mbedtls_net_accept`](../../docs/core_catalog/bindings/net.lm2#L26678)

  Accept a connection from a remote client

  **Result:** 0 if successful, or
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_BIND_FAILED,
  MBEDTLS_ERR_NET_ACCEPT_FAILED, or
  MBEDTLS_ERR_NET_BUFFER_TOO_SMALL if buf_size is too small,
  MBEDTLS_ERR_SSL_WANT_READ if bind_fd was set to
  non-blocking and accept() would block.

  **Call shape [`mbedtls_net_accept`](../../docs/core_catalog/bindings/net.lm2#L26678):**

  ```lm2
  net\mbedtls\mbedtls_net_accept(input_bind_ctx input_client_ctx input_client_ip input_buf_size input_cip_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-315)

  Source: [net_sockets.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L139) · [net_sockets.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a973079749e50d31).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_bind`](../../docs/core_catalog/bindings/net.lm2#L26638)

  Create a receiving socket on bind_ip:port in the chosen protocol. If bind_ip == NULL, all interfaces are bound.

  **Result:** 0 if successful, or one of:
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_UNKNOWN_HOST,
  MBEDTLS_ERR_NET_BIND_FAILED,
  MBEDTLS_ERR_NET_LISTEN_FAILED

  **Call shape [`mbedtls_net_bind`](../../docs/core_catalog/bindings/net.lm2#L26638):**

  ```lm2
  net\mbedtls\mbedtls_net_bind(input_ctx input_bind_ip input_port input_proto)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-203)

  Source: [net_sockets.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L200) · [net_sockets.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_debfc513d1a2f0f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_connect`](../../docs/core_catalog/bindings/net.lm2#L26656)

  Initiate a connection with host:port in the given protocol

  **Result:** 0 if successful, or one of:
  MBEDTLS_ERR_NET_SOCKET_FAILED,
  MBEDTLS_ERR_NET_UNKNOWN_HOST,
  MBEDTLS_ERR_NET_CONNECT_FAILED

  **Call shape [`mbedtls_net_connect`](../../docs/core_catalog/bindings/net.lm2#L26656):**

  ```lm2
  net\mbedtls\mbedtls_net_connect(input_ctx input_host input_port input_proto)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-156)

  Source: [net_sockets.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L153) · [net_sockets.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_42573b1194730912).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_poll`](../../docs/core_catalog/bindings/net.lm2#L26699)

  Check and wait for the context to be ready for read/write

  **Result:** Bitmask composed of MBEDTLS_NET_POLL_READ/WRITE
  on success or timeout, or a negative return code otherwise.

  **Call shape [`mbedtls_net_poll`](../../docs/core_catalog/bindings/net.lm2#L26699):**

  ```lm2
  net\mbedtls\mbedtls_net_poll(input_ctx input_rw input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-451)

  Source: [net_sockets.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L447) · [net_sockets.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_413f233c225db932).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_recv`](../../docs/core_catalog/bindings/net.lm2#L26598)

  Read at most 'len' characters. If no error occurs, the actual amount read is returned.

  **Result:** the number of bytes received,
  or a non-zero error code; with a non-blocking socket,
  MBEDTLS_ERR_SSL_WANT_READ indicates read() would block.

  **Call shape [`mbedtls_net_recv`](../../docs/core_catalog/bindings/net.lm2#L26598):**

  ```lm2
  net\mbedtls\mbedtls_net_recv(input_ctx input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-538)

  Source: [net_sockets.c:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L535) · [net_sockets.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d512b3e29e5dd99b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/net.lm2#L26619)

  Read at most 'len' characters, blocking for at most 'timeout' seconds. If no error occurs, the actual amount read is returned.

  **Result:** The number of bytes received if successful.
  MBEDTLS_ERR_SSL_TIMEOUT if the operation timed out.
  MBEDTLS_ERR_SSL_WANT_READ if interrupted by a signal.
  Another negative error code (MBEDTLS_ERR_NET_xxx)
  for other failures.

  **Call shape [`mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/net.lm2#L26619):**

  ```lm2
  net\mbedtls\mbedtls_net_recv_timeout(input_ctx input_buf input_len input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-579)

  Source: [net_sockets.c:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L576) · [net_sockets.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_70a01f87cb518a1c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_send`](../../docs/core_catalog/bindings/net.lm2#L26581)

  Write at most 'len' characters. If no error occurs, the actual amount written is returned.

  **Result:** the number of bytes sent,
  or a non-zero error code; with a non-blocking socket,
  MBEDTLS_ERR_SSL_WANT_WRITE indicates write() would block.

  **Call shape [`mbedtls_net_send`](../../docs/core_catalog/bindings/net.lm2#L26581):**

  ```lm2
  net\mbedtls\mbedtls_net_send(input_ctx input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-627)

  Source: [net_sockets.c:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L624) · [net_sockets.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5fbedf1fd49f124c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_usleep`](../../docs/core_catalog/bindings/net.lm2#L26749)

  Portable usleep helper

  **Call shape [`mbedtls_net_usleep`](../../docs/core_catalog/bindings/net.lm2#L26749):**

  ```lm2
  net\mbedtls\mbedtls_net_usleep(input_usec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-518)

  Source: [net_sockets.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L206) · [net_sockets.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_78e24bf05d300383).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conf` is an ALT TCP TLS configuration, `dest` is a saved TLS session, and `ctx` is an Mbed TLS network context. The corresponding free/close operation ends use of that object.

- [`net\altcp_tls_free_config`](../../docs/core_catalog/bindings/net.lm2#L24333)

  **Call shape [`altcp_tls_free_config`](../../docs/core_catalog/bindings/net.lm2#L24333):**

  ```lm2
  net\lwip\altcp_tls_free_config(input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L113) · [altcp_tls.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d2c8dc56eaa9a276).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_free_entropy`](../../docs/core_catalog/bindings/net.lm2#L23777)

  **Call shape [`altcp_tls_free_entropy`](../../docs/core_catalog/bindings/net.lm2#L23777):**

  ```lm2
  net\lwip\altcp_tls_free_entropy()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [altcp_tls.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L118) · [altcp_tls.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_761a3fc95ad5e325).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tls_free_session`](../../docs/core_catalog/bindings/net.lm2#L24342)

  **Call shape [`altcp_tls_free_session`](../../docs/core_catalog/bindings/net.lm2#L24342):**

  ```lm2
  net\lwip\altcp_tls_free_session(input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:184](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L184) · [altcp_tls.h:188](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f87be717a1d614d2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\mbedtls_net_close`](../../docs/core_catalog/bindings/net.lm2#L26727)

  Closes down the connection and free associated data

  **Call shape [`mbedtls_net_close`](../../docs/core_catalog/bindings/net.lm2#L26727):**

  ```lm2
  net\mbedtls\mbedtls_net_close(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-668)

  Source: [net_sockets.c:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L665) · [net_sockets.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad7d4e7f6446a0bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\mbedtls_net_free`](../../docs/core_catalog/bindings/net.lm2#L26733)

  Gracefully shutdown the connection and free associated data

  **Call shape [`mbedtls_net_free`](../../docs/core_catalog/bindings/net.lm2#L26733):**

  ```lm2
  net\mbedtls\mbedtls_net_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [net_sockets.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnet_sockets.c&lang=en#line-682)

  Source: [net_sockets.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/net_sockets.c#L679) · [net_sockets.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/net_sockets.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6007b5bdcced1ee3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `dest` | Conn is an active ALTCP TLS connection; get_session writes its session into dest. |
| `data`, `byte_count` | Random_bytes fills data with byte_count random bytes. |

- [`net\altcp_tls_get_session`](../../docs/core_catalog/bindings/net.lm2#L20678)

  **Call shape [`altcp_tls_get_session`](../../docs/core_catalog/bindings/net.lm2#L20678):**

  ```lm2
  net\lwip\altcp_tls_get_session(input_conn input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [altcp_tls.h:170](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L170) · [altcp_tls.h:175](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b1ba81215c310ac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\cn_crypto_random_bytes`](../../docs/core_catalog/bindings/net.lm2#L3809)

  Fills a buffer in a cryptographically secure way (i.e. a slow way).

  **Call shape [`cn_crypto_random_bytes`](../../docs/core_catalog/bindings/net.lm2#L3809):**

  ```lm2
  net\cute_net\cn_crypto_random_bytes(input_data input_byte_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:5396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5396)

  Source: [cute_net.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L292) · [cute_net.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L295)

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

- [`net\enet_crc32`](../../docs/core_catalog/bindings/net.lm2#L9174)

  **Call shape [`enet_crc32`](../../docs/core_catalog/bindings/net.lm2#L9174):**

  ```lm2
  net\enet\enet_crc32(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [packet.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-138)

  Source: [enet.h:565](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L565) · [packet.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/packet.c#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b3a8b3aa63ccd350).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_crc32](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L565)

- [`net\enet_protocol_command_size`](../../docs/core_catalog/bindings/net.lm2#L8531)

  **Call shape [`enet_protocol_command_size`](../../docs/core_catalog/bindings/net.lm2#L8531):**

  ```lm2
  net\enet\enet_protocol_command_size(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [protocol.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-30)

  Source: [enet.h:609](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L609) · [protocol.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/protocol.c#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b5516530af5164eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_protocol_command_size](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L609)

- [`net\enet_range_coder_compress`](../../docs/core_catalog/bindings/net.lm2#L9095)

  **Call shape [`enet_range_coder_compress`](../../docs/core_catalog/bindings/net.lm2#L9095):**

  ```lm2
  net\enet\enet_range_coder_compress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [compress.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-247)

  Source: [enet.h:606](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b2897c3dec76974c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_compress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L606)

- [`net\enet_range_coder_create`](../../docs/core_catalog/bindings/net.lm2#L9217)

  **Call shape [`enet_range_coder_create`](../../docs/core_catalog/bindings/net.lm2#L9217):**

  ```lm2
  net\enet\enet_range_coder_create()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [compress.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-49)

  Source: [enet.h:604](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_dec1cb83e989efbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L604)

- [`net\enet_range_coder_decompress`](../../docs/core_catalog/bindings/net.lm2#L9113)

  **Call shape [`enet_range_coder_decompress`](../../docs/core_catalog/bindings/net.lm2#L9113):**

  ```lm2
  net\enet\enet_range_coder_decompress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [compress.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-499)

  Source: [enet.h:607](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L607) · [compress.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/compress.c#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_4d9398543313e134).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_decompress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L607)

- [`net\enet_range_coder_destroy`](../../docs/core_catalog/bindings/net.lm2#L9239)

  **Call shape [`enet_range_coder_destroy`](../../docs/core_catalog/bindings/net.lm2#L9239):**

  ```lm2
  net\enet\enet_range_coder_destroy(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [compress.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-59)

  Source: [enet.h:605](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L605) · [compress.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/compress.c#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_b425c33a8661a454).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L605)

[All operator groups](../operators.en.md)
