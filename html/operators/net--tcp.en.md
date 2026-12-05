# TCP connections

TCP connections — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

TCP provides an ordered byte stream. A client connects and a server accepts through a listening endpoint; handlers then transfer data and acknowledge consumption. Closing and aborting a connection handle pending communication differently.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-tcp"></a>
## TCP connections

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `allocator` | Conn/pcb holds TCP connection state; allocator creates ALTCP layers. |
| `ipaddr`, `port`, `backlog` | Bind sets the local address/port; connect sets the remote address/port. Backlog limits connections awaiting acceptance. |
| `accept`, `connected`, `err` | Accept and connected are acceptance and connection-completion callbacks. In listen_with_backlog_and_err, err receives the error code. |

- [`net\altcp_abort`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4569)
- [`net\altcp_accept`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4581)
- [`net\altcp_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4607)
- [`net\altcp_close`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4621)
- [`net\altcp_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4633)
- [`net\altcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4741)
- [`net\altcp_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4803)
- [`net\altcp_new_ip6`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4815)
- [`net\tcp_abort`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10060)
- [`net\tcp_accept`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10072)
- [`net\tcp_backlog_accepted`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10098)
- [`net\tcp_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10122)
- [`net\tcp_close`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10149)
- [`net\tcp_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10161)
- [`net\tcp_listen_with_backlog`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10253)
- [`net\tcp_listen_with_backlog_and_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10266)
- [`net\tcp_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10280)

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

- [`net\altcp_arg`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4594)
- [`net\altcp_dbg_get_tcp_state`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4648)
- [`net\altcp_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4660)
- [`net\altcp_get_ip`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4673)
- [`net\altcp_get_port`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4686)
- [`net\altcp_keepalive_disable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4714)
- [`net\altcp_keepalive_enable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4726)
- [`net\altcp_mss`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4755)
- [`net\altcp_nagle_disable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4767)
- [`net\altcp_nagle_disabled`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4779)
- [`net\altcp_nagle_enable`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4791)
- [`net\altcp_poll`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4852)
- [`net\altcp_sent`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4892)
- [`net\altcp_setprio`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4905)
- [`net\altcp_shutdown`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4918)
- [`net\altcp_sndbuf`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4932)
- [`net\altcp_sndqueuelen`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4944)
- [`net\altcp_tcp_alloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4956)
- [`net\altcp_tcp_wrap`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4981)
- [`net\lwip_tcp_event`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L7347)
- [`net\tcp_arg`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10085)
- [`net\tcp_backlog_delayed`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10110)
- [`net\tcp_debug_state_str`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10176)
- [`net\tcp_err`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10188)
- [`net\tcp_ext_arg_alloc_id`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10201)
- [`net\tcp_ext_arg_get`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10212)
- [`net\tcp_ext_arg_set`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10225)
- [`net\tcp_poll`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10315)
- [`net\tcp_sent`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10355)
- [`net\tcp_setprio`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10368)
- [`net\tcp_shutdown`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10381)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb`, `recv` | Conn/pcb selects the connection; recv installs the incoming-data callback. |
| `dataptr`, `len`, `apiflags` | Write queues len bytes from dataptr; apiflags controls copying and the more-data flag. Recved/tcp_recvd takes the number of bytes consumed by the application and releases receive-window space. |

- [`net\altcp_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4840)
- [`net\altcp_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4866)
- [`net\altcp_recved`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4879)
- [`net\altcp_write`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5209)
- [`net\netconn_tcp_recvd`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8257)
- [`net\tcp_output`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10303)
- [`net\tcp_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10329)
- [`net\tcp_recved`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10342)
- [`net\tcp_write`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10410)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `function`, `ctx`, `msg`, `tcpip_init_done`, `arg` | Function runs with ctx in the TCP/IP context; msg stores a prepared callback. Tcpip_init_done receives arg after stack initialization. |
| `pcb`, `id`, `callbacks` | Pcb and id select an extension-data slot; callbacks handle its lifecycle. |
| `p`, `inp`, `input_fn` | P is the incoming packet, inp its receiving interface; input_fn selects the packet handler. |
| `msecs`, `h`, `arg` | Timeout schedules h(arg) after msecs milliseconds; untimeout cancels by the same h/arg pair. |

- [`net\tcp_ext_arg_set_callbacks`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10239)
- [`net\tcpip_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10425)
- [`net\tcpip_callback_wait`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10438)
- [`net\tcpip_callbackmsg_delete`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10451)
- [`net\tcpip_callbackmsg_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10463)
- [`net\tcpip_callbackmsg_trycallback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10476)
- [`net\tcpip_callbackmsg_trycallback_fromisr`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10488)
- [`net\tcpip_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10500)
- [`net\tcpip_inpkt`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10513)
- [`net\tcpip_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10527)
- [`net\tcpip_thread_poll_one`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10540)
- [`net\tcpip_timeout`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10551)
- [`net\tcpip_try_callback`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10565)
- [`net\tcpip_untimeout`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10578)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
