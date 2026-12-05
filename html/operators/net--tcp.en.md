# TCP connections

TCP connections — the lwIP library.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

TCP provides an ordered byte stream. A client connects and a server accepts through a listening endpoint; handlers then transfer data and acknowledge consumption. Closing and aborting a connection handle pending communication differently.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |

<a id="purpose-tcp"></a>
## TCP connections

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

- `net\altcp_abort`
- `net\altcp_accept`
- `net\altcp_bind`
- `net\altcp_close`
- `net\altcp_connect`
- `net\altcp_listen_with_backlog_and_err`
- `net\altcp_new`
- `net\altcp_new_ip6`
- `net\tcp_abort`
- `net\tcp_accept`
- `net\tcp_backlog_accepted`
- `net\tcp_bind`
- `net\tcp_close`
- `net\tcp_connect`
- `net\tcp_listen_with_backlog`
- `net\tcp_listen_with_backlog_and_err`
- `net\tcp_new`

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

- `net\altcp_arg`
- `net\altcp_dbg_get_tcp_state`
- `net\altcp_err`
- `net\altcp_get_ip`
- `net\altcp_get_port`
- `net\altcp_keepalive_disable`
- `net\altcp_keepalive_enable`
- `net\altcp_mss`
- `net\altcp_nagle_disable`
- `net\altcp_nagle_disabled`
- `net\altcp_nagle_enable`
- `net\altcp_poll`
- `net\altcp_sent`
- `net\altcp_setprio`
- `net\altcp_shutdown`
- `net\altcp_sndbuf`
- `net\altcp_sndqueuelen`
- `net\altcp_tcp_alloc`
- `net\altcp_tcp_wrap`
- `net\lwip_tcp_event`
- `net\tcp_arg`
- `net\tcp_backlog_delayed`
- `net\tcp_debug_state_str`
- `net\tcp_err`
- `net\tcp_ext_arg_alloc_id`
- `net\tcp_ext_arg_get`
- `net\tcp_ext_arg_set`
- `net\tcp_poll`
- `net\tcp_sent`
- `net\tcp_setprio`
- `net\tcp_shutdown`

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

- `net\altcp_output`
- `net\altcp_recv`
- `net\altcp_recved`
- `net\altcp_write`
- `net\netconn_tcp_recvd`
- `net\tcp_output`
- `net\tcp_recv`
- `net\tcp_recved`
- `net\tcp_write`

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

- `net\tcp_ext_arg_set_callbacks`
- `net\tcpip_callback`
- `net\tcpip_callback_wait`
- `net\tcpip_callbackmsg_delete`
- `net\tcpip_callbackmsg_new`
- `net\tcpip_callbackmsg_trycallback`
- `net\tcpip_callbackmsg_trycallback_fromisr`
- `net\tcpip_init`
- `net\tcpip_inpkt`
- `net\tcpip_input`
- `net\tcpip_thread_poll_one`
- `net\tcpip_timeout`
- `net\tcpip_try_callback`
- `net\tcpip_untimeout`

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
