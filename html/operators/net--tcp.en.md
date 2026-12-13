# TCP connections

TCP connections — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

TCP provides an ordered byte stream. A client connects and a server accepts through a listening endpoint; handlers then transfer data and acknowledge consumption. Closing and aborting a connection handle pending communication differently.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18701) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-tcp"></a>
## TCP connections

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb holds TCP connection state; allocator creates ALTCP layers. |
| `ipaddr`, `port`, `backlog` | Bind sets the local address/port; connect sets the remote address/port. Backlog limits connections awaiting acceptance. |
| `accept`, `connected`, `err` | Accept and connected are acceptance and connection-completion callbacks. In listen_with_backlog_and_err, err receives the error code. |

- [`net\altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24126)

  **Call shape [`altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24126):**

  ```lm2
  net\lwip\altcp_abort(input_conn)
  ```

  **C implementation:** [altcp.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-342)

  Source: [altcp.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-110) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122) · [altcp.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-113) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_167970078aaf6999).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:113 (lwip: altcp_abort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-113) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

- [`net\altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L20297)

  **Call shape [`altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L20297):**

  ```lm2
  net\lwip\altcp_accept(input_conn input_accept)
  ```

  **C implementation:** [altcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-225)

  Source: [altcp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-97) · [LMX adapter: net.lm2:20291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20291)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f020501eaabe05d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:97 (lwip: altcp_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-97) · [LMX adapter: net.lm2:20291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20291)

- [`net\altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20438)

  **Call shape [`altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20438):**

  ```lm2
  net\lwip\altcp_bind(input_conn input_ipaddr input_port)
  ```

  **C implementation:** [altcp.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-303)

  Source: [altcp.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-104) · [LMX adapter: net.lm2:20429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20429)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fdadd654df4e5d43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:104 (lwip: altcp_bind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-104) · [LMX adapter: net.lm2:20429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20429)

- [`net\altcp_close`](../../docs/core_catalog/bindings/net.lm2#L24076)

  **Call shape [`altcp_close`](../../docs/core_catalog/bindings/net.lm2#L24076):**

  ```lm2
  net\lwip\altcp_close(input_conn)
  ```

  **C implementation:** [altcp.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-354)

  Source: [altcp.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-114) · [LMX adapter: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24071)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2dcb09b6ef6eac08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:114 (lwip: altcp_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-114) · [LMX adapter: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24071)

- [`net\altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20454)

  **Call shape [`altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20454):**

  ```lm2
  net\lwip\altcp_connect(input_conn input_ipaddr input_port input_connected)
  ```

  **C implementation:** [altcp.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-316)

  Source: [altcp.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-105) · [LMX adapter: net.lm2:20443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20443)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_51a31c8238bd0213).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:105 (lwip: altcp_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-105) · [LMX adapter: net.lm2:20443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20443)

- [`net\altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20530)

  return conn for source code compatibility to tcp callback API only

  **Call shape [`altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20530):**

  ```lm2
  net\lwip\altcp_listen_with_backlog_and_err(input_conn input_backlog input_err)
  ```

  **C implementation:** [altcp.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-329)

  Source: [altcp.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-107) · [LMX adapter: net.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20520) · [altcp.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-108) · [LMX adapter: net.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20520)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1680056830f5a33b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:108 (lwip: altcp_listen_with_backlog_and_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-108) · [LMX adapter: net.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20520)

- [`net\altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23838)

  **Call shape [`altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23838):**

  ```lm2
  net\lwip\altcp_new(input_allocator)
  ```

  **C implementation:** [altcp.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-174)

  Source: [altcp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-92) · [LMX adapter: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23833)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b5bb4ba2351bcba2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:92 (lwip: altcp_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-92) · [LMX adapter: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23833)

- [`net\altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23843)

  **Call shape [`altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23843):**

  ```lm2
  net\lwip\altcp_new_ip6(input_allocator)
  ```

  **C implementation:** [altcp.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-164)

  Source: [altcp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-93) · [LMX adapter: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23833)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ced041dcf99e7942).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:93 (lwip: altcp_new_ip6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-93) · [LMX adapter: net.lm2:23833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23833)

- [`net\tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24614)

  **Call shape [`tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24614):**

  ```lm2
  net\lwip\tcp_abort(input_pcb)
  ```

  **C implementation:** [tcp.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-638)

  Source: [tcp.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-626) · [tcp.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-466) · [LMX adapter: net.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24610)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_921dcc2562d70518).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22663)

  **Call shape [`tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22663):**

  ```lm2
  net\lwip\tcp_accept(input_pcb input_accept)
  ```

  **C implementation:** [tcp.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2086)

  Source: [tcp.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2075) · [tcp.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-419) · [LMX adapter: net.lm2:22656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22656)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d2be99586b60472).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24619)

  **Call shape [`tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24619):**

  ```lm2
  net\lwip\tcp_backlog_accepted(input_pcb)
  ```

  **C implementation:** [tcp.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-317)

  Source: [tcp.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-307) · [tcp.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-449) · [LMX adapter: net.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24610)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_83a063b15dbf558e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22621)

  **Result:** ERR_USE if the port is already in use
  ERR_VAL if bind failed because the PCB is not in a valid state
  ERR_OK if bound

  **Call shape [`tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22621):**

  ```lm2
  net\lwip\tcp_bind(input_pcb input_ipaddr input_port)
  ```

  **C implementation:** [tcp.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-662)

  Source: [tcp.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-643) · [tcp.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-458) · [LMX adapter: net.lm2:22610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22610)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dddf693fb50c4884).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24600)

  **Result:** ERR_OK if connection has been closed
  another err_t if closing failed and pcb is not freed

  **Call shape [`tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24600):**

  ```lm2
  net\lwip\tcp_close(input_pcb)
  ```

  **C implementation:** [tcp.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-484)

  Source: [tcp.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-462) · [tcp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-470) · [LMX adapter: net.lm2:24594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24594)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79c1d9205fc4c646).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22640)

  **Result:** ERR_VAL if invalid arguments are given
  ERR_OK if connect request has been sent
  other err_t values if connect request couldn't be sent

  **Call shape [`tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22640):**

  ```lm2
  net\lwip\tcp_connect(input_pcb input_ipaddr input_port input_connected)
  ```

  **C implementation:** [tcp.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1071)

  Source: [tcp.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1041) · [tcp.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-461) · [LMX adapter: net.lm2:22626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22626)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79d6cadf5474cbf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22733)

  **Result:** tcp_pcb used for listening, consumes less memory.

  **Call shape [`tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22733):**

  ```lm2
  net\lwip\tcp_listen_with_backlog(input_pcb input_backlog)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The original tcp_pcb is freed. This function therefore has to be
  called like this:
  tpcb = tcp_listen_with_backlog(tpcb, backlog);

  </details>

  **C implementation:** [tcp.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-826)

  Source: [tcp.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-792) · [tcp.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-465) · [LMX adapter: net.lm2:22725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22725)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3c5bd93c93594f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22785)

  **Result:** tcp_pcb used for listening, consumes less memory.

  **Call shape [`tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22785):**

  ```lm2
  net\lwip\tcp_listen_with_backlog_and_err(input_pcb input_backlog input_err)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The original tcp_pcb is freed. This function therefore has to be
  called like this:
  tpcb = tcp_listen_with_backlog_and_err(tpcb, backlog, &err);

  </details>

  **C implementation:** [tcp.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-849)

  Source: [tcp.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-832) · [tcp.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-464) · [LMX adapter: net.lm2:22775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22775)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e7c9200156bce560).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23529)

  Application program's interface:

  **Result:** a new tcp_pcb that initially is in state CLOSED

  **Call shape [`tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23529):**

  ```lm2
  net\lwip\tcp_new()
  ```

  <a id="worked-capi_ed342546807edecb"></a>
  **LMX example · `tcp_new`**

  Save the address returned by `tcp_new` and check it before accessing the data.

  ```lm2
  @net\lwip\struct_tcp_pcb: address := net\lwip\tcp_new()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [tcp.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1953)

  Source: [tcp.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1937) · [tcp.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-410) · [LMX adapter: net.lm2:23522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23522)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed342546807edecb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `tpcb`, `ip_type`, `local`, `s` | Conn/pcb selects the connection; wrap takes an existing tpcb, and alloc takes address family ip_type. Local selects the local or remote address/port. S is the TCP state to format. |
| `arg`, `id` | Arg associates data with callbacks or extension slot id. Altcp_tcp_alloc does not use arg. |
| `err`, `poll`, `sent`, `interval` | Err/poll/sent installs error, periodic-service, and sent-byte-acknowledgment callbacks. Poll interval counts TCP coarse-timer ticks. |
| `idle`, `intvl`, `count` | Keepalive takes idle and intvl in milliseconds; count is the number of probes before declaring the connection lost. |
| `prio`, `shut_rx`, `shut_tx` | Prio sets PCB priority; shut_rx/shut_tx independently shut down reception and transmission. |
| `arg3`, `p`, `size` | In lwip_tcp_event, arg3 selects the event; p supplies the packet, size the acknowledged byte count, and err the event result code. |

- [`net\altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20424)

  **Call shape [`altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20424):**

  ```lm2
  net\lwip\altcp_arg(input_conn input_arg)
  ```

  **C implementation:** [altcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-213)

  Source: [altcp.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-96) · [LMX adapter: net.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20418)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0f97c9adcfdb664f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:96 (lwip: altcp_arg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-96) · [LMX adapter: net.lm2:20418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20418)

- [`net\altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L24067)

  **Call shape [`altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L24067):**

  ```lm2
  net\lwip\altcp_dbg_get_tcp_state(input_conn)
  ```

  **C implementation:** [altcp.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-524)

  Source: [altcp.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-139) · [LMX adapter: net.lm2:24062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24062)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_04a861666ad9b0a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:139 (lwip: altcp_dbg_get_tcp_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-139) · [LMX adapter: net.lm2:24062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24062)

- [`net\altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20308)

  **Call shape [`altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20308):**

  ```lm2
  net\lwip\altcp_err(input_conn input_err)
  ```

  **C implementation:** [altcp.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-277)

  Source: [altcp.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-101) · [LMX adapter: net.lm2:20302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20302)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f16ba25514e1c52c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:101 (lwip: altcp_err)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-101) · [LMX adapter: net.lm2:20302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20302)

- [`net\altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20372)

  **Call shape [`altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20372):**

  ```lm2
  net\lwip\altcp_get_ip(input_conn input_local)
  ```

  **C implementation:** [altcp.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-487)

  Source: [altcp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-130) · [LMX adapter: net.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20365)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7c2db486cf08a3d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:130 (lwip: altcp_get_ip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-130) · [LMX adapter: net.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20365)

- [`net\altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20383)

  **Call shape [`altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20383):**

  ```lm2
  net\lwip\altcp_get_port(input_conn input_local)
  ```

  **C implementation:** [altcp.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-496)

  Source: [altcp.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-131) · [LMX adapter: net.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20376)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8942f3793bee5799).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:131 (lwip: altcp_get_port)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-131) · [LMX adapter: net.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20376)

- [`net\altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L24131)

  **Call shape [`altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L24131):**

  ```lm2
  net\lwip\altcp_keepalive_disable(input_conn)
  ```

  **C implementation:** [altcp.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-506)

  Source: [altcp.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-134) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1ba2dc85393650ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:134 (lwip: altcp_keepalive_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-134) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

- [`net\altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20504)

  **Call shape [`altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20504):**

  ```lm2
  net\lwip\altcp_keepalive_enable(input_conn input_idle input_intvl input_count)
  ```

  **C implementation:** [altcp.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-514)

  Source: [altcp.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-135) · [LMX adapter: net.lm2:20494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20494)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79dea38efad403ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:135 (lwip: altcp_keepalive_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-135) · [LMX adapter: net.lm2:20494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20494)

- [`net\altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L24108)

  **Call shape [`altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L24108):**

  ```lm2
  net\lwip\altcp_mss(input_conn)
  ```

  **C implementation:** [altcp.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-406)

  Source: [altcp.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-120) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5a1247b9785f4a26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:120 (lwip: altcp_mss)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-120) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

- [`net\altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L24136)

  **Call shape [`altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L24136):**

  ```lm2
  net\lwip\altcp_nagle_disable(input_conn)
  ```

  **C implementation:** [altcp.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-441)

  Source: [altcp.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-123) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d8102c8048c13c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:123 (lwip: altcp_nagle_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-123) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

- [`net\altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L24090)

  **Call shape [`altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L24090):**

  ```lm2
  net\lwip\altcp_nagle_disabled(input_conn)
  ```

  **C implementation:** [altcp.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-457)

  Source: [altcp.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-125) · [LMX adapter: net.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24085)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_46f0d3c5cfa264c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:125 (lwip: altcp_nagle_disabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-125) · [LMX adapter: net.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24085)

- [`net\altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L24141)

  **Call shape [`altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L24141):**

  ```lm2
  net\lwip\altcp_nagle_enable(input_conn)
  ```

  **C implementation:** [altcp.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-449)

  Source: [altcp.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-124) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c2bc8e6992499cee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:124 (lwip: altcp_nagle_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-124) · [LMX adapter: net.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24122)

- [`net\altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20321)

  **Call shape [`altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20321):**

  ```lm2
  net\lwip\altcp_poll(input_conn input_poll input_interval)
  ```

  **C implementation:** [altcp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-261)

  Source: [altcp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-100) · [LMX adapter: net.lm2:20313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20313)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_63952b9367d7a40f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:100 (lwip: altcp_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-100) · [LMX adapter: net.lm2:20313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20313)

- [`net\altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20343)

  **Call shape [`altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20343):**

  ```lm2
  net\lwip\altcp_sent(input_conn input_sent)
  ```

  **C implementation:** [altcp.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-249)

  Source: [altcp.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-99) · [LMX adapter: net.lm2:20337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20337)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dadb840479cc1027).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:99 (lwip: altcp_sent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-99) · [LMX adapter: net.lm2:20337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20337)

- [`net\altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20515)

  **Call shape [`altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20515):**

  ```lm2
  net\lwip\altcp_setprio(input_conn input_prio)
  ```

  **C implementation:** [altcp.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-470)

  Source: [altcp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-127) · [LMX adapter: net.lm2:20509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20509)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9bfef7abf43a54bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:127 (lwip: altcp_setprio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-127) · [LMX adapter: net.lm2:20509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20509)

- [`net\altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20397)

  **Call shape [`altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20397):**

  ```lm2
  net\lwip\altcp_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  **C implementation:** [altcp.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-367)

  Source: [altcp.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-115) · [LMX adapter: net.lm2:20388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20388)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cfb052e9019c2c0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:115 (lwip: altcp_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-115) · [LMX adapter: net.lm2:20388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20388)

- [`net\altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L24113)

  **Call shape [`altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L24113):**

  ```lm2
  net\lwip\altcp_sndbuf(input_conn)
  ```

  **C implementation:** [altcp.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-419)

  Source: [altcp.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-121) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1f656585165371d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:121 (lwip: altcp_sndbuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-121) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

- [`net\altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L24118)

  **Call shape [`altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L24118):**

  ```lm2
  net\lwip\altcp_sndqueuelen(input_conn)
  ```

  <a id="worked-capi_bad06242905a6e43"></a>
  **LMX example · `altcp_sndqueuelen`**

  Collect the inputs of `altcp_sndqueuelen` in one method description.

  ```lm2
  ReadAltcpSndqueuelen:
      @net\lwip\struct_altcp_pcb: conn
      return: net\lwip\u16_t
      run:
          return: net\lwip\altcp_sndqueuelen(conn)
  ```

  Calling `run` yields a `u16_t` value that another method of the same input type can receive.

  **C implementation:** [altcp.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-432)

  Source: [altcp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-122) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bad06242905a6e43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:122 (lwip: altcp_sndqueuelen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-122) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

- [`net\altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19949)

  altcp_tcp allocator function fitting to `altcp_allocator_t` / `altcp_new`.

  **Call shape [`altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19949):**

  ```lm2
  net\lwip\altcp_tcp_alloc(input_arg input_ip_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  arg pointer is not used for TCP.

  </details>

  **C implementation:** [altcp_tcp.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-218)

  Source: [altcp_tcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-213) · [altcp_tcp.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=en#line-61) · [LMX adapter: net.lm2:19941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19941)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a0d65f43bbf912e9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24633)

  **Call shape [`altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24633):**

  ```lm2
  net\lwip\altcp_tcp_wrap(input_tpcb)
  ```

  **C implementation:** [altcp_tcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-225)

  Source: [altcp_tcp.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=en#line-64) · [LMX adapter: net.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24628)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e51a3601d56b689a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19917)

  **Call shape [`lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19917):**

  ```lm2
  net\lwip\lwip_tcp_event(input_arg input_pcb input_arg3 input_p input_size input_err)
  ```

  Source: [tcp.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-402) · [LMX adapter: net.lm2:19902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19902)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9706fc665dbc48fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22605)

  **Call shape [`tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22605):**

  ```lm2
  net\lwip\tcp_arg(input_pcb input_arg)
  ```

  **C implementation:** [tcp.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1997)

  Source: [tcp.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1986) · [tcp.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-414) · [LMX adapter: net.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22599)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2fe60f7cb5be5ca6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24624)

  **Call shape [`tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24624):**

  ```lm2
  net\lwip\tcp_backlog_delayed(input_pcb)
  ```

  **C implementation:** [tcp.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-294)

  Source: [tcp.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-283) · [tcp.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-448) · [LMX adapter: net.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24610)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f73c96ea6e68a8de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18963)

  Flags for "apiflags" parameter in tcp_write

  **Call shape [`tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18963):**

  ```lm2
  net\lwip\tcp_debug_state_str(input_s)
  ```

  **C implementation:** [tcp.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2364)

  Source: [tcpbase.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=en#line-72) · [LMX adapter: net.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18957) · [tcpbase.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=en#line-80) · [LMX adapter: net.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18957)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ee8c62a023e6f0af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22674)

  **Call shape [`tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22674):**

  ```lm2
  net\lwip\tcp_err(input_pcb input_err)
  ```

  **C implementation:** [tcp.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2066)

  Source: [tcp.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2049) · [tcp.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-418) · [LMX adapter: net.lm2:22668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22668)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_53e0eeedae030c18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23581)

  for compatibility with older implementation

  **Call shape [`tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23581):**

  ```lm2
  net\lwip\tcp_ext_arg_alloc_id()
  ```

  **C implementation:** [tcp.c:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2581)

  Source: [tcp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-484) · [LMX adapter: net.lm2:23570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23570) · [tcp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-488) · [LMX adapter: net.lm2:23570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23570)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e0a3063fa1672ab5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L20214)

  **Result:** data pointer at the given index

  **Call shape [`tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L20214):**

  ```lm2
  net\lwip\tcp_ext_arg_get(input_pcb input_id)
  ```

  **C implementation:** [tcp.c:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2641)

  Source: [tcp.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2633) · [tcp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-491) · [LMX adapter: net.lm2:20206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20206)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f04e05a435d854d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22770)

  **Call shape [`tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22770):**

  ```lm2
  net\lwip\tcp_ext_arg_set(input_pcb input_id input_arg)
  ```

  **C implementation:** [tcp.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2623)

  Source: [tcp.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2615) · [tcp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-490) · [LMX adapter: net.lm2:22762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22762)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2cfddc7b0fb2aec2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22687)

  **Call shape [`tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22687):**

  ```lm2
  net\lwip\tcp_poll(input_pcb input_poll input_interval)
  ```

  **C implementation:** [tcp.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2115)

  Source: [tcp.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-421) · [LMX adapter: net.lm2:22679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22679)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e175607d83e8ae11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22709)

  **Call shape [`tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22709):**

  ```lm2
  net\lwip\tcp_sent(input_pcb input_sent)
  ```

  **C implementation:** [tcp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2040)

  Source: [tcp.c:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2029) · [tcp.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-417) · [LMX adapter: net.lm2:22703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22703)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a7bb5ac05d45f76e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22743)

  **Call shape [`tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22743):**

  ```lm2
  net\lwip\tcp_setprio(input_pcb input_prio)
  ```

  **C implementation:** [tcp.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1648)

  Source: [tcp.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1640) · [tcp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-476) · [LMX adapter: net.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22737)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_459e094c3f7a434c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22578)

  **Result:** ERR_OK if shutdown succeeded (or the PCB has already been shut down)
  another err_t on error.

  **Call shape [`tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22578):**

  ```lm2
  net\lwip\tcp_shutdown(input_pcb input_shut_rx input_shut_tx)
  ```

  **C implementation:** [tcp.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-515)

  Source: [tcp.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-501) · [tcp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-471) · [LMX adapter: net.lm2:22568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22568)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3642fe0ea01851e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb selects the connection; recv installs the incoming-data callback. |
| `dataptr`, `len`, `apiflags` | Write queues len bytes from dataptr; apiflags controls copying and the more-data flag. Recved/tcp_recvd takes the number of bytes consumed by the application and releases receive-window space. |

- [`net\altcp_output`](../../docs/core_catalog/bindings/net.lm2#L24081)

  **Call shape [`altcp_output`](../../docs/core_catalog/bindings/net.lm2#L24081):**

  ```lm2
  net\lwip\altcp_output(input_conn)
  ```

  **C implementation:** [altcp.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-393)

  Source: [altcp.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-118) · [LMX adapter: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24071)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b346c0c084de2565).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:118 (lwip: altcp_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-118) · [LMX adapter: net.lm2:24071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24071)

- [`net\altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20332)

  **Call shape [`altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20332):**

  ```lm2
  net\lwip\altcp_recv(input_conn input_recv)
  ```

  **C implementation:** [altcp.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-237)

  Source: [altcp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-98) · [LMX adapter: net.lm2:20326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20326)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e316a7508634b75e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:98 (lwip: altcp_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-98) · [LMX adapter: net.lm2:20326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20326)

- [`net\altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20489)

  **Call shape [`altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20489):**

  ```lm2
  net\lwip\altcp_recved(input_conn input_len)
  ```

  **C implementation:** [altcp.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-291)

  Source: [altcp.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-103) · [LMX adapter: net.lm2:20483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20483)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3f201bac1556e16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:103 (lwip: altcp_recved)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-103) · [LMX adapter: net.lm2:20483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20483)

- [`net\altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20360)

  **Call shape [`altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20360):**

  ```lm2
  net\lwip\altcp_write(input_conn input_dataptr input_len input_apiflags)
  ```

  **C implementation:** [altcp.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-380)

  Source: [altcp.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-117) · [LMX adapter: net.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20348)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f11f601de3e57b6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [C source: altcp.h:117 (lwip: altcp_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-117) · [LMX adapter: net.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20348)

- [`net\netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20855)

  **Call shape [`netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20855):**

  ```lm2
  net\lwip\netconn_tcp_recvd(input_conn input_len)
  ```

  Source: [api.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-339) · [LMX adapter: net.lm2:20848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20848)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_41efdedaa1c19776).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24606)

  **Result:** ERR_OK if data has been sent or nothing to send
  another err_t on error

  **Call shape [`tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24606):**

  ```lm2
  net\lwip\tcp_output(input_pcb)
  ```

  <a id="worked-capi_d34d9d4475a2cdf1"></a>
  **LMX example · `tcp_output`**

  Call `tcp_output` once and compare the status with the one expected for this case.

  ```lm2
  net\lwip\err_t: observed := net\lwip\tcp_output(pcb)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [tcp_out.c:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-1241)

  Source: [tcp_out.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-1232) · [tcp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-478) · [LMX adapter: net.lm2:24594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24594)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d34d9d4475a2cdf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22698)

  **Call shape [`tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22698):**

  ```lm2
  net\lwip\tcp_recv(input_pcb input_recv)
  ```

  **C implementation:** [tcp.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2020)

  Source: [tcp.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2008) · [tcp.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-416) · [LMX adapter: net.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22692)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_121d8810588f7bc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22720)

  **Call shape [`tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22720):**

  ```lm2
  net\lwip\tcp_recved(input_pcb input_len)
  ```

  **C implementation:** [tcp.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-972)

  Source: [tcp.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-962) · [tcp.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-457) · [LMX adapter: net.lm2:22714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22714)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f6e28d3724b87d40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22563)

  **Result:** ERR_OK if enqueued, another err_t on error

  **Call shape [`tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22563):**

  ```lm2
  net\lwip\tcp_write(input_pcb input_dataptr input_len input_apiflags)
  ```

  **C implementation:** [tcp_out.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-393)

  Source: [tcp_out.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-353) · [tcp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-473) · [LMX adapter: net.lm2:22549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22549)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_200d2735f0353561).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function runs with ctx in the TCP/IP context; msg stores a prepared callback. Tcpip_init_done receives arg after stack initialization. |
| `pcb`, `id`, `callbacks` | Pcb and id select an extension-data slot; callbacks handle its lifecycle. |
| `p`, `inp`, `input_fn` | P is the incoming packet, inp its receiving interface; input_fn selects the packet handler. |
| `msecs`, `h`, `arg` | Timeout schedules h(arg) after msecs milliseconds; untimeout cancels by the same h/arg pair. |

- [`net\tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22757)

  **Call shape [`tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22757):**

  ```lm2
  net\lwip\tcp_ext_arg_set_callbacks(input_pcb input_id input_callbacks)
  ```

  **C implementation:** [tcp.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2604)

  Source: [tcp.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2595) · [tcp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-489) · [LMX adapter: net.lm2:22748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22748)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4c9c6a82ccf13d45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L23186)

  **Call shape [`tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L23186):**

  ```lm2
  net\lwip\tcpip_callback(input_function input_ctx)
  ```

  Source: [tcpip.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-83) · [LMX adapter: net.lm2:23179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23179)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_97c687909e454ebe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L23192)

  **Call shape [`tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L23192):**

  ```lm2
  net\lwip\tcpip_callback_wait(input_function input_ctx)
  ```

  Source: [tcpip.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-84) · [LMX adapter: net.lm2:23179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23179)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7eeb8d0175e69dcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24659)

  **Call shape [`tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24659):**

  ```lm2
  net\lwip\tcpip_callbackmsg_delete(input_msg)
  ```

  Source: [tcpip.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-91) · [LMX adapter: net.lm2:24654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24654)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b5450246626f5604).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L23209)

  **Call shape [`tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L23209):**

  ```lm2
  net\lwip\tcpip_callbackmsg_new(input_function input_ctx)
  ```

  Source: [tcpip.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-85) · [LMX adapter: net.lm2:23202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23202) · [tcpip.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-90) · [LMX adapter: net.lm2:23202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23202)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4ebf2366a2ed6f51).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24644)

  **Call shape [`tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24644):**

  ```lm2
  net\lwip\tcpip_callbackmsg_trycallback(input_msg)
  ```

  <a id="worked-capi_b1664999002c8d07"></a>
  **LMX example · `tcpip_callbackmsg_trycallback`**

  Call `tcpip_callbackmsg_trycallback` once and compare the status with the one expected for this case.

  ```lm2
  net\lwip\err_t: observed := net\lwip\tcpip_callbackmsg_trycallback(msg)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  Source: [tcpip.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-92) · [LMX adapter: net.lm2:24638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24638)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b1664999002c8d07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24650)

  **Call shape [`tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24650):**

  ```lm2
  net\lwip\tcpip_callbackmsg_trycallback_fromisr(input_msg)
  ```

  Source: [tcpip.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-93) · [LMX adapter: net.lm2:24638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24638)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c4b46606192038a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L23220)

  **Call shape [`tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L23220):**

  ```lm2
  net\lwip\tcpip_init(input_tcpip_init_done input_arg)
  ```

  Source: [tcpip.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-77) · [LMX adapter: net.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23214)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f68dc1be4a66a60b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L22054)

  **Call shape [`tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L22054):**

  ```lm2
  net\lwip\tcpip_inpkt(input_p input_inp input_input_fn)
  ```

  Source: [tcpip.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-79) · [LMX adapter: net.lm2:22045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22045)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_19b3ed0674de7be7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21989)

  **Call shape [`tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21989):**

  ```lm2
  net\lwip\tcpip_input(input_p input_inp)
  ```

  Source: [tcpip.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-80) · [LMX adapter: net.lm2:21948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21948)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bda3b1df7294631d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23494)

  **Call shape [`tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23494):**

  ```lm2
  net\lwip\tcpip_thread_poll_one()
  ```

  Source: [tcpip.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-105) · [LMX adapter: net.lm2:23489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23489)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9859ac853f6c40cc).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L23248)

  **Call shape [`tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L23248):**

  ```lm2
  net\lwip\tcpip_timeout(input_msecs input_h input_arg)
  ```

  Source: [tcpip.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-100) · [LMX adapter: net.lm2:23239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23239)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6f0ece683c4ee7c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L23198)

  **Call shape [`tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L23198):**

  ```lm2
  net\lwip\tcpip_try_callback(input_function input_ctx)
  ```

  Source: [tcpip.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-82) · [LMX adapter: net.lm2:23179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23179)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d9f2bd5d0cbf65b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L23162)

  **Call shape [`tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L23162):**

  ```lm2
  net\lwip\tcpip_untimeout(input_h input_arg)
  ```

  Source: [tcpip.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-101) · [LMX adapter: net.lm2:23155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23155)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f6bca1d424d8f75a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
