# Sockets and connection operations

Sockets and connection operations — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

Create a socket, bind a local address when needed, then connect it or listen for incoming connections. Reads and writes account for partial transfer; socket options control blocking, timeouts and connection behavior.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_dyad.lm3) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-sockets"></a>
## Sockets and connection operations

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

- `net\apr_socket_accept` — Accept a new connection request
- `net\apr_socket_accept_filter` — Set an OS level accept filter.
- `net\apr_socket_bind` — Bind the socket to its associated port
- `net\apr_socket_close`
- `net\apr_socket_connect` — Issue a connection request to a socket either on the same machine or a different one.
- `net\apr_socket_create`
- `net\apr_socket_listen` — Listen to a bound socket for connections.
- `net\apr_socket_shutdown` — Shutdown either reading, writing, or both sides of a socket.
- `net\cn_generate_connect_token` — Generates a connect token, useable by clients to authenticate and securely connect to a server.
- `net\dyad_close`
- `net\dyad_connect`
- `net\dyad_listen`
- `net\dyad_listenEx`
- `net\dyad_newStream`
- `net\dyad_removeAllListeners`
- `net\dyad_removeListener`
- `net\dyad_shutdown`
- `net\enet_socket_accept`
- `net\enet_socket_bind`
- `net\enet_socket_connect`
- `net\enet_socket_create`
- `net\enet_socket_listen`
- `net\enet_socket_shutdown`
- `net\lwip_accept`
- `net\lwip_bind`
- `net\lwip_close`
- `net\lwip_connect`
- `net\lwip_listen`
- `net\lwip_shutdown`
- `net\lwip_socket`
- `net\netconn_accept`
- `net\netconn_bind`
- `net\netconn_bind_if`
- `net\netconn_close`
- `net\netconn_connect`
- `net\netconn_delete`
- `net\netconn_disconnect`
- `net\netconn_listen_with_backlog`
- `net\netconn_new_with_proto_and_callback`
- `net\netconn_prepare_delete`
- `net\netconn_shutdown`
- `net\raw_bind`
- `net\raw_connect`
- `net\raw_disconnect`
- `net\raw_new`
- `net\raw_remove`
- `net\sio_open` — Opens a serial device for communication.

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

- `net\apr_socket_atmark` — Query the specified socket if at the OOB/Urgent data mark
- `net\apr_socket_data_get`
- `net\apr_socket_data_set` — Set the data associated with the current socket.
- `net\apr_socket_opt_get` — Query socket options for the specified socket
- `net\apr_socket_opt_set` — Setup socket options for the specified socket
- `net\apr_socket_protocol_get`
- `net\apr_socket_timeout_get` — Query socket timeout for the specified socket
- `net\apr_socket_timeout_set` — Setup socket timeout for the specified socket
- `net\apr_socket_type_get`
- `net\dyad_addListener`
- `net\dyad_atPanic`
- `net\dyad_end`
- `net\dyad_getBytesReceived`
- `net\dyad_getBytesSent`
- `net\dyad_getPort`
- `net\dyad_getSocket`
- `net\dyad_getState`
- `net\dyad_getStreamCount`
- `net\dyad_getTime`
- `net\dyad_getVersion`
- `net\dyad_init`
- `net\dyad_setNoDelay`
- `net\dyad_setTickInterval`
- `net\dyad_setTimeout`
- `net\dyad_setUpdateTimeout`
- `net\dyad_update`
- `net\enet_socket_destroy`
- `net\enet_socket_get_option`
- `net\enet_socket_receive`
- `net\enet_socket_set_option`
- `net\enet_socket_wait`
- `net\enet_socketset_select`
- `net\fcntl`
- `net\lwip_fcntl`
- `net\lwip_getpeername`
- `net\lwip_getsockname`
- `net\lwip_getsockopt`
- `net\lwip_ioctl`
- `net\lwip_poll`
- `net\lwip_select`
- `net\lwip_setsockopt`
- `net\netconn_err`

<a id="example-capi_5d416440fd4f8901"></a>
#### Example: `net\dyad_getBytesSent`

Read the sent-byte counter from a newly allocated stream before any connection or write.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_dyad\capi_5d416440fd4f8901(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_stream` | A nonnull stream returned by dyad_newStream in an initialized fixture, with no connect, listen or write operation performed. |

Conditions of this example:

- Run this fixture in an isolated dyad lifecycle and check stream allocation.
- The fixture closes the stream and performs the library's normal cleanup; the counter accessor does not take ownership.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L62)


### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

- `net\apr_socket_atreadeof` — Determine whether the receive part of the socket has been closed by the peer (such that a subsequent call to apr_socket_read would return APR_EOF), if the socket's receive buffer is empty.
- `net\apr_socket_recv` — Read data from a network.
- `net\apr_socket_recvfrom` — Read data from a socket.
- `net\apr_socket_send` — Send data over a network.
- `net\apr_socket_sendfile` — Send a file from an open file descriptor to a socket, along with optional headers and trailers
- `net\apr_socket_sendto`
- `net\apr_socket_sendv` — Send multiple buffers over a network.
- `net\dyad_vwritef`
- `net\dyad_write`
- `net\dyad_writef`
- `net\enet_socket_send`
- `net\lwip_read`
- `net\lwip_readv`
- `net\lwip_recv`
- `net\lwip_recvfrom`
- `net\lwip_recvmsg`
- `net\lwip_send`
- `net\lwip_sendmsg`
- `net\lwip_sendto`
- `net\lwip_socket_thread_cleanup`
- `net\lwip_socket_thread_init`
- `net\lwip_write`
- `net\lwip_writev`
- `net\netconn_recv`
- `net\netconn_send`
- `net\netconn_sendto`
- `net\netconn_thread_cleanup`
- `net\netconn_thread_init`
- `net\netconn_write_partly`
- `net\netconn_write_vectors_partly`
- `net\raw_recv`
- `net\raw_send`
- `net\raw_sendto`
- `net\raw_sendto_if_src`
- `net\sio_read` — Reads from the serial device.
- `net\sio_read_abort` — Aborts a blocking sio_read() call.
- `net\sio_recv` — Receives a single character from the serial device.
- `net\sio_send` — Sends a single character to the serial device.
- `net\sio_tryread` — Tries to read from the serial device.
- `net\sio_write` — Writes to the serial device.
- `net\sys_thread_new` — The only thread function: Starts a new thread named "name" with priority "prio" that will begin its execution in the function "thread()".

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
