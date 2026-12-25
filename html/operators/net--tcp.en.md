# TCP connections

TCP connections — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

TCP provides an ordered byte stream. A client connects and a server accepts through a listening endpoint; handlers then transfer data and acknowledge consumption. Closing and aborting a connection handle pending communication differently.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18605) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-tcp"></a>
## TCP connections

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb holds TCP connection state; allocator creates ALTCP layers. |
| `ipaddr`, `port`, `backlog` | Bind sets the local address/port; connect sets the remote address/port. Backlog limits connections awaiting acceptance. |
| `accept`, `connected`, `err` | Accept and connected are acceptance and connection-completion callbacks. In listen_with_backlog_and_err, err receives the error code. |

- [`net.altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L23621)

  **Call shape [`altcp_abort`](../../docs/core_catalog/bindings/net.lm2#L23621):**

  ```lm2
  net.lwip\altcp_abort(input_conn)
  ```

  **C implementation:** [altcp.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-342)

  Source: [altcp.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-110) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23617) · [altcp.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-113) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23617)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_167970078aaf6999).

  <a id="reading-method-capi_167970078aaf6999"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L19990)

  **Call shape [`altcp_accept`](../../docs/core_catalog/bindings/net.lm2#L19990):**

  ```lm2
  net.lwip\altcp_accept(input_conn input_accept)
  ```

  **C implementation:** [altcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-225)

  Source: [altcp.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-97) · [LMX adapter: net.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19984)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4f020501eaabe05d).

  <a id="reading-method-capi_4f020501eaabe05d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20130)

  **Call shape [`altcp_bind`](../../docs/core_catalog/bindings/net.lm2#L20130):**

  ```lm2
  net.lwip\altcp_bind(input_conn input_ipaddr input_port)
  ```

  **C implementation:** [altcp.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-303)

  Source: [altcp.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-104) · [LMX adapter: net.lm2:20121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20121)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fdadd654df4e5d43).

  <a id="reading-method-capi_fdadd654df4e5d43"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_close`](../../docs/core_catalog/bindings/net.lm2#L23571)

  **Call shape [`altcp_close`](../../docs/core_catalog/bindings/net.lm2#L23571):**

  ```lm2
  net.lwip\altcp_close(input_conn)
  ```

  **C implementation:** [altcp.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-354)

  Source: [altcp.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-114) · [LMX adapter: net.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23566)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2dcb09b6ef6eac08).

  <a id="reading-method-capi_2dcb09b6ef6eac08"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20146)

  **Call shape [`altcp_connect`](../../docs/core_catalog/bindings/net.lm2#L20146):**

  ```lm2
  net.lwip\altcp_connect(input_conn input_ipaddr input_port input_connected)
  ```

  **C implementation:** [altcp.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-316)

  Source: [altcp.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-105) · [LMX adapter: net.lm2:20135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20135)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_51a31c8238bd0213).

  <a id="reading-method-capi_51a31c8238bd0213"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20220)

  return conn for source code compatibility to tcp callback API only

  **Call shape [`altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L20220):**

  ```lm2
  net.lwip\altcp_listen_with_backlog_and_err(input_conn input_backlog input_err)
  ```

  **C implementation:** [altcp.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-329)

  Source: [altcp.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-107) · [LMX adapter: net.lm2:20210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20210) · [altcp.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-108) · [LMX adapter: net.lm2:20210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1680056830f5a33b).

  <a id="reading-method-capi_1680056830f5a33b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23338)

  **Call shape [`altcp_new`](../../docs/core_catalog/bindings/net.lm2#L23338):**

  ```lm2
  net.lwip\altcp_new(input_allocator)
  ```

  **C implementation:** [altcp.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-174)

  Source: [altcp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-92) · [LMX adapter: net.lm2:23333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23333)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b5bb4ba2351bcba2).

  <a id="reading-method-capi_b5bb4ba2351bcba2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23343)

  **Call shape [`altcp_new_ip6`](../../docs/core_catalog/bindings/net.lm2#L23343):**

  ```lm2
  net.lwip\altcp_new_ip6(input_allocator)
  ```

  **C implementation:** [altcp.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-164)

  Source: [altcp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-93) · [LMX adapter: net.lm2:23333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23333)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ced041dcf99e7942).

  <a id="reading-method-capi_ced041dcf99e7942"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24107)

  **Call shape [`tcp_abort`](../../docs/core_catalog/bindings/net.lm2#L24107):**

  ```lm2
  net.lwip\tcp_abort(input_pcb)
  ```

  **C implementation:** [tcp.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-638)

  Source: [tcp.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-626) · [tcp.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-466) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_921dcc2562d70518).

  <a id="reading-method-capi_921dcc2562d70518"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22303)

  **Call shape [`tcp_accept`](../../docs/core_catalog/bindings/net.lm2#L22303):**

  ```lm2
  net.lwip\tcp_accept(input_pcb input_accept)
  ```

  **C implementation:** [tcp.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2086)

  Source: [tcp.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2075) · [tcp.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-419) · [LMX adapter: net.lm2:22296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22296)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d2be99586b60472).

  <a id="reading-method-capi_5d2be99586b60472"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24112)

  **Call shape [`tcp_backlog_accepted`](../../docs/core_catalog/bindings/net.lm2#L24112):**

  ```lm2
  net.lwip\tcp_backlog_accepted(input_pcb)
  ```

  **C implementation:** [tcp.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-317)

  Source: [tcp.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-307) · [tcp.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-449) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_83a063b15dbf558e).

  <a id="reading-method-capi_83a063b15dbf558e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22261)

  **Result:** ERR_USE if the port is already in use
  ERR_VAL if bind failed because the PCB is not in a valid state
  ERR_OK if bound

  **Call shape [`tcp_bind`](../../docs/core_catalog/bindings/net.lm2#L22261):**

  ```lm2
  net.lwip\tcp_bind(input_pcb input_ipaddr input_port)
  ```

  **C implementation:** [tcp.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-662)

  Source: [tcp.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-643) · [tcp.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-458) · [LMX adapter: net.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22250)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dddf693fb50c4884).

  <a id="reading-method-capi_dddf693fb50c4884"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24093)

  **Result:** ERR_OK if connection has been closed
  another err_t if closing failed and pcb is not freed

  **Call shape [`tcp_close`](../../docs/core_catalog/bindings/net.lm2#L24093):**

  ```lm2
  net.lwip\tcp_close(input_pcb)
  ```

  **C implementation:** [tcp.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-484)

  Source: [tcp.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-462) · [tcp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-470) · [LMX adapter: net.lm2:24087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24087)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79c1d9205fc4c646).

  <a id="reading-method-capi_79c1d9205fc4c646"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22280)

  **Result:** ERR_VAL if invalid arguments are given
  ERR_OK if connect request has been sent
  other err_t values if connect request couldn't be sent

  **Call shape [`tcp_connect`](../../docs/core_catalog/bindings/net.lm2#L22280):**

  ```lm2
  net.lwip\tcp_connect(input_pcb input_ipaddr input_port input_connected)
  ```

  **C implementation:** [tcp.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1071)

  Source: [tcp.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1041) · [tcp.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-461) · [LMX adapter: net.lm2:22266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22266)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79d6cadf5474cbf2).

  <a id="reading-method-capi_79d6cadf5474cbf2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22373)

  **Result:** tcp_pcb used for listening, consumes less memory.

  **Call shape [`tcp_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22373):**

  ```lm2
  net.lwip\tcp_listen_with_backlog(input_pcb input_backlog)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The original tcp_pcb is freed. This function therefore has to be
  called like this:
  tpcb = tcp_listen_with_backlog(tpcb, backlog);

  </details>

  **C implementation:** [tcp.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-826)

  Source: [tcp.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-792) · [tcp.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-465) · [LMX adapter: net.lm2:22365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22365)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3c5bd93c93594f9).

  <a id="reading-method-capi_b3c5bd93c93594f9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22425)

  **Result:** tcp_pcb used for listening, consumes less memory.

  **Call shape [`tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/net.lm2#L22425):**

  ```lm2
  net.lwip\tcp_listen_with_backlog_and_err(input_pcb input_backlog input_err)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The original tcp_pcb is freed. This function therefore has to be
  called like this:
  tpcb = tcp_listen_with_backlog_and_err(tpcb, backlog, &err);

  </details>

  **C implementation:** [tcp.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-849)

  Source: [tcp.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-832) · [tcp.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-464) · [LMX adapter: net.lm2:22415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22415)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e7c9200156bce560).

  <a id="reading-method-capi_e7c9200156bce560"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23059)

  Application program's interface:

  **Result:** a new tcp_pcb that initially is in state CLOSED

  **Call shape [`tcp_new`](../../docs/core_catalog/bindings/net.lm2#L23059):**

  ```lm2
  net.lwip\tcp_new()
  ```

  <a id="worked-capi_ed342546807edecb"></a>
  **LMX example · `tcp_new`**

  Save the address returned by `tcp_new` and check it before accessing the data.

  ```lm2
  address :@net.lwip\struct_tcp_pcb net.lwip\tcp_new()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [tcp.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1953)

  Source: [tcp.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1937) · [tcp.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-410) · [LMX adapter: net.lm2:23052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23052)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed342546807edecb).

  <a id="reading-method-capi_ed342546807edecb"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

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

- [`net.altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20116)

  **Call shape [`altcp_arg`](../../docs/core_catalog/bindings/net.lm2#L20116):**

  ```lm2
  net.lwip\altcp_arg(input_conn input_arg)
  ```

  **C implementation:** [altcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-213)

  Source: [altcp.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-96) · [LMX adapter: net.lm2:20110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20110)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0f97c9adcfdb664f).

  <a id="reading-method-capi_0f97c9adcfdb664f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L23562)

  **Call shape [`altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/net.lm2#L23562):**

  ```lm2
  net.lwip\altcp_dbg_get_tcp_state(input_conn)
  ```

  **C implementation:** [altcp.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-524)

  Source: [altcp.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-139) · [LMX adapter: net.lm2:23557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23557)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_04a861666ad9b0a6).

  <a id="reading-method-capi_04a861666ad9b0a6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20001)

  **Call shape [`altcp_err`](../../docs/core_catalog/bindings/net.lm2#L20001):**

  ```lm2
  net.lwip\altcp_err(input_conn input_err)
  ```

  **C implementation:** [altcp.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-277)

  Source: [altcp.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-101) · [LMX adapter: net.lm2:19995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19995)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f16ba25514e1c52c).

  <a id="reading-method-capi_f16ba25514e1c52c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20065)

  **Call shape [`altcp_get_ip`](../../docs/core_catalog/bindings/net.lm2#L20065):**

  ```lm2
  net.lwip\altcp_get_ip(input_conn input_local)
  ```

  **C implementation:** [altcp.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-487)

  Source: [altcp.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-130) · [LMX adapter: net.lm2:20058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20058)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7c2db486cf08a3d6).

  <a id="reading-method-capi_7c2db486cf08a3d6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20076)

  **Call shape [`altcp_get_port`](../../docs/core_catalog/bindings/net.lm2#L20076):**

  ```lm2
  net.lwip\altcp_get_port(input_conn input_local)
  ```

  **C implementation:** [altcp.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-496)

  Source: [altcp.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-131) · [LMX adapter: net.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8942f3793bee5799).

  <a id="reading-method-capi_8942f3793bee5799"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L23626)

  **Call shape [`altcp_keepalive_disable`](../../docs/core_catalog/bindings/net.lm2#L23626):**

  ```lm2
  net.lwip\altcp_keepalive_disable(input_conn)
  ```

  **C implementation:** [altcp.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-506)

  Source: [altcp.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-134) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23617)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1ba2dc85393650ee).

  <a id="reading-method-capi_1ba2dc85393650ee"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20194)

  **Call shape [`altcp_keepalive_enable`](../../docs/core_catalog/bindings/net.lm2#L20194):**

  ```lm2
  net.lwip\altcp_keepalive_enable(input_conn input_idle input_intvl input_count)
  ```

  **C implementation:** [altcp.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-514)

  Source: [altcp.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-135) · [LMX adapter: net.lm2:20186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20186)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_79dea38efad403ff).

  <a id="reading-method-capi_79dea38efad403ff"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L23603)

  **Call shape [`altcp_mss`](../../docs/core_catalog/bindings/net.lm2#L23603):**

  ```lm2
  net.lwip\altcp_mss(input_conn)
  ```

  **C implementation:** [altcp.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-406)

  Source: [altcp.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-120) · [LMX adapter: net.lm2:23598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23598)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5a1247b9785f4a26).

  <a id="reading-method-capi_5a1247b9785f4a26"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L23631)

  **Call shape [`altcp_nagle_disable`](../../docs/core_catalog/bindings/net.lm2#L23631):**

  ```lm2
  net.lwip\altcp_nagle_disable(input_conn)
  ```

  **C implementation:** [altcp.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-441)

  Source: [altcp.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-123) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23617)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5d8102c8048c13c5).

  <a id="reading-method-capi_5d8102c8048c13c5"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L23585)

  **Call shape [`altcp_nagle_disabled`](../../docs/core_catalog/bindings/net.lm2#L23585):**

  ```lm2
  net.lwip\altcp_nagle_disabled(input_conn)
  ```

  **C implementation:** [altcp.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-457)

  Source: [altcp.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-125) · [LMX adapter: net.lm2:23580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23580)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_46f0d3c5cfa264c9).

  <a id="reading-method-capi_46f0d3c5cfa264c9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L23636)

  **Call shape [`altcp_nagle_enable`](../../docs/core_catalog/bindings/net.lm2#L23636):**

  ```lm2
  net.lwip\altcp_nagle_enable(input_conn)
  ```

  **C implementation:** [altcp.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-449)

  Source: [altcp.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-124) · [LMX adapter: net.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23617)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c2bc8e6992499cee).

  <a id="reading-method-capi_c2bc8e6992499cee"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20014)

  **Call shape [`altcp_poll`](../../docs/core_catalog/bindings/net.lm2#L20014):**

  ```lm2
  net.lwip\altcp_poll(input_conn input_poll input_interval)
  ```

  **C implementation:** [altcp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-261)

  Source: [altcp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-100) · [LMX adapter: net.lm2:20006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20006)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_63952b9367d7a40f).

  <a id="reading-method-capi_63952b9367d7a40f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20036)

  **Call shape [`altcp_sent`](../../docs/core_catalog/bindings/net.lm2#L20036):**

  ```lm2
  net.lwip\altcp_sent(input_conn input_sent)
  ```

  **C implementation:** [altcp.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-249)

  Source: [altcp.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-99) · [LMX adapter: net.lm2:20030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20030)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dadb840479cc1027).

  <a id="reading-method-capi_dadb840479cc1027"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20205)

  **Call shape [`altcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L20205):**

  ```lm2
  net.lwip\altcp_setprio(input_conn input_prio)
  ```

  **C implementation:** [altcp.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-470)

  Source: [altcp.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-127) · [LMX adapter: net.lm2:20199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20199)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9bfef7abf43a54bc).

  <a id="reading-method-capi_9bfef7abf43a54bc"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20089)

  **Call shape [`altcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20089):**

  ```lm2
  net.lwip\altcp_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  **C implementation:** [altcp.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-367)

  Source: [altcp.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-115) · [LMX adapter: net.lm2:20081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20081)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cfb052e9019c2c0a).

  <a id="reading-method-capi_cfb052e9019c2c0a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L23608)

  **Call shape [`altcp_sndbuf`](../../docs/core_catalog/bindings/net.lm2#L23608):**

  ```lm2
  net.lwip\altcp_sndbuf(input_conn)
  ```

  **C implementation:** [altcp.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-419)

  Source: [altcp.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-121) · [LMX adapter: net.lm2:23598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23598)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1f656585165371d2).

  <a id="reading-method-capi_1f656585165371d2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L23613)

  **Call shape [`altcp_sndqueuelen`](../../docs/core_catalog/bindings/net.lm2#L23613):**

  ```lm2
  net.lwip\altcp_sndqueuelen(input_conn)
  ```

  <a id="worked-capi_bad06242905a6e43"></a>
  **LMX example · `altcp_sndqueuelen`**

  Collect the inputs of `altcp_sndqueuelen` in one method description.

  ```lm2
  ReadAltcpSndqueuelen:
      conn :@net.lwip\struct_altcp_pcb
      return: net.lwip\u16_t
      run:
          return: net.lwip\altcp_sndqueuelen(conn)
  ```

  Calling `run` yields a `u16_t` value that another method of the same input type can receive.

  **C implementation:** [altcp.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-432)

  Source: [altcp.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-122) · [LMX adapter: net.lm2:23598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23598)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bad06242905a6e43).

  <a id="reading-method-capi_bad06242905a6e43"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19645)

  altcp_tcp allocator function fitting to `altcp_allocator_t` / `altcp_new`.

  **Call shape [`altcp_tcp_alloc`](../../docs/core_catalog/bindings/net.lm2#L19645):**

  ```lm2
  net.lwip\altcp_tcp_alloc(input_arg input_ip_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  arg pointer is not used for TCP.

  </details>

  **C implementation:** [altcp_tcp.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-218)

  Source: [altcp_tcp.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-213) · [altcp_tcp.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=en#line-61) · [LMX adapter: net.lm2:19637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19637)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a0d65f43bbf912e9).

  <a id="reading-method-capi_a0d65f43bbf912e9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24126)

  **Call shape [`altcp_tcp_wrap`](../../docs/core_catalog/bindings/net.lm2#L24126):**

  ```lm2
  net.lwip\altcp_tcp_wrap(input_tpcb)
  ```

  **C implementation:** [altcp_tcp.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp_tcp.c&lang=en#line-225)

  Source: [altcp_tcp.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp_tcp.h&lang=en#line-64) · [LMX adapter: net.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24121)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e51a3601d56b689a).

  <a id="reading-method-capi_e51a3601d56b689a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19613)

  **Call shape [`lwip_tcp_event`](../../docs/core_catalog/bindings/net.lm2#L19613):**

  ```lm2
  net.lwip\lwip_tcp_event(input_arg input_pcb input_arg3 input_p input_size input_err)
  ```

  Source: [tcp.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-402) · [LMX adapter: net.lm2:19598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19598)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9706fc665dbc48fd).

  <a id="reading-method-capi_9706fc665dbc48fd"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22245)

  **Call shape [`tcp_arg`](../../docs/core_catalog/bindings/net.lm2#L22245):**

  ```lm2
  net.lwip\tcp_arg(input_pcb input_arg)
  ```

  **C implementation:** [tcp.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1997)

  Source: [tcp.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1986) · [tcp.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-414) · [LMX adapter: net.lm2:22239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22239)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2fe60f7cb5be5ca6).

  <a id="reading-method-capi_2fe60f7cb5be5ca6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24117)

  **Call shape [`tcp_backlog_delayed`](../../docs/core_catalog/bindings/net.lm2#L24117):**

  ```lm2
  net.lwip\tcp_backlog_delayed(input_pcb)
  ```

  **C implementation:** [tcp.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-294)

  Source: [tcp.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-283) · [tcp.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-448) · [LMX adapter: net.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f73c96ea6e68a8de).

  <a id="reading-method-capi_f73c96ea6e68a8de"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18757)

  Flags for "apiflags" parameter in tcp_write

  **Call shape [`tcp_debug_state_str`](../../docs/core_catalog/bindings/net.lm2#L18757):**

  ```lm2
  net.lwip\tcp_debug_state_str(input_s)
  ```

  **C implementation:** [tcp.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2364)

  Source: [tcpbase.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=en#line-72) · [LMX adapter: net.lm2:18751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18751) · [tcpbase.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpbase.h&lang=en#line-80) · [LMX adapter: net.lm2:18751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-18751)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ee8c62a023e6f0af).

  <a id="reading-method-capi_ee8c62a023e6f0af"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22314)

  **Call shape [`tcp_err`](../../docs/core_catalog/bindings/net.lm2#L22314):**

  ```lm2
  net.lwip\tcp_err(input_pcb input_err)
  ```

  **C implementation:** [tcp.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2066)

  Source: [tcp.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2049) · [tcp.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-418) · [LMX adapter: net.lm2:22308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22308)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_53e0eeedae030c18).

  <a id="reading-method-capi_53e0eeedae030c18"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23111)

  for compatibility with older implementation

  **Call shape [`tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/net.lm2#L23111):**

  ```lm2
  net.lwip\tcp_ext_arg_alloc_id()
  ```

  **C implementation:** [tcp.c:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2581)

  Source: [tcp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-484) · [LMX adapter: net.lm2:23100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23100) · [tcp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-488) · [LMX adapter: net.lm2:23100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23100)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e0a3063fa1672ab5).

  <a id="reading-method-capi_e0a3063fa1672ab5"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L19907)

  **Result:** data pointer at the given index

  **Call shape [`tcp_ext_arg_get`](../../docs/core_catalog/bindings/net.lm2#L19907):**

  ```lm2
  net.lwip\tcp_ext_arg_get(input_pcb input_id)
  ```

  **C implementation:** [tcp.c:2641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2641)

  Source: [tcp.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2633) · [tcp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-491) · [LMX adapter: net.lm2:19899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19899)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f04e05a435d854d5).

  <a id="reading-method-capi_f04e05a435d854d5"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22410)

  **Call shape [`tcp_ext_arg_set`](../../docs/core_catalog/bindings/net.lm2#L22410):**

  ```lm2
  net.lwip\tcp_ext_arg_set(input_pcb input_id input_arg)
  ```

  **C implementation:** [tcp.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2623)

  Source: [tcp.c:2615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2615) · [tcp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-490) · [LMX adapter: net.lm2:22402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22402)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2cfddc7b0fb2aec2).

  <a id="reading-method-capi_2cfddc7b0fb2aec2"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22327)

  **Call shape [`tcp_poll`](../../docs/core_catalog/bindings/net.lm2#L22327):**

  ```lm2
  net.lwip\tcp_poll(input_pcb input_poll input_interval)
  ```

  **C implementation:** [tcp.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2115)

  Source: [tcp.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-421) · [LMX adapter: net.lm2:22319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22319)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e175607d83e8ae11).

  <a id="reading-method-capi_e175607d83e8ae11"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22349)

  **Call shape [`tcp_sent`](../../docs/core_catalog/bindings/net.lm2#L22349):**

  ```lm2
  net.lwip\tcp_sent(input_pcb input_sent)
  ```

  **C implementation:** [tcp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2040)

  Source: [tcp.c:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2029) · [tcp.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-417) · [LMX adapter: net.lm2:22343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22343)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a7bb5ac05d45f76e).

  <a id="reading-method-capi_a7bb5ac05d45f76e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22383)

  **Call shape [`tcp_setprio`](../../docs/core_catalog/bindings/net.lm2#L22383):**

  ```lm2
  net.lwip\tcp_setprio(input_pcb input_prio)
  ```

  **C implementation:** [tcp.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1648)

  Source: [tcp.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-1640) · [tcp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-476) · [LMX adapter: net.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22377)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_459e094c3f7a434c).

  <a id="reading-method-capi_459e094c3f7a434c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22218)

  **Result:** ERR_OK if shutdown succeeded (or the PCB has already been shut down)
  another err_t on error.

  **Call shape [`tcp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22218):**

  ```lm2
  net.lwip\tcp_shutdown(input_pcb input_shut_rx input_shut_tx)
  ```

  **C implementation:** [tcp.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-515)

  Source: [tcp.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-501) · [tcp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-471) · [LMX adapter: net.lm2:22209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22209)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3642fe0ea01851e8).

  <a id="reading-method-capi_3642fe0ea01851e8"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb selects the connection; recv installs the incoming-data callback. |
| `dataptr`, `len`, `apiflags` | Write queues len bytes from dataptr; apiflags controls copying and the more-data flag. Recved/tcp_recvd takes the number of bytes consumed by the application and releases receive-window space. |

- [`net.altcp_output`](../../docs/core_catalog/bindings/net.lm2#L23576)

  **Call shape [`altcp_output`](../../docs/core_catalog/bindings/net.lm2#L23576):**

  ```lm2
  net.lwip\altcp_output(input_conn)
  ```

  **C implementation:** [altcp.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-393)

  Source: [altcp.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-118) · [LMX adapter: net.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23566)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b346c0c084de2565).

  <a id="reading-method-capi_b346c0c084de2565"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20025)

  **Call shape [`altcp_recv`](../../docs/core_catalog/bindings/net.lm2#L20025):**

  ```lm2
  net.lwip\altcp_recv(input_conn input_recv)
  ```

  **C implementation:** [altcp.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-237)

  Source: [altcp.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-98) · [LMX adapter: net.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20019)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e316a7508634b75e).

  <a id="reading-method-capi_e316a7508634b75e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20181)

  **Call shape [`altcp_recved`](../../docs/core_catalog/bindings/net.lm2#L20181):**

  ```lm2
  net.lwip\altcp_recved(input_conn input_len)
  ```

  **C implementation:** [altcp.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-291)

  Source: [altcp.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-103) · [LMX adapter: net.lm2:20175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20175)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3f201bac1556e16).

  <a id="reading-method-capi_b3f201bac1556e16"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20053)

  **Call shape [`altcp_write`](../../docs/core_catalog/bindings/net.lm2#L20053):**

  ```lm2
  net.lwip\altcp_write(input_conn input_dataptr input_len input_apiflags)
  ```

  **C implementation:** [altcp.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Faltcp.c&lang=en#line-380)

  Source: [altcp.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Faltcp.h&lang=en#line-117) · [LMX adapter: net.lm2:20041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20041)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f11f601de3e57b6c).

  <a id="reading-method-capi_f11f601de3e57b6c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20544)

  **Call shape [`netconn_tcp_recvd`](../../docs/core_catalog/bindings/net.lm2#L20544):**

  ```lm2
  net.lwip\netconn_tcp_recvd(input_conn input_len)
  ```

  Source: [api.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-339) · [LMX adapter: net.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20537)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_41efdedaa1c19776).

  <a id="reading-method-capi_41efdedaa1c19776"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24099)

  **Result:** ERR_OK if data has been sent or nothing to send
  another err_t on error

  **Call shape [`tcp_output`](../../docs/core_catalog/bindings/net.lm2#L24099):**

  ```lm2
  net.lwip\tcp_output(input_pcb)
  ```

  <a id="worked-capi_d34d9d4475a2cdf1"></a>
  **LMX example · `tcp_output`**

  Call `tcp_output` once and compare the status with the one expected for this case.

  ```lm2
  observed :net.lwip\err_t net.lwip\tcp_output(pcb)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [tcp_out.c:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-1241)

  Source: [tcp_out.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-1232) · [tcp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-478) · [LMX adapter: net.lm2:24087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24087)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d34d9d4475a2cdf1).

  <a id="reading-method-capi_d34d9d4475a2cdf1"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22338)

  **Call shape [`tcp_recv`](../../docs/core_catalog/bindings/net.lm2#L22338):**

  ```lm2
  net.lwip\tcp_recv(input_pcb input_recv)
  ```

  **C implementation:** [tcp.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2020)

  Source: [tcp.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2008) · [tcp.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-416) · [LMX adapter: net.lm2:22332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22332)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_121d8810588f7bc0).

  <a id="reading-method-capi_121d8810588f7bc0"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22360)

  **Call shape [`tcp_recved`](../../docs/core_catalog/bindings/net.lm2#L22360):**

  ```lm2
  net.lwip\tcp_recved(input_pcb input_len)
  ```

  **C implementation:** [tcp.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-972)

  Source: [tcp.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-962) · [tcp.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-457) · [LMX adapter: net.lm2:22354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22354)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f6e28d3724b87d40).

  <a id="reading-method-capi_f6e28d3724b87d40"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22204)

  **Result:** ERR_OK if enqueued, another err_t on error

  **Call shape [`tcp_write`](../../docs/core_catalog/bindings/net.lm2#L22204):**

  ```lm2
  net.lwip\tcp_write(input_pcb input_dataptr input_len input_apiflags)
  ```

  **C implementation:** [tcp_out.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-393)

  Source: [tcp_out.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp_out.c&lang=en#line-353) · [tcp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-473) · [LMX adapter: net.lm2:22190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22190)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_200d2735f0353561).

  <a id="reading-method-capi_200d2735f0353561"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function runs with ctx in the TCP/IP context; msg stores a prepared callback. Tcpip_init_done receives arg after stack initialization. |
| `pcb`, `id`, `callbacks` | Pcb and id select an extension-data slot; callbacks handle its lifecycle. |
| `p`, `inp`, `input_fn` | P is the incoming packet, inp its receiving interface; input_fn selects the packet handler. |
| `msecs`, `h`, `arg` | Timeout schedules h(arg) after msecs milliseconds; untimeout cancels by the same h/arg pair. |

- [`net.tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22397)

  **Call shape [`tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/net.lm2#L22397):**

  ```lm2
  net.lwip\tcp_ext_arg_set_callbacks(input_pcb input_id input_callbacks)
  ```

  **C implementation:** [tcp.c:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2604)

  Source: [tcp.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Ftcp.c&lang=en#line-2595) · [tcp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcp.h&lang=en#line-489) · [LMX adapter: net.lm2:22388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22388)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4c9c6a82ccf13d45).

  <a id="reading-method-capi_4c9c6a82ccf13d45"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L22826)

  **Call shape [`tcpip_callback`](../../docs/core_catalog/bindings/net.lm2#L22826):**

  ```lm2
  net.lwip\tcpip_callback(input_function input_ctx)
  ```

  Source: [tcpip.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-83) · [LMX adapter: net.lm2:22819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22819)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_97c687909e454ebe).

  <a id="reading-method-capi_97c687909e454ebe"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L22832)

  **Call shape [`tcpip_callback_wait`](../../docs/core_catalog/bindings/net.lm2#L22832):**

  ```lm2
  net.lwip\tcpip_callback_wait(input_function input_ctx)
  ```

  Source: [tcpip.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-84) · [LMX adapter: net.lm2:22819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22819)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7eeb8d0175e69dcc).

  <a id="reading-method-capi_7eeb8d0175e69dcc"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24152)

  **Call shape [`tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/net.lm2#L24152):**

  ```lm2
  net.lwip\tcpip_callbackmsg_delete(input_msg)
  ```

  Source: [tcpip.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-91) · [LMX adapter: net.lm2:24147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24147)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b5450246626f5604).

  <a id="reading-method-capi_b5450246626f5604"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L22849)

  **Call shape [`tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/net.lm2#L22849):**

  ```lm2
  net.lwip\tcpip_callbackmsg_new(input_function input_ctx)
  ```

  Source: [tcpip.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-85) · [LMX adapter: net.lm2:22842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22842) · [tcpip.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-90) · [LMX adapter: net.lm2:22842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22842)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4ebf2366a2ed6f51).

  <a id="reading-method-capi_4ebf2366a2ed6f51"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24137)

  **Call shape [`tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/net.lm2#L24137):**

  ```lm2
  net.lwip\tcpip_callbackmsg_trycallback(input_msg)
  ```

  <a id="worked-capi_b1664999002c8d07"></a>
  **LMX example · `tcpip_callbackmsg_trycallback`**

  Call `tcpip_callbackmsg_trycallback` once and compare the status with the one expected for this case.

  ```lm2
  observed :net.lwip\err_t net.lwip\tcpip_callbackmsg_trycallback(msg)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  Source: [tcpip.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-92) · [LMX adapter: net.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24131)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b1664999002c8d07).

  <a id="reading-method-capi_b1664999002c8d07"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24143)

  **Call shape [`tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/net.lm2#L24143):**

  ```lm2
  net.lwip\tcpip_callbackmsg_trycallback_fromisr(input_msg)
  ```

  Source: [tcpip.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-93) · [LMX adapter: net.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24131)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c4b46606192038a3).

  <a id="reading-method-capi_c4b46606192038a3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L22860)

  **Call shape [`tcpip_init`](../../docs/core_catalog/bindings/net.lm2#L22860):**

  ```lm2
  net.lwip\tcpip_init(input_tcpip_init_done input_arg)
  ```

  Source: [tcpip.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-77) · [LMX adapter: net.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22854)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f68dc1be4a66a60b).

  <a id="reading-method-capi_f68dc1be4a66a60b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L21705)

  **Call shape [`tcpip_inpkt`](../../docs/core_catalog/bindings/net.lm2#L21705):**

  ```lm2
  net.lwip\tcpip_inpkt(input_p input_inp input_input_fn)
  ```

  Source: [tcpip.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-79) · [LMX adapter: net.lm2:21696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21696)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_19b3ed0674de7be7).

  <a id="reading-method-capi_19b3ed0674de7be7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21640)

  **Call shape [`tcpip_input`](../../docs/core_catalog/bindings/net.lm2#L21640):**

  ```lm2
  net.lwip\tcpip_input(input_p input_inp)
  ```

  Source: [tcpip.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-80) · [LMX adapter: net.lm2:21599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-21599)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bda3b1df7294631d).

  <a id="reading-method-capi_bda3b1df7294631d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23024)

  **Call shape [`tcpip_thread_poll_one`](../../docs/core_catalog/bindings/net.lm2#L23024):**

  ```lm2
  net.lwip\tcpip_thread_poll_one()
  ```

  Source: [tcpip.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-105) · [LMX adapter: net.lm2:23019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23019)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_9859ac853f6c40cc).

  <a id="reading-method-capi_9859ac853f6c40cc"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L22888)

  **Call shape [`tcpip_timeout`](../../docs/core_catalog/bindings/net.lm2#L22888):**

  ```lm2
  net.lwip\tcpip_timeout(input_msecs input_h input_arg)
  ```

  Source: [tcpip.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-100) · [LMX adapter: net.lm2:22879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22879)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6f0ece683c4ee7c7).

  <a id="reading-method-capi_6f0ece683c4ee7c7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L22838)

  **Call shape [`tcpip_try_callback`](../../docs/core_catalog/bindings/net.lm2#L22838):**

  ```lm2
  net.lwip\tcpip_try_callback(input_function input_ctx)
  ```

  Source: [tcpip.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-82) · [LMX adapter: net.lm2:22819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22819)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d9f2bd5d0cbf65b7).

  <a id="reading-method-capi_d9f2bd5d0cbf65b7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L22802)

  **Call shape [`tcpip_untimeout`](../../docs/core_catalog/bindings/net.lm2#L22802):**

  ```lm2
  net.lwip\tcpip_untimeout(input_h input_arg)
  ```

  Source: [tcpip.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Ftcpip.h&lang=en#line-101) · [LMX adapter: net.lm2:22795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22795)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f6bca1d424d8f75a).

  <a id="reading-method-capi_f6bca1d424d8f75a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
