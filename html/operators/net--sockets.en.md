# Sockets and connection operations

Sockets and connection operations — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

Create a socket, bind a local address when needed, then connect it or listen for incoming connections. Reads and writes account for partial transfer; socket options control blocking, timeouts and connection behavior.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L2784) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L15240) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L6133) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L6434) | Reliable packet delivery over UDP and connection management. |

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

- [`net\socket_accept`](../../docs/core_catalog/bindings/net.lm2#L649)

  Accept a new connection request

  **Call shape:**

  ```lm2
  net\apr\socket_accept(new_sock := input_new_sock; sock := input_sock; connection_pool := input_connection_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L364) · [apr_network_io.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_89aaa2a776f6b29d).

- [`net\socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L439)

  Set an OS level accept filter. name and args should have been declared as const char *, as they are in APR 2.0

  **Call shape:**

  ```lm2
  net\apr\socket_accept_filter(sock := input_sock; name := input_name; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L842) · [apr_network_io.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5c836d88c621b287).

- [`net\socket_bind`](../../docs/core_catalog/bindings/net.lm2#L347)

  Bind the socket to its associated port This may be where we will find out if there is any other process using the selected port.

  **Call shape:**

  ```lm2
  net\apr\socket_bind(sock := input_sock; sa := input_sa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L344) · [apr_network_io.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_edbb6a3b227375ae).

- [`net\socket_close`](../../docs/core_catalog/bindings/net.lm2#L712)

  Close a socket.

  **Call shape:**

  ```lm2
  net\apr\socket_close(thesocket := input_thesocket)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L338) · [apr_network_io.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_05d69f9e4ef6480b).

- [`net\socket_connect`](../../docs/core_catalog/bindings/net.lm2#L354)

  Issue a connection request to a socket either on the same machine or a different one.

  **Call shape:**

  ```lm2
  net\apr\socket_connect(sock := input_sock; sa := input_sa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L379) · [apr_network_io.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_92aeb9216719bc30).

- [`net\socket_create`](../../docs/core_catalog/bindings/net.lm2#L633)

  Create a socket.

  **Call shape:**

  ```lm2
  net\apr\socket_create(new_sock := input_new_sock; family := input_family; type := input_type; protocol := input_protocol; cont := input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L306) · [apr_network_io.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_080db3e2d5a1a304).

- [`net\socket_listen`](../../docs/core_catalog/bindings/net.lm2#L162)

  Listen to a bound socket for connections.

  **Call shape:**

  ```lm2
  net\apr\socket_listen(sock := input_sock; backlog := input_backlog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L354) · [apr_network_io.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_daa49d1e37e35939).

- [`net\socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L234)

  Shutdown either reading, writing, or both sides of a socket. This does not actually close the socket descriptor, it just controls which calls are still valid on the socket.

  **Call shape:**

  ```lm2
  net\apr\socket_shutdown(thesocket := input_thesocket; how := input_how)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L322) · [apr_network_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a6d37b218a2e3cce).

- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L2907)

  Generates a connect token, useable by clients to authenticate and securely connect to a server. You can use this function whenever a validated client wants to join your game servers.

  **Call shape:**

  ```lm2
  net\cute_net\cn_generate_connect_token(application_id := input_application_id; creation_timestamp := input_creation_timestamp; client_to_server_key := input_client_to_server_key; server_to_client_key := input_server_to_client_key; expiration_timestamp := input_expiration_timestamp; handshake_timeout := input_handshake_timeout; address_count := input_address_count; address_list := input_address_list; client_id := input_client_id; user_data := input_user_data; shared_secret_key := input_shared_secret_key; token_ptr_out := input_token_ptr_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_net.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L302) · [cute_net.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_93ec65605d376fc0).

- [`net\dyad_close`](../../docs/core_catalog/bindings/net.lm2#L6378)

  **Call shape:**

  ```lm2
  net\dyad\dyad_close(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:89](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_8b31b3ea8acb4da9).

- [`net\dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L6182)

  **Call shape:**

  ```lm2
  net\dyad\dyad_connect(stream := input_stream; host := input_host; port := input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:82](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_630ddf05ab68f9ec).

- [`net\dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L6254)

  **Upstream usage excerpt:**

  ```c
    dyad_init();

    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }

    return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:79](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L79) · [echoserv.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_03653648ed0903e6).

- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L6198)

  **Call shape:**

  ```lm2
  net\dyad\dyad_listenEx(stream := input_stream; host := input_host; port := input_port; backlog := input_backlog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:80](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_790a2019d66ce168).

- [`net\dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L6310)

  **Upstream usage excerpt:**

  ```c

  int main(void) {
    dyad_Stream *s;
    dyad_init();

    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:78](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L78) · [echoserv.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_82f44c29c13d60b5).

- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L6233)

  **Call shape:**

  ```lm2
  net\dyad\dyad_removeAllListeners(stream := input_stream; event := input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:87](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_d99ba88aa0fa73fb).

- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L6277)

  **Call shape:**

  ```lm2
  net\dyad\dyad_removeListener(stream := input_stream; event := input_event; callback := input_callback; udata := input_udata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:85](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_3e7dd30bcd6cc18a).

- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L6322)

  **Call shape:**

  ```lm2
  net\dyad\dyad_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [dyad.h:70](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_ee3b2ae7082936e1).

- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L6605)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_accept(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:503](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_2b5a0667c6356a64).

- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L6559)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_bind(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:500](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_55b4ee12db086ad9).

- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L6565)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_connect(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:504](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_8bd13727cd9bfd27).

- [`net\enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L6461)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_create(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:496](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L496) · [enet.h:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_67d12146cf03a855).

- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L6593)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_listen(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:502](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_09a81d54f42de622).

- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L6547)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_shutdown(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:510](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_e954a58a9a70648a).

- [`net\lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L20223)

  **Call shape:**

  ```lm2
  net\lwip\lwip_accept(s := input_s; addr := input_addr; addrlen := input_addrlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:595](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f74ae4d18f2aadb4).

- [`net\lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L20122)

  **Call shape:**

  ```lm2
  net\lwip\lwip_bind(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:596](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c2ebec2a8083ac5).

- [`net\lwip_close`](../../docs/core_catalog/bindings/net.lm2#L16392)

  **Call shape:**

  ```lm2
  net\lwip\lwip_close(s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:602](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2b649d850b1bc8af).

- [`net\lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L20129)

  **Call shape:**

  ```lm2
  net\lwip\lwip_connect(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c775303dc2512711).

- [`net\lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L16403)

  **Call shape:**

  ```lm2
  net\lwip\lwip_listen(s := input_s; backlog := input_backlog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:604](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_63393506bf59c0f3).

- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L16427)

  **Call shape:**

  ```lm2
  net\lwip\lwip_shutdown(s := input_s; how := input_how)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:597](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4258e281f542a082).

- [`net\lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L16383)

  **Call shape:**

  ```lm2
  net\lwip\lwip_socket(domain := input_domain; type := input_type; protocol := input_protocol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:615](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_076d648319c28b5f).

- [`net\netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L17430)

  **Call shape:**

  ```lm2
  net\lwip\netconn_accept(conn := input_conn; new_conn := input_new_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L331) · [api.h:333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6bee189543bb6e9f).

- [`net\netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L17490)

  **Call shape:**

  ```lm2
  net\lwip\netconn_bind(conn := input_conn; addr := input_addr; port := input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:323](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L323) · [api.h:326](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7cf620e70e3c3413).

- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L17578)

  **Call shape:**

  ```lm2
  net\lwip\netconn_bind_if(conn := input_conn; if_idx := input_if_idx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:327](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2557aa88f6fe24b4).

- [`net\netconn_close`](../../docs/core_catalog/bindings/net.lm2#L15691)

  **Call shape:**

  ```lm2
  net\lwip\netconn_close(conn := input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:350](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a97db2c5dcda569d).

- [`net\netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L17497)

  **Call shape:**

  ```lm2
  net\lwip\netconn_connect(conn := input_conn; addr := input_addr; port := input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:328](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_59adbfc8da68fca5).

- [`net\netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L15696)

  **Call shape:**

  ```lm2
  net\lwip\netconn_delete(conn := input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_caf2e1fc791cd7dd).

- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L15701)

  **Call shape:**

  ```lm2
  net\lwip\netconn_disconnect(conn := input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:329](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b6977505c64c211c).

- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L17567)

  **Call shape:**

  ```lm2
  net\lwip\netconn_listen_with_backlog(conn := input_conn; backlog := input_backlog)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:330](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e56c5cb0804e786a).

- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L16454)

  **Call shape:**

  ```lm2
  net\lwip\netconn_new_with_proto_and_callback(t := input_t; proto := input_proto; callback := input_callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:307](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L307) · [api.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d4040f04438be836).

- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L15711)

  **Call shape:**

  ```lm2
  net\lwip\netconn_prepare_delete(conn := input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:314](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e4fcdbfbfd42f9ed).

- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L17592)

  **Call shape:**

  ```lm2
  net\lwip\netconn_shutdown(conn := input_conn; shut_rx := input_shut_rx; shut_tx := input_shut_tx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:351](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c40cf28fc55ce46a).

- [`net\raw_bind`](../../docs/core_catalog/bindings/net.lm2#L19178)

  **Result:** lwIP error code.
  - ERR_OK. Successful. No error occurred.
  - ERR_USE. The specified IP address is already bound to by
  another RAW PCB.

  **Call shape:**

  ```lm2
  net\lwip\raw_bind(pcb := input_pcb; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:205](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L205) · [raw.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_333f6362f10f1892).

- [`net\raw_connect`](../../docs/core_catalog/bindings/net.lm2#L19185)

  **Result:** lwIP error code

  **Call shape:**

  ```lm2
  net\lwip\raw_connect(pcb := input_pcb; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L263) · [raw.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c68516c9b2f83226).

- [`net\raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L16050)

  **Call shape:**

  ```lm2
  net\lwip\raw_disconnect(pcb := input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L297) · [raw.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_36434f0a4e13a5ac).

- [`net\raw_new`](../../docs/core_catalog/bindings/net.lm2#L16335)

  The following functions is the application layer interface to the RAW code.

  **Call shape:**

  ```lm2
  net\lwip\raw_new(proto := input_proto)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:584](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L584) · [raw.h:102](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_201e99688949d848).

- [`net\raw_remove`](../../docs/core_catalog/bindings/net.lm2#L16056)

  **Call shape:**

  ```lm2
  net\lwip\raw_remove(pcb := input_pcb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L552) · [raw.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_03ae4eee847a96b2).

- [`net\sio_open`](../../docs/core_catalog/bindings/net.lm2#L16297)

  Opens a serial device for communication.

  **Result:** handle to serial device if successful, NULL otherwise

  **Call shape:**

  ```lm2
  net\lwip\sio_open(devnum := input_devnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sio.h:55](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L55) · [sio.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_66b15e08bfe085c8).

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

- [`net\socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L452)

  Query the specified socket if at the OOB/Urgent data mark

  **Call shape:**

  ```lm2
  net\apr\socket_atmark(sock := input_sock; atmark := input_atmark)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L742) · [apr_network_io.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_eeff56ba0531e5a2).

- [`net\socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L540)

  Return the data associated with the current socket

  **Call shape:**

  ```lm2
  net\apr\socket_data_get(data := input_data; key := input_key; sock := input_sock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L529) · [apr_network_io.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b8cd4ab9f246e0d7).

- [`net\socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L283)

  Set the data associated with the current socket.

  **Call shape:**

  ```lm2
  net\apr\socket_data_set(sock := input_sock; data := input_data; key := input_key; cleanup := input_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L538) · [apr_network_io.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fddebd00063e1216).

- [`net\socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L203)

  Query socket options for the specified socket

  **Call shape:**

  ```lm2
  net\apr\socket_opt_get(sock := input_sock; opt := input_opt; on := input_on)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L712) · [apr_network_io.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_402b34f7a18965fc).

- [`net\socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L183)

  Setup socket options for the specified socket

  **Call shape:**

  ```lm2
  net\apr\socket_opt_set(sock := input_sock; opt := input_opt; on := input_on)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L672) · [apr_network_io.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1eaae524a8b2b8ce).

- [`net\socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L481)

  Return the protocol of the socket.

  **Call shape:**

  ```lm2
  net\apr\socket_protocol_get(sock := input_sock; protocol := input_protocol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L855) · [apr_network_io.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e244bd1ee2991a06).

- [`net\socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L321)

  Query socket timeout for the specified socket

  **Call shape:**

  ```lm2
  net\apr\socket_timeout_get(sock := input_sock; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L734) · [apr_network_io.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_054734347793cbed).

- [`net\socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L218)

  Setup socket timeout for the specified socket

  **Call shape:**

  ```lm2
  net\apr\socket_timeout_set(sock := input_sock; t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L698) · [apr_network_io.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d2af1d4035e3ba20).

- [`net\socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L493)

  Return the type of the socket.

  **Call shape:**

  ```lm2
  net\apr\socket_type_get(sock := input_sock; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L804) · [apr_network_io.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L809)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_198a73cb1e943d44).

- [`net\dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L6269)

  **Upstream usage excerpt:**

  ```c
  static void onData(dyad_Event *e) {
    dyad_write(e->stream, e->data, e->size);
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
    dyad_writef(e->remote, "echo server\r\n");
  }

  static void onError(dyad_Event *e) {
    printf("server error: %s\n", e->msg);
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:83](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L83) · [echoserv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_68440d9d1f7e342e).

- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L6141)

  **Call shape:**

  ```lm2
  net\dyad\dyad_atPanic(func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:76](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_ca09e4186464a2bb).

- [`net\dyad_end`](../../docs/core_catalog/bindings/net.lm2#L6383)

  **Upstream usage excerpt:**

  ```c

      } else {
        dyad_writef(e->stream, "bad request '%s'", path);
      }
      /* Close stream when all data has been sent */
      dyad_end(e->stream);
    }
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

  Source: [dyad.h:88](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L88) · [httpserv.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_5162133b7573cf20).

- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L6355)

  **Call shape:**

  ```lm2
  net\dyad\dyad_getBytesReceived(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:99](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_080bdce2df9904b4).

- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L6360)

  **Call shape:**

  ```lm2
  net\dyad\dyad_getBytesSent(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:98](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_5d416440fd4f8901).

- [`net\dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L6365)

  **Upstream usage excerpt:**

  ```c
  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_LINE, onLine, NULL);
  }

  static void onListen(dyad_Event *e) {
    printf("server listening: http://localhost:%d\n", dyad_getPort(e->stream));
  }

  static void onError(dyad_Event *e) {
    printf("server error: %s\n", e->msg);
  }


  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; запросы к /, /date, /count или /ip.

  Source: [dyad.h:97](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L97) · [httpserv.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/httpserv.c#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_f486148b4b283820).

- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L6337)

  **Call shape:**

  ```lm2
  net\dyad\dyad_getSocket(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:100](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_bc0802f1d25621ff).

- [`net\dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L6370)

  **Call shape:**

  ```lm2
  net\dyad\dyad_getState(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:95](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_eb501fb38ddf8645).

- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L6302)

  **Upstream usage excerpt:**

  ```c
    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }

    return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:73](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L73) · [echoserv.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_c4c65c183a0edbeb).

- [`net\dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L6294)

  **Call shape:**

  ```lm2
  net\dyad\dyad_getTime()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [dyad.h:72](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_afb91618be6565a4).

- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L6286)

  **Call shape:**

  ```lm2
  net\dyad\dyad_getVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [dyad.h:71](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_881aefd1e87296ff).

- [`net\dyad_init`](../../docs/core_catalog/bindings/net.lm2#L6317)

  **Upstream usage excerpt:**

  ```c
    printf("server error: %s\n", e->msg);
  }

  int main(void) {
    dyad_Stream *s;
    dyad_init();

    s = dyad_newStream();
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:68](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L68) · [echoserv.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_f3883e3d797134ff).

- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L6243)

  **Call shape:**

  ```lm2
  net\dyad\dyad_setNoDelay(stream := input_stream; opt := input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:94](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_38999bb868130675).

- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L6150)

  **Call shape:**

  ```lm2
  net\dyad\dyad_setTickInterval(seconds := input_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:74](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_fc57773ffeb3deb7).

- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L6222)

  **Call shape:**

  ```lm2
  net\dyad\dyad_setTimeout(stream := input_stream; seconds := input_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:93](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_982ae3c518460d9d).

- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L6155)

  **Call shape:**

  ```lm2
  net\dyad\dyad_setUpdateTimeout(seconds := input_seconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:75](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_5b61c4462fba5bdb).

- [`net\dyad_update`](../../docs/core_catalog/bindings/net.lm2#L6327)

  **Upstream usage excerpt:**

  ```c
    dyad_addListener(s, DYAD_EVENT_ERROR,  onError,  NULL);
    dyad_addListener(s, DYAD_EVENT_ACCEPT, onAccept, NULL);
    dyad_listen(s, 8000);

    while (dyad_getStreamCount() > 0) {
      dyad_update();
    }

    return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:69](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L69) · [echoserv.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_3b09078e8b02fff1).

- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L6451)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_destroy(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:511](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_459544fb1e50a070).

- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L6535)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_get_option(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:509](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_8ad77c281a13f935).

- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L6632)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_receive(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:506](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_bddda9c53cbe1a94).

- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L6521)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_set_option(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:508](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_0843378ecce8241f).

- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L6662)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_wait(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:507](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_97a47f0b07fdfda4).

- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L6648)

  **Call shape:**

  ```lm2
  net\enet\enet_socketset_select(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:512](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_9b0259f2a5e010de).

- [`net\fcntl`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8008d92d81012e1e)

  This helps code parsers/code completion by not having the COMPAT functions as defines

  **Call form:** variadic arguments require a finite typed specialization

  Source: [sockets.h:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L552) · [sockets.h:588](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8008d92d81012e1e).

- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L16416)

  **Call shape:**

  ```lm2
  net\lwip\lwip_fcntl(s := input_s; cmd := input_cmd; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:626](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dff443e26cbe27f0).

- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L20236)

  **Call shape:**

  ```lm2
  net\lwip\lwip_getpeername(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:598](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2955d42c79e1f5fe).

- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L20243)

  **Call shape:**

  ```lm2
  net\lwip\lwip_getsockname(s := input_s; name := input_name; namelen := input_namelen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:599](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4ab31ae92650b714).

- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L20293)

  **Call shape:**

  ```lm2
  net\lwip\lwip_getsockopt(s := input_s; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:600](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5b0e353bbd618ef9).

- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L20257)

  **Call shape:**

  ```lm2
  net\lwip\lwip_ioctl(s := input_s; cmd := input_cmd; argp := input_argp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:625](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bd13573fb483e6c3).

- [`net\lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L19132)

  **Call shape:**

  ```lm2
  net\lwip\lwip_poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:623](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_78cb9f398c26a8e3).

- [`net\lwip_select`](../../docs/core_catalog/bindings/net.lm2#L20361)

  **Call shape:**

  ```lm2
  net\lwip\lwip_select(maxfdp1 := input_maxfdp1; readset := input_readset; writeset := input_writeset; exceptset := input_exceptset; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:619](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7a5a65fc1c4b021d).

- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L20275)

  **Call shape:**

  ```lm2
  net\lwip\lwip_setsockopt(s := input_s; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:601](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ae3b5af86fc8cb70).

- [`net\netconn_err`](../../docs/core_catalog/bindings/net.lm2#L15706)

  **Call shape:**

  ```lm2
  net\lwip\netconn_err(conn := input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_014e3fec705d434c).

<a id="example-capi_5d416440fd4f8901"></a>
#### Call template: `net\dyad_getBytesSent`

Read the sent-byte counter from a newly allocated stream before any connection or write.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.dyad_Stream: stream
        return: int
        run:
            return: net\dyad_getBytesSent(stream := stream)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `stream` | A nonnull stream returned by dyad_newStream in an initialized fixture, with no connect, listen or write operation performed. |

Conditions of this example:

- Run this fixture in an isolated dyad lifecycle and check stream allocation.
- The fixture closes the stream and performs the library's normal cleanup; the counter accessor does not take ownership.

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L60)

Test execution status: `NOT_RUN`.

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

- [`net\socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L469)

  Determine whether the receive part of the socket has been closed by the peer (such that a subsequent call to apr_socket_read would return APR_EOF), if the socket's receive buffer is empty. This function does not block waiting for I/O.

  **Result:** an error is returned if it was not possible to determine the
  status, in which case *atreadeof is not changed.

  **Call shape:**

  ```lm2
  net\apr\socket_atreadeof(sock := input_sock; atreadeof := input_atreadeof)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L388) · [apr_network_io.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8690cde3668e6083).

- [`net\socket_recv`](../../docs/core_catalog/bindings/net.lm2#L424)

  Read data from a network.

  **Call shape:**

  ```lm2
  net\apr\socket_recv(sock := input_sock; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L650) · [apr_network_io.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L669)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d350334eedb35b07).

- [`net\socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L122)

  Read data from a socket. On success, the address of the peer from which the data was sent is copied into the `from` parameter, and the len parameter is updated to give the number of bytes written to buf.

  **Call shape:**

  ```lm2
  net\apr\socket_recvfrom(from := input_from; sock := input_sock; flags := input_flags; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L603) · [apr_network_io.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b4a1b33dbe04722b).

- [`net\socket_send`](../../docs/core_catalog/bindings/net.lm2#L249)

  Send data over a network.

  **Call shape:**

  ```lm2
  net\apr\socket_send(sock := input_sock; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sendrecv.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/network_io/unix/sendrecv.c#L25) · [apr_network_io.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c6e0327c06e5dfa3).

- [`net\socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L308)

  Send a file from an open file descriptor to a socket, along with optional headers and trailers This functions acts like a blocking write by default. To change this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK socket option. The number of bytes actually sent is stored in the len parameter. The offset parameter is passed by reference for no reason; its value will never be modified by the apr_socket_sendfile() function.

  **Call shape:**

  ```lm2
  net\apr\socket_sendfile(sock := input_sock; file := input_file; hdtr := input_hdtr; offset := input_offset; len := input_len; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L623) · [apr_network_io.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6cb21d3b75285246).

- [`net\socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L372)

  **Call shape:**

  ```lm2
  net\apr\socket_sendto(sock := input_sock; where := input_where; flags := input_flags; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L591) · [apr_network_io.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_56a72a2ba0239006).

- [`net\socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L266)

  Send multiple buffers over a network.

  **Call shape:**

  ```lm2
  net\apr\socket_sendv(sock := input_sock; vec := input_vec; nvec := input_nvec; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_network_io.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L569) · [apr_network_io.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dfb1277ddd06ef11).

- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L6168)

  **Call shape:**

  ```lm2
  net\dyad\dyad_vwritef(stream := input_stream; fmt := input_fmt; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dyad.h:91](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_8532646cddeca41c).

- [`net\dyad_write`](../../docs/core_catalog/bindings/net.lm2#L6211)

  **Upstream usage excerpt:**

  ```c
  #include "dyad.h"

  /* An echo server: Echos any data received by a client back to the client */

  static void onData(dyad_Event *e) {
    dyad_write(e->stream, e->data, e->size);
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
    dyad_writef(e->remote, "echo server\r\n");
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:90](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L90) · [echoserv.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_f98987410de1e9b6).

- [`net\dyad_writef`](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_0e33c3e6a20bce52)

  **Call form:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
    dyad_write(e->stream, e->data, e->size);
  }

  static void onAccept(dyad_Event *e) {
    dyad_addListener(e->remote, DYAD_EVENT_DATA, onData, NULL);
    dyad_writef(e->remote, "echo server\r\n");
  }

  static void onError(dyad_Event *e) {
    printf("server error: %s\n", e->msg);
  }

  int main(void) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Свободный TCP-порт 8000; сервер работает до остановки пользователем.

  Source: [dyad.h:92](https://github.com/rxi/dyad/blob/915ae4939529b9aaaf6ebfd2f65c6cff45fc0eac/src/dyad.h#L92) · [echoserv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/dyad/example/echoserv.c#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_0e33c3e6a20bce52).

- [`net\enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L6581)

  **Call shape:**

  ```lm2
  net\enet\enet_socket_send(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [enet.h:505](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_165657401fb916e2).

- [`net\lwip_read`](../../docs/core_catalog/bindings/net.lm2#L20307)

  **Call shape:**

  ```lm2
  net\lwip\lwip_read(s := input_s; mem := input_mem; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:606](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3fce336ac426bf1).

- [`net\lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L20087)

  **Call shape:**

  ```lm2
  net\lwip\lwip_readv(s := input_s; iov := input_iov; iovcnt := input_iovcnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:607](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed9b23111ed86056).

- [`net\lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L20323)

  **Call shape:**

  ```lm2
  net\lwip\lwip_recv(s := input_s; mem := input_mem; len := input_len; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:605](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_de7570fa72eff904).

- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L20343)

  **Call shape:**

  ```lm2
  net\lwip\lwip_recvfrom(s := input_s; mem := input_mem; len := input_len; flags := input_flags; from := input_from; fromlen := input_fromlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:608](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60f403675a93888a).

- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L20209)

  **Call shape:**

  ```lm2
  net\lwip\lwip_recvmsg(s := input_s; message := input_message; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:610](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd5858bfadb63fd2).

- [`net\lwip_send`](../../docs/core_catalog/bindings/net.lm2#L20195)

  **Call shape:**

  ```lm2
  net\lwip\lwip_send(s := input_s; dataptr := input_dataptr; size := input_size; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:611](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_504f36a5299bb072).

- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L20108)

  **Call shape:**

  ```lm2
  net\lwip\lwip_sendmsg(s := input_s; message := input_message; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:612](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f502b3f3d3b12b87).

- [`net\lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L20179)

  **Call shape:**

  ```lm2
  net\lwip\lwip_sendto(s := input_s; dataptr := input_dataptr; size := input_size; flags := input_flags; to := input_to; tolen := input_tolen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:613](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_06429e1c8fe0a337).

- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L20799)

  LWIP_NETCONN_SEM_PER_THREAD==1: destroy thread-local semaphore

  **Call shape:**

  ```lm2
  net\lwip\lwip_socket_thread_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549) · [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8ef6492aa7989f4b).

- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L20805)

  LWIP_NETCONN_SEM_PER_THREAD==1: initialize thread-local semaphore

  **Call shape:**

  ```lm2
  net\lwip\lwip_socket_thread_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548) · [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_22a2ca29edd13188).

- [`net\lwip_write`](../../docs/core_catalog/bindings/net.lm2#L20159)

  **Call shape:**

  ```lm2
  net\lwip\lwip_write(s := input_s; dataptr := input_dataptr; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:616](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe2da290ed32a205).

- [`net\lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L20094)

  **Call shape:**

  ```lm2
  net\lwip\lwip_writev(s := input_s; iov := input_iov; iovcnt := input_iovcnt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sockets.h:617](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L617)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_631f8ea62e29d528).

- [`net\netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L17412)

  **Call shape:**

  ```lm2
  net\lwip\netconn_recv(conn := input_conn; new_buf := input_new_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d8c71afae4c71ef4).

- [`net\netconn_send`](../../docs/core_catalog/bindings/net.lm2#L17509)

  **Call shape:**

  ```lm2
  net\lwip\netconn_send(conn := input_conn; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_270de1054b4c21a2).

- [`net\netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L17476)

  **Call shape:**

  ```lm2
  net\lwip\netconn_sendto(conn := input_conn; buf := input_buf; addr := input_addr; port := input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:340](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a7ebeb83699684f2).

- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L20839)

  **Call shape:**

  ```lm2
  net\lwip\netconn_thread_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [api.h:422](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_17a2a5153f434b06).

- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L20844)

  **Call shape:**

  ```lm2
  net\lwip\netconn_thread_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [api.h:421](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_153192d86c52bb8e).

- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L17527)

  **Call shape:**

  ```lm2
  net\lwip\netconn_write_partly(conn := input_conn; dataptr := input_dataptr; size := input_size; apiflags := input_apiflags; bytes_written := input_bytes_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:343](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d1460d09a8475405).

- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L17400)

  **Call shape:**

  ```lm2
  net\lwip\netconn_write_vectors_partly(conn := input_conn; vectors := input_vectors; vectorcnt := input_vectorcnt; apiflags := input_apiflags; bytes_written := input_bytes_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [api.h:345](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7677eb51815eb520).

- [`net\raw_recv`](../../docs/core_catalog/bindings/net.lm2#L19221)

  **Call shape:**

  ```lm2
  net\lwip\raw_recv(pcb := input_pcb; recv := input_recv; recv_arg := input_recv_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_da251f753a81227c).

- [`net\raw_send`](../../docs/core_catalog/bindings/net.lm2#L19208)

  **Call shape:**

  ```lm2
  net\lwip\raw_send(pcb := input_pcb; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:538](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L538) · [raw.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e1d946b9a6b3e176).

- [`net\raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L19164)

  **Call shape:**

  ```lm2
  net\lwip\raw_sendto(pcb := input_pcb; p := input_p; ipaddr := input_ipaddr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L342) · [raw.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3f93291dbc7b1762).

- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L19150)

  **Call shape:**

  ```lm2
  net\lwip\raw_sendto_if_src(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; netif := input_netif; src_ip := input_src_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [raw.c:407](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L407) · [raw.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0f60ea99136ff246).

- [`net\sio_read`](../../docs/core_catalog/bindings/net.lm2#L19836)

  Reads from the serial device.

  **Result:** number of bytes actually received - may be 0 if aborted by sio_read_abort

  **Call shape:**

  ```lm2
  net\lwip\sio_read(fd := input_fd; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sio.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L88) · [sio.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2c783adea4619989).

- [`net\sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L16222)

  Aborts a blocking sio_read() call.

  **Call shape:**

  ```lm2
  net\lwip\sio_read_abort(fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sio.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L130) · [sio.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2f33fe80f0a9b8be).

- [`net\sio_recv`](../../docs/core_catalog/bindings/net.lm2#L16213)

  Receives a single character from the serial device.

  **Call shape:**

  ```lm2
  net\lwip\sio_recv(fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sio.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L77) · [sio.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_979622454bff387d).

- [`net\sio_send`](../../docs/core_catalog/bindings/net.lm2#L20036)

  Sends a single character to the serial device.

  **Call shape:**

  ```lm2
  net\lwip\sio_send(c := input_c; fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sio.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L65) · [sio.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eaff8901b85a15f4).

- [`net\sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L19846)

  Tries to read from the serial device. Same as sio_read but returns immediately if no data is available and never blocks.

  **Result:** number of bytes actually received

  **Call shape:**

  ```lm2
  net\lwip\sio_tryread(fd := input_fd; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sio.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L103) · [sio.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc5fbddaf2b36286).

- [`net\sio_write`](../../docs/core_catalog/bindings/net.lm2#L19820)

  Writes to the serial device.

  **Result:** number of bytes actually sent

  **Call shape:**

  ```lm2
  net\lwip\sio_write(fd := input_fd; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sio.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L116) · [sio.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_78a1036adf8bb843).

- [`net\sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L16570)

  **Call shape:**

  ```lm2
  net\lwip\sys_thread_new(name := input_name; thread := input_thread; arg := input_arg; stacksize := input_stacksize; prio := input_prio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sys.h:405](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L405) · [sys.h:420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6fd6419047b6e631).

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
