# Sockets and connection operations

Sockets and connection operations — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

Create a socket, bind a local address when needed, then connect it or listen for incoming connections. Reads and writes account for partial transfer; socket options control blocking, timeouts and connection behavior.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4310) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19968) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L31) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8800) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9234) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-sockets"></a>
## Sockets and connection operations

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `thesocket`, `socket`, `s`, `stream`, `conn`, `pcb`, `new_sock`, `new_conn` | The socket/stream/PCB identifies the connection. APR create/accept writes a new socket through new_sock; netconn accept uses new_conn. |
| `sa`, `address`, `addr`, `addrlen`, `host`, `port`, `name`, `namelen`, `ipaddr` | Bind reads a local address, connect a remote one. Accept returns the client address; lwIP addrlen supplies sockaddr capacity and receives its actual byte length. In accept_filter, name/args supplies the filter name and parameters. |
| `family`, `domain`, `type`, `protocol`, `t`, `proto`, `backlog`, `how`, `shut_rx`, `shut_tx`, `if_idx`, `devnum` | Family/domain selects the address family, type/t the socket kind, protocol/proto the protocol. Backlog limits the accept queue; how or shut_rx/shut_tx selects shutdown directions. If_idx selects an interface; devnum selects a serial device. |
| `event`, `callback`, `udata`, `connection_pool`, `cont`, `args` | Dyad removes the callback for event with the specified udata; netconn takes an event callback at creation. Connection_pool/cont supplies the APR pool for a new socket. |
| `application_id`, `client_id`, `creation_timestamp`, `expiration_timestamp`, `handshake_timeout` | The connect token holds application/client IDs. Timestamps use Unix seconds; handshake_timeout is the handshake waiting period in seconds. |
| `address_list`, `address_count`, `client_to_server_key`, `server_to_client_key`, `shared_secret_key`, `user_data`, `token_ptr_out` | Address_list contains address_count server addresses. Directional keys encrypt traffic; shared_secret_key signs the token. User_data carries client data; token_ptr_out must hold CN_CONNECT_TOKEN_SIZE bytes. |

- [`net\socket_accept`](../../docs/core_catalog/bindings/net.lm2#L369) — Accept a new connection request
- [`net\socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L481) — Set an OS level accept filter.
- [`net\socket_bind`](../../docs/core_catalog/bindings/net.lm2#L503) — Bind the socket to its associated port
- [`net\socket_close`](../../docs/core_catalog/bindings/net.lm2#L551)
- [`net\socket_connect`](../../docs/core_catalog/bindings/net.lm2#L508) — Issue a connection request to a socket either on the same machine or a different one.
- [`net\socket_create`](../../docs/core_catalog/bindings/net.lm2#L41)
- [`net\socket_listen`](../../docs/core_catalog/bindings/net.lm2#L66) — Listen to a bound socket for connections.
- [`net\socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L110) — Shutdown either reading, writing, or both sides of a socket.
- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4506) — Generates a connect token, useable by clients to authenticate and securely connect to a server.
- [`net\dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8962)
- [`net\dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L8898)
- [`net\dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L8841)
- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L8912)
- [`net\dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8940)
- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L8819)
- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L8860)
- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L9025)
- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L9284)
- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L9289)
- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L9294)
- [`net\enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L9663)
- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L9241)
- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L9679)
- [`net\lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L20136)
- [`net\lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L20279)
- [`net\lwip_close`](../../docs/core_catalog/bindings/net.lm2#L19986)
- [`net\lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L20284)
- [`net\lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L19997)
- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20020)
- [`net\lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L19976)
- [`net\netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L22976)
- [`net\netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L21482)
- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L22096)
- [`net\netconn_close`](../../docs/core_catalog/bindings/net.lm2#L22880)
- [`net\netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L21487)
- [`net\netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L22885)
- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L22890)
- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L22085)
- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L20368)
- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L22900)
- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L22275)
- [`net\raw_bind`](../../docs/core_catalog/bindings/net.lm2#L24136)
- [`net\raw_connect`](../../docs/core_catalog/bindings/net.lm2#L24141)
- [`net\raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24074)
- [`net\raw_new`](../../docs/core_catalog/bindings/net.lm2#L24416)
- [`net\raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24079)
- [`net\sio_open`](../../docs/core_catalog/bindings/net.lm2#L24376) — Opens a serial device for communication.

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `socket`, `s`, `stream`, `conn` | The existing connection whose state is queried or changed. |
| `opt`, `option`, `on`, `value`, `level`, `optname`, `optval`, `optlen`, `cmd`, `argp`, `val`, `varargs` | Set reads the selected option value; get writes it. Getsockopt optlen supplies capacity and receives the byte length. Cmd determines the meaning of ioctl/fcntl argp/val/additional arguments. |
| `atmark`, `protocol`, `type`, `t`, `seconds`, `timeout` | Atmark/protocol/type are APR property outputs. APR timeout t is in microseconds; Dyad seconds is in seconds. ENet and lwip_poll use milliseconds; lwip_select takes a timeval. |
| `fds`, `nfds`, `maxfdp1`, `maxSocket`, `readset`, `writeset`, `exceptset`, `readSet`, `writeSet`, `condition` | Poll processes nfds entries in fds. Select takes descriptor sets and returns ready ones; maxfdp1 is one above the highest lwIP descriptor. ENet wait reads and updates the condition mask. |
| `callback`, `udata`, `func`, `data`, `key`, `cleanup`, `event` | Dyad registers an event callback with udata and panic handler func. APR data_set associates data with key and cleanup; data_get returns the stored pointer through data. |
| `address`, `buffers`, `bufferCount`, `name`, `namelen` | ENet receive fills bufferCount spans in buffers and sender address address. Getpeername/getsockname writes name; namelen supplies capacity and receives the address size. |

- [`net\socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L417) — Query the specified socket if at the OOB/Urgent data mark
- [`net\socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L321)
- [`net\socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L203) — Set the data associated with the current socket.
- [`net\socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L160) — Query socket options for the specified socket
- [`net\socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L123) — Setup socket options for the specified socket
- [`net\socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L492)
- [`net\socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L519) — Query socket timeout for the specified socket
- [`net\socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L88) — Setup socket timeout for the specified socket
- [`net\socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L530)
- [`net\dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L8855)
- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L8951)
- [`net\dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8967)
- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8977)
- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8982)
- [`net\dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8987)
- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8992)
- [`net\dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8997)
- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L9019)
- [`net\dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L9014)
- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L8935)
- [`net\dyad_init`](../../docs/core_catalog/bindings/net.lm2#L9023)
- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L8830)
- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L9006)
- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L8807)
- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L9008)
- [`net\dyad_update`](../../docs/core_catalog/bindings/net.lm2#L9027)
- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L9668)
- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L9267)
- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L9313)
- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L9254)
- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L9358)
- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L9332)
- [`net\fcntl`](../../docs/core_catalog/bindings/net.lm2#L20033)
- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L20009)
- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L20148)
- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L20153)
- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L20048)
- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L20076)
- [`net\lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22312)
- [`net\lwip_select`](../../docs/core_catalog/bindings/net.lm2#L20168)
- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L20063)
- [`net\netconn_err`](../../docs/core_catalog/bindings/net.lm2#L22895)

<a id="example-capi_5d416440fd4f8901"></a>
#### Example: `net\dyad_getBytesSent`

Read the sent-byte counter from a newly allocated stream before any connection or write.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\dyad\prepared\dyad_getBytesSent(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_stream` | A nonnull stream returned by dyad_newStream in an initialized fixture, with no connect, listen or write operation performed. |

Conditions of this example:

- Run this fixture in an isolated dyad lifecycle and check stream allocation.
- The fixture closes the stream and performs the library's normal cleanup; the counter accessor does not take ownership.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/systems_dyad.help.lmx#L63)


### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `socket`, `s`, `stream`, `conn`, `pcb`, `fd` | The socket, stream, PCB, or serial interface used for transfer. |
| `buf`, `mem`, `data`, `dataptr`, `size`, `len`, `p`, `c` | Send/write reads bytes; recv/read writes them; size/len counts bytes. APR send/recv len supplies the requested length and receives the actual length; the return value is a status. Raw p and netconn buf are packet objects; sio_send transmits byte c. |
| `vec`, `nvec`, `iov`, `iovcnt`, `vectors`, `vectorcnt`, `buffers`, `bufferCount`, `message` | Vectored I/O takes an array of spans and its element count. Readv fills spans; writev/sendv reads them; APR sendv returns the total in len. Message holds the address and spans for sendmsg/recvmsg. |
| `from`, `fromlen`, `to`, `tolen`, `addr`, `address`, `port`, `netif`, `where`, `ipaddr`, `dst_ip`, `src_ip` | Sendto reads the destination; recvfrom writes from and its length fromlen. Netif/src_ip explicitly selects a raw packet’s sending interface/address. |
| `file`, `hdtr`, `offset`, `new_buf`, `bytes_written` | Sendfile reads a file from byte offset, includes hdtr, and reports the transfer through len. Netconn recv returns a netbuf through new_buf; partial write returns bytes_written. |
| `flags`, `apiflags`, `fmt`, `args`, `varargs`, `atreadeof` | Flags/apiflags selects transfer behavior; fmt and its arguments specify formatted text. Atreadeof receives the APR receive-EOF indication. |
| `recv`, `recv_arg`, `name`, `thread`, `arg`, `stacksize`, `prio` | Raw recv registers a callback with recv_arg. Sys_thread_new creates thread(arg) with name, stack size stacksize, and priority prio. |

- [`net\socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L428) — Determine whether the receive part of the socket has been closed by the peer (such that a subsequent call to apr_socket_read would return APR_EOF), if the socket's receive buffer is empty.
- [`net\socket_recv`](../../docs/core_catalog/bindings/net.lm2#L440) — Read data from a network.
- [`net\socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L218) — Read data from a socket.
- [`net\socket_send`](../../docs/core_catalog/bindings/net.lm2#L445) — Send data over a network.
- [`net\socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L262) — Send a file from an open file descriptor to a socket, along with optional headers and trailers
- [`net\socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L232)
- [`net\socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L246) — Send multiple buffers over a network.
- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L8925)
- [`net\dyad_write`](../../docs/core_catalog/bindings/net.lm2#L8886)
- [`net\dyad_writef`](../../docs/core_catalog/bindings/net.lm2#L8873)
- [`net\enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L9318)
- [`net\lwip_read`](../../docs/core_catalog/bindings/net.lm2#L20207)
- [`net\lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L20089)
- [`net\lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L20234)
- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L20250)
- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L20106)
- [`net\lwip_send`](../../docs/core_catalog/bindings/net.lm2#L20221)
- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L20111)
- [`net\lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L20266)
- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L22487)
- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L22492)
- [`net\lwip_write`](../../docs/core_catalog/bindings/net.lm2#L20195)
- [`net\lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L20094)
- [`net\netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L22955)
- [`net\netconn_send`](../../docs/core_catalog/bindings/net.lm2#L22922)
- [`net\netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L21006)
- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L22502)
- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L22507)
- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L21445)
- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L21655)
- [`net\raw_recv`](../../docs/core_catalog/bindings/net.lm2#L20766)
- [`net\raw_send`](../../docs/core_catalog/bindings/net.lm2#L24173)
- [`net\raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L24204)
- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L24192)
- [`net\sio_read`](../../docs/core_catalog/bindings/net.lm2#L20419) — Reads from the serial device.
- [`net\sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L22630) — Aborts a blocking sio_read() call.
- [`net\sio_recv`](../../docs/core_catalog/bindings/net.lm2#L22635) — Receives a single character from the serial device.
- [`net\sio_send`](../../docs/core_catalog/bindings/net.lm2#L22389) — Sends a single character to the serial device.
- [`net\sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L20424) — Tries to read from the serial device.
- [`net\sio_write`](../../docs/core_catalog/bindings/net.lm2#L20429) — Writes to the serial device.
- [`net\sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L20786) — The only thread function: Starts a new thread named "name" with priority "prio" that will begin its execution in the function "thread()".

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
