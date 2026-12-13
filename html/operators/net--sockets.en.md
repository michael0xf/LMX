# Sockets and connection operations

Sockets and connection operations — the Apache APR, cute_net, Dyad, ENet and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

Create a socket, bind a local address when needed, then connect it or listen for incoming connections. Reads and writes account for partial transfer; socket options control blocking, timeouts and connection behavior.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3662) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_lwip.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18701) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L19) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Dyad | [Help](../../docs/core_catalog/bindings/systems_dyad.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_dyad.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L7881) | Asynchronous TCP connections with event-driven data transfer. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_enet.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8240) | Reliable packet delivery over UDP and connection management. |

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

- [`net\socket_accept`](../../docs/core_catalog/bindings/net.lm2#L794)

  Accept a new connection request

  **Call shape [`apr_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L794):**

  ```lm2
  net\apr\socket_accept(input_new_sock input_sock input_connection_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The pool will be used by various functions that operate on the
  socket. The caller must ensure that it is not used by other threads
  at the same time.

  </details>

  **C implementation — source variants:** [os2/sockets.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-162) · [unix/sockets.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-247) · [win32/sockets.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-253)

  Source: [apr_network_io.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-364) · [LMX adapter: net.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-783) · [apr_network_io.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-375) · [LMX adapter: net.lm2:783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-783)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_89aaa2a776f6b29d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L547)

  Set an OS level accept filter. name and args should have been declared as const char *, as they are in APR 2.0

  **Call shape [`apr_socket_accept_filter`](../../docs/core_catalog/bindings/net.lm2#L547):**

  ```lm2
  net\apr\socket_accept_filter(input_sock input_name input_args)
  ```

  **C implementation:** [sockopt.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-410)

  Source: [apr_network_io.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-842) · [LMX adapter: net.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-537) · [apr_network_io.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-851) · [LMX adapter: net.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5c836d88c621b287).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_bind`](../../docs/core_catalog/bindings/net.lm2#L455)

  Bind the socket to its associated port This may be where we will find out if there is any other process using the selected port.

  **Call shape [`apr_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L455):**

  ```lm2
  net\apr\socket_bind(input_sock input_sa)
  ```

  **C implementation — source variants:** [os2/sockets.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-136) · [unix/sockets.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-216) · [win32/sockets.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-213)

  Source: [apr_network_io.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-344) · [LMX adapter: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-446) · [apr_network_io.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-351) · [LMX adapter: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-446)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_edbb6a3b227375ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_close`](../../docs/core_catalog/bindings/net.lm2#L857)

  Close a socket.

  **Call shape [`apr_socket_close`](../../docs/core_catalog/bindings/net.lm2#L857):**

  ```lm2
  net\apr\socket_close(input_thesocket)
  ```

  **C implementation — source variants:** [os2/sockets.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-130) · [unix/sockets.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-211) · [win32/sockets.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-207)

  Source: [apr_network_io.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-338) · [LMX adapter: net.lm2:851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-851) · [apr_network_io.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-342) · [LMX adapter: net.lm2:851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-851)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_05d69f9e4ef6480b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_connect`](../../docs/core_catalog/bindings/net.lm2#L462)

  Issue a connection request to a socket either on the same machine or a different one.

  **Call shape [`apr_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L462):**

  ```lm2
  net\apr\socket_connect(input_sock input_sa)
  ```

  **C implementation — source variants:** [os2/sockets.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-194) · [unix/sockets.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-388) · [win32/sockets.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-376)

  Source: [apr_network_io.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-379) · [LMX adapter: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-446) · [apr_network_io.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-385) · [LMX adapter: net.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-446)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_92aeb9216719bc30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_create`](../../docs/core_catalog/bindings/net.lm2#L778)

  Create a socket.

  **Call shape [`apr_socket_create`](../../docs/core_catalog/bindings/net.lm2#L778):**

  ```lm2
  net\apr\socket_create(input_new_sock input_family input_type input_protocol input_cont)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The pool will be used by various functions that operate on the
  socket. The caller must ensure that it is not used by other threads
  at the same time.

  </details>

  **C implementation — source variants:** [os2/sockets.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-82) · [unix/sockets.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-116) · [win32/sockets.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-93)

  Source: [apr_network_io.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-306) · [LMX adapter: net.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-764) · [apr_network_io.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-317) · [LMX adapter: net.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-764)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_080db3e2d5a1a304).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_listen`](../../docs/core_catalog/bindings/net.lm2#L287)

  Listen to a bound socket for connections.

  **Call shape [`apr_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L287):**

  ```lm2
  net\apr\socket_listen(input_sock input_backlog)
  ```

  **C implementation — source variants:** [os2/sockets.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-153) · [unix/sockets.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-239) · [win32/sockets.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-230)

  Source: [apr_network_io.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-354) · [LMX adapter: net.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-278) · [apr_network_io.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-361) · [LMX adapter: net.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_daa49d1e37e35939).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L359)

  Shutdown either reading, writing, or both sides of a socket. This does not actually close the socket descriptor, it just controls which calls are still valid on the socket.

  **Call shape [`apr_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L359):**

  ```lm2
  net\apr\socket_shutdown(input_thesocket input_how)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_shutdown_how_e

  </details>

  **C implementation — source variants:** [os2/sockets.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-119) · [unix/sockets.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-205) · [win32/sockets.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-176)

  Source: [apr_network_io.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-322) · [LMX adapter: net.lm2:348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-348) · [apr_network_io.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-335) · [LMX adapter: net.lm2:348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-348)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a6d37b218a2e3cce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4186)

  Generates a connect token, useable by clients to authenticate and securely connect to a server. You can use this function whenever a validated client wants to join your game servers.

  **Call shape [`cn_generate_connect_token`](../../docs/core_catalog/bindings/net.lm2#L4186):**

  ```lm2
  net\cute_net\cn_generate_connect_token(input_application_id input_creation_timestamp input_client_to_server_key input_server_to_client_key input_expiration_timestamp input_handshake_timeout input_address_count input_address_list input_client_id input_user_data input_shared_secret_key input_token_ptr_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It's recommended to setup a web service specifically for allowing players to authenticate
  themselves (login). Once authenticated, the webservice can call this function and hand
  the connect token to the client. The client can then read the public section of the
  connect token and see the `address_list` of servers to try and connect to. The client then
  sends the connect token to one of these servers to start the connection handshake. If the
  handshake completes successfully, the client will connect to the server.

  The connect token is protected by an AEAD primitive (https://en.wikipedia.org/wiki/Authenticated_encryption),
  which means the token cannot be modified or forged as long as the `shared_secret_key` is
  not leaked. In the event your secret key is accidentally leaked, you can always roll a
  new one and distribute it to your webservice and game servers.

  </details>

  **Implementation in header:** [cute_net.h:5570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5570) · [LMX adapter: net.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149)

  Source: [cute_net.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-302) · [LMX adapter: net.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-318) · [LMX adapter: net.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_93ec65605d376fc0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8183)

  **Call shape [`dyad_close`](../../docs/core_catalog/bindings/net.lm2#L8183):**

  ```lm2
  net\dyad\dyad_close(input_stream)
  ```

  **C implementation:** [dyad.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-922)

  Source: [dyad.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-89) · [LMX adapter: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_8b31b3ea8acb4da9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:89 (dyad: dyad_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-89) · [LMX adapter: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178)

- [`net\dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L7958)

  **Call shape [`dyad_connect`](../../docs/core_catalog/bindings/net.lm2#L7958):**

  ```lm2
  net\dyad\dyad_connect(input_stream input_host input_port)
  ```

  **C implementation:** [dyad.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1010)

  Source: [dyad.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-82) · [LMX adapter: net.lm2:7948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7948)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_630ddf05ab68f9ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:82 (dyad: dyad_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-82) · [LMX adapter: net.lm2:7948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7948)

- [`net\dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L8050)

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **Call shape [`dyad_listen`](../../docs/core_catalog/bindings/net.lm2#L8050):**

  ```lm2
  net\dyad\dyad_listen(input_stream input_port)
  ```

  **C implementation:** [dyad.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1005)

  Source: [dyad.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-79) · [LMX adapter: net.lm2:8042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8042) · [echoserv.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_03653648ed0903e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:79 (dyad: dyad_listen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-79) · [LMX adapter: net.lm2:8042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8042)

- [`net\dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L7975)

  **Call shape [`dyad_listenEx`](../../docs/core_catalog/bindings/net.lm2#L7975):**

  ```lm2
  net\dyad\dyad_listenEx(input_stream input_host input_port input_backlog)
  ```

  **C implementation:** [dyad.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-951)

  Source: [dyad.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-80) · [LMX adapter: net.lm2:7963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7963)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_790a2019d66ce168).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:80 (dyad: dyad_listenEx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-80) · [LMX adapter: net.lm2:7963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7963)

- [`net\dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8108)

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **Call shape [`dyad_newStream`](../../docs/core_catalog/bindings/net.lm2#L8108):**

  ```lm2
  net\dyad\dyad_newStream()
  ```

  **C implementation:** [dyad.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-870)

  Source: [dyad.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-78) · [LMX adapter: net.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8103) · [echoserv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_82f44c29c13d60b5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:78 (dyad: dyad_newStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-78) · [LMX adapter: net.lm2:8103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8103)

- [`net\dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L8027)

  **Call shape [`dyad_removeAllListeners`](../../docs/core_catalog/bindings/net.lm2#L8027):**

  ```lm2
  net\dyad\dyad_removeAllListeners(input_stream input_event)
  ```

  **C implementation:** [dyad.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-908)

  Source: [dyad.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-87) · [LMX adapter: net.lm2:8020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8020)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_d99ba88aa0fa73fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:87 (dyad: dyad_removeAllListeners)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-87) · [LMX adapter: net.lm2:8020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8020)

- [`net\dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L8075)

  **Call shape [`dyad_removeListener`](../../docs/core_catalog/bindings/net.lm2#L8075):**

  ```lm2
  net\dyad\dyad_removeListener(input_stream input_event input_callback input_udata)
  ```

  **C implementation:** [dyad.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-895)

  Source: [dyad.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-85) · [LMX adapter: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_3e7dd30bcd6cc18a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:85 (dyad: dyad_removeListener)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-85) · [LMX adapter: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055)

- [`net\dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8120)

  **Call shape [`dyad_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8120):**

  ```lm2
  net\dyad\dyad_shutdown()
  ```

  **C implementation:** [dyad.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-812)

  Source: [dyad.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-70) · [LMX adapter: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_ee3b2ae7082936e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:70 (dyad: dyad_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-70) · [LMX adapter: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)

- [`net\enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L8617)

  **Call shape [`enet_socket_accept`](../../docs/core_catalog/bindings/net.lm2#L8617):**

  ```lm2
  net\enet\enet_socket_accept(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [unix.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-404) · [win32.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-287)

  Source: [enet.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-503) · [LMX adapter: net.lm2:8610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8610) · [unix.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-404)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_2b5a0667c6356a64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:503 (enet: enet_socket_accept)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-503) · [LMX adapter: net.lm2:8610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8610)

- [`net\enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L8673)

  **Call shape [`enet_socket_bind`](../../docs/core_catalog/bindings/net.lm2#L8673):**

  ```lm2
  net\enet\enet_socket_bind(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [unix.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-248) · [win32.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-143)

  Source: [enet.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-500) · [LMX adapter: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8666) · [unix.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_55b4ee12db086ad9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:500 (enet: enet_socket_bind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-500) · [LMX adapter: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8666)

- [`net\enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L8679)

  **Call shape [`enet_socket_connect`](../../docs/core_catalog/bindings/net.lm2#L8679):**

  ```lm2
  net\enet\enet_socket_connect(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [unix.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-385) · [win32.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-268)

  Source: [enet.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-504) · [LMX adapter: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8666) · [unix.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-385)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_8bd13727cd9bfd27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:504 (enet: enet_socket_connect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-504) · [LMX adapter: net.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8666)

- [`net\enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L8458)

  **Call shape [`enet_socket_create`](../../docs/core_catalog/bindings/net.lm2#L8458):**

  ```lm2
  net\enet\enet_socket_create(input_arg1)
  ```

  **C implementation — source variants:** [unix.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-294) · [win32.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-189)

  Source: [enet.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-496) · [LMX adapter: net.lm2:8453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8453) · [enet.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-499) · [LMX adapter: net.lm2:8453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8453)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_67d12146cf03a855).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:499 (enet: enet_socket_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-499) · [LMX adapter: net.lm2:8453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8453)

- [`net\enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L8605)

  **Call shape [`enet_socket_listen`](../../docs/core_catalog/bindings/net.lm2#L8605):**

  ```lm2
  net\enet\enet_socket_listen(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [unix.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-288) · [win32.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-183)

  Source: [enet.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-502) · [LMX adapter: net.lm2:8598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8598) · [unix.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-288)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_09a81d54f42de622).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:502 (enet: enet_socket_listen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-502) · [LMX adapter: net.lm2:8598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8598)

- [`net\enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8593)

  **Call shape [`enet_socket_shutdown`](../../docs/core_catalog/bindings/net.lm2#L8593):**

  ```lm2
  net\enet\enet_socket_shutdown(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [unix.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-427) · [win32.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-310)

  Source: [enet.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-510) · [LMX adapter: net.lm2:8586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8586) · [unix.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-427)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_e954a58a9a70648a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:510 (enet: enet_socket_shutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-510) · [LMX adapter: net.lm2:8586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8586)

- [`net\lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L19760)

  **Call shape [`lwip_accept`](../../docs/core_catalog/bindings/net.lm2#L19760):**

  ```lm2
  net\lwip\lwip_accept(input_s input_addr input_addrlen)
  ```

  Source: [sockets.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-595) · [LMX adapter: net.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19751)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f74ae4d18f2aadb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L19705)

  **Call shape [`lwip_bind`](../../docs/core_catalog/bindings/net.lm2#L19705):**

  ```lm2
  net\lwip\lwip_bind(input_s input_name input_namelen)
  ```

  Source: [sockets.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-596) · [LMX adapter: net.lm2:19696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19696)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_1c2ebec2a8083ac5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_close`](../../docs/core_catalog/bindings/net.lm2#L19025)

  **Call shape [`lwip_close`](../../docs/core_catalog/bindings/net.lm2#L19025):**

  ```lm2
  net\lwip\lwip_close(input_s)
  ```

  Source: [sockets.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-602) · [LMX adapter: net.lm2:19020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19020)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2b649d850b1bc8af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L19712)

  **Call shape [`lwip_connect`](../../docs/core_catalog/bindings/net.lm2#L19712):**

  ```lm2
  net\lwip\lwip_connect(input_s input_name input_namelen)
  ```

  Source: [sockets.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-603) · [LMX adapter: net.lm2:19696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19696)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c775303dc2512711).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L19036)

  **Call shape [`lwip_listen`](../../docs/core_catalog/bindings/net.lm2#L19036):**

  ```lm2
  net\lwip\lwip_listen(input_s input_backlog)
  ```

  Source: [sockets.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-604) · [LMX adapter: net.lm2:19029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19029)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_63393506bf59c0f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L19060)

  **Call shape [`lwip_shutdown`](../../docs/core_catalog/bindings/net.lm2#L19060):**

  ```lm2
  net\lwip\lwip_shutdown(input_s input_how)
  ```

  Source: [sockets.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-597) · [LMX adapter: net.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19053)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4258e281f542a082).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L19016)

  **Call shape [`lwip_socket`](../../docs/core_catalog/bindings/net.lm2#L19016):**

  ```lm2
  net\lwip\lwip_socket(input_domain input_type input_protocol)
  ```

  Source: [sockets.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-615) · [LMX adapter: net.lm2:19007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19007)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_076d648319c28b5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L20769)

  **Call shape [`netconn_accept`](../../docs/core_catalog/bindings/net.lm2#L20769):**

  ```lm2
  net\lwip\netconn_accept(input_conn input_new_conn)
  ```

  Source: [api.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-331) · [LMX adapter: net.lm2:20762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20762) · [api.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-333) · [LMX adapter: net.lm2:20762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20762)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6bee189543bb6e9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L20684)

  **Call shape [`netconn_bind`](../../docs/core_catalog/bindings/net.lm2#L20684):**

  ```lm2
  net\lwip\netconn_bind(input_conn input_addr input_port)
  ```

  Source: [api.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-323) · [LMX adapter: net.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20675) · [api.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-326) · [LMX adapter: net.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20675)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7cf620e70e3c3413).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L20878)

  **Call shape [`netconn_bind_if`](../../docs/core_catalog/bindings/net.lm2#L20878):**

  ```lm2
  net\lwip\netconn_bind_if(input_conn input_if_idx)
  ```

  Source: [api.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-327) · [LMX adapter: net.lm2:20871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20871)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2557aa88f6fe24b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_close`](../../docs/core_catalog/bindings/net.lm2#L24215)

  **Call shape [`netconn_close`](../../docs/core_catalog/bindings/net.lm2#L24215):**

  ```lm2
  net\lwip\netconn_close(input_conn)
  ```

  Source: [api.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-350) · [LMX adapter: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a97db2c5dcda569d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L20691)

  **Call shape [`netconn_connect`](../../docs/core_catalog/bindings/net.lm2#L20691):**

  ```lm2
  net\lwip\netconn_connect(input_conn input_addr input_port)
  ```

  Source: [api.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-328) · [LMX adapter: net.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20675)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_59adbfc8da68fca5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L24220)

  **Call shape [`netconn_delete`](../../docs/core_catalog/bindings/net.lm2#L24220):**

  ```lm2
  net\lwip\netconn_delete(input_conn)
  ```

  Source: [api.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-315) · [LMX adapter: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_caf2e1fc791cd7dd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24225)

  **Call shape [`netconn_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24225):**

  ```lm2
  net\lwip\netconn_disconnect(input_conn)
  ```

  Source: [api.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-329) · [LMX adapter: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b6977505c64c211c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L20867)

  **Call shape [`netconn_listen_with_backlog`](../../docs/core_catalog/bindings/net.lm2#L20867):**

  ```lm2
  net\lwip\netconn_listen_with_backlog(input_conn input_backlog)
  ```

  Source: [api.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-330) · [LMX adapter: net.lm2:20860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20860)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e56c5cb0804e786a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L19467)

  **Call shape [`netconn_new_with_proto_and_callback`](../../docs/core_catalog/bindings/net.lm2#L19467):**

  ```lm2
  net\lwip\netconn_new_with_proto_and_callback(input_t input_proto input_callback)
  ```

  Source: [api.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-307) · [LMX adapter: net.lm2:19458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19458) · [api.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-312) · [LMX adapter: net.lm2:19458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19458)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d4040f04438be836).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L24235)

  **Call shape [`netconn_prepare_delete`](../../docs/core_catalog/bindings/net.lm2#L24235):**

  ```lm2
  net\lwip\netconn_prepare_delete(input_conn)
  ```

  Source: [api.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-314) · [LMX adapter: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e4fcdbfbfd42f9ed).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20892)

  **Call shape [`netconn_shutdown`](../../docs/core_catalog/bindings/net.lm2#L20892):**

  ```lm2
  net\lwip\netconn_shutdown(input_conn input_shut_rx input_shut_tx)
  ```

  Source: [api.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-351) · [LMX adapter: net.lm2:20883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20883)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c40cf28fc55ce46a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_bind`](../../docs/core_catalog/bindings/net.lm2#L22438)

  **Result:** lwIP error code.
  - ERR_OK. Successful. No error occurred.
  - ERR_USE. The specified IP address is already bound to by
  another RAW PCB.

  **Call shape [`raw_bind`](../../docs/core_catalog/bindings/net.lm2#L22438):**

  ```lm2
  net\lwip\raw_bind(input_pcb input_ipaddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: raw_disconnect()

  </details>

  **C implementation:** [raw.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-221)

  Source: [raw.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-205) · [raw.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-107) · [LMX adapter: net.lm2:22429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22429)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_333f6362f10f1892).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_connect`](../../docs/core_catalog/bindings/net.lm2#L22445)

  **Result:** lwIP error code

  **Call shape [`raw_connect`](../../docs/core_catalog/bindings/net.lm2#L22445):**

  ```lm2
  net\lwip\raw_connect(input_pcb input_ipaddr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: raw_disconnect() and raw_sendto()

  </details>

  **C implementation:** [raw.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-278)

  Source: [raw.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-263) · [raw.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-109) · [LMX adapter: net.lm2:22429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22429)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_c68516c9b2f83226).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24574)

  **Call shape [`raw_disconnect`](../../docs/core_catalog/bindings/net.lm2#L24574):**

  ```lm2
  net\lwip\raw_disconnect(input_pcb)
  ```

  **C implementation:** [raw.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-304)

  Source: [raw.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-297) · [raw.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-110) · [LMX adapter: net.lm2:24570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24570)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_36434f0a4e13a5ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_new`](../../docs/core_catalog/bindings/net.lm2#L25483)

  The following functions is the application layer interface to the RAW code.

  **Call shape [`raw_new`](../../docs/core_catalog/bindings/net.lm2#L25483):**

  ```lm2
  net\lwip\raw_new(input_proto)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: raw_remove()

  </details>

  **C implementation:** [raw.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-596)

  Source: [raw.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-584) · [raw.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-102) · [LMX adapter: net.lm2:25477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25477)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_201e99688949d848).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24580)

  **Call shape [`raw_remove`](../../docs/core_catalog/bindings/net.lm2#L24580):**

  ```lm2
  net\lwip\raw_remove(input_pcb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: raw_new()

  </details>

  **C implementation:** [raw.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-562)

  Source: [raw.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-552) · [raw.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-106) · [LMX adapter: net.lm2:24570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24570)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_03ae4eee847a96b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_open`](../../docs/core_catalog/bindings/net.lm2#L25445)

  Opens a serial device for communication.

  **Result:** handle to serial device if successful, NULL otherwise

  **Call shape [`sio_open`](../../docs/core_catalog/bindings/net.lm2#L25445):**

  ```lm2
  net\lwip\sio_open(input_devnum)
  ```

  <a id="worked-capi_66b15e08bfe085c8"></a>
  **LMX example · `sio_open`**

  Collect the inputs of `sio_open` in one method description.

  ```lm2
  ReadSioOpen:
      net\lwip\u8_t: devnum
      return: net\lwip\sio_fd_t
      run:
          return: net\lwip\sio_open(devnum)
  ```

  Calling `run` yields a `sio_fd_t` value that another method of the same input type can receive.

  **C implementation — source variants:** [netif/sio.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=en#line-327) · [win32/sio.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=en#line-145)

  Source: [sio.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-55) · [LMX adapter: net.lm2:25438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25438) · [sio.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-61) · [LMX adapter: net.lm2:25438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-25438)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_66b15e08bfe085c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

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

- [`net\socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L577)

  Query the specified socket if at the OOB/Urgent data mark

  **Call shape [`apr_socket_atmark`](../../docs/core_catalog/bindings/net.lm2#L577):**

  ```lm2
  net\apr\socket_atmark(input_sock input_atmark)
  ```

  **C implementation — source variants:** [os2/sockopt.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=en#line-118) · [unix/sockopt.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-373) · [win32/sockopt.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=en#line-276)

  Source: [apr_network_io.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-742) · [LMX adapter: net.lm2:569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-569) · [apr_network_io.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-748) · [LMX adapter: net.lm2:569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-569)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_eeff56ba0531e5a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L685)

  Return the data associated with the current socket

  **Call shape [`apr_socket_data_get`](../../docs/core_catalog/bindings/net.lm2#L685):**

  ```lm2
  net\apr\socket_data_get(input_data input_key input_sock)
  ```

  **C implementation — source variants:** [os2/sockets.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-217) · [unix/sockets.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-472) · [win32/sockets.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-449)

  Source: [apr_network_io.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-529) · [LMX adapter: net.lm2:675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-675) · [apr_network_io.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-535) · [LMX adapter: net.lm2:675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b8cd4ab9f246e0d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L391)

  Set the data associated with the current socket.

  **Call shape [`apr_socket_data_set`](../../docs/core_catalog/bindings/net.lm2#L391):**

  ```lm2
  net\apr\socket_data_set(input_sock input_data input_key input_cleanup)
  ```

  **C implementation — source variants:** [os2/sockets.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-237) · [unix/sockets.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-489) · [win32/sockets.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-467)

  Source: [apr_network_io.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-538) · [LMX adapter: net.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-379) · [apr_network_io.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-545) · [LMX adapter: net.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fddebd00063e1216).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L328)

  Query socket options for the specified socket

  **Call shape [`apr_socket_opt_get`](../../docs/core_catalog/bindings/net.lm2#L328):**

  ```lm2
  net\apr\socket_opt_get(input_sock input_opt input_on)
  ```

  **C implementation — source variants:** [os2/sockopt.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=en#line-107) · [unix/sockopt.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-362) · [win32/sockopt.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=en#line-256)

  Source: [apr_network_io.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-712) · [LMX adapter: net.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-313) · [apr_network_io.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-731) · [LMX adapter: net.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_402b34f7a18965fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L308)

  Setup socket options for the specified socket

  **Call shape [`apr_socket_opt_set`](../../docs/core_catalog/bindings/net.lm2#L308):**

  ```lm2
  net\apr\socket_opt_set(input_sock input_opt input_on)
  ```

  **C implementation — source variants:** [os2/sockopt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=en#line-40) · [unix/sockopt.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-113) · [win32/sockopt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=en#line-99)

  Source: [apr_network_io.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-672) · [LMX adapter: net.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-292) · [apr_network_io.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-695) · [LMX adapter: net.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1eaae524a8b2b8ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L606)

  Return the protocol of the socket.

  **Call shape [`apr_socket_protocol_get`](../../docs/core_catalog/bindings/net.lm2#L606):**

  ```lm2
  net\apr\socket_protocol_get(input_sock input_protocol)
  ```

  **C implementation — source variants:** [os2/sockets.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-76) · [unix/sockets.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-110) · [win32/sockets.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-86)

  Source: [apr_network_io.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-855) · [LMX adapter: net.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-598) · [apr_network_io.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-860) · [LMX adapter: net.lm2:598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e244bd1ee2991a06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L429)

  Query socket timeout for the specified socket

  **Call shape [`apr_socket_timeout_get`](../../docs/core_catalog/bindings/net.lm2#L429):**

  ```lm2
  net\apr\socket_timeout_get(input_sock input_t)
  ```

  **C implementation — source variants:** [os2/sockopt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=en#line-99) · [unix/sockopt.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-355) · [win32/sockopt.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=en#line-249)

  Source: [apr_network_io.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-734) · [LMX adapter: net.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-421) · [apr_network_io.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-739) · [LMX adapter: net.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_054734347793cbed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L343)

  Setup socket timeout for the specified socket

  **Call shape [`apr_socket_timeout_set`](../../docs/core_catalog/bindings/net.lm2#L343):**

  ```lm2
  net\apr\socket_timeout_set(input_sock input_t)
  ```

  **C implementation — source variants:** [os2/sockopt.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockopt.c&lang=en#line-32) · [unix/sockopt.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockopt.c&lang=en#line-75) · [win32/sockopt.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockopt.c&lang=en#line-53)

  Source: [apr_network_io.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-698) · [LMX adapter: net.lm2:333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-333) · [apr_network_io.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-709) · [LMX adapter: net.lm2:333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d2af1d4035e3ba20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L618)

  Return the type of the socket.

  **Call shape [`apr_socket_type_get`](../../docs/core_catalog/bindings/net.lm2#L618):**

  ```lm2
  net\apr\socket_type_get(input_sock input_type)
  ```

  **C implementation — source variants:** [os2/sockets.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsockets.c&lang=en#line-211) · [unix/sockets.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsockets.c&lang=en#line-466) · [win32/sockets.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsockets.c&lang=en#line-443)

  Source: [apr_network_io.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-804) · [LMX adapter: net.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-610) · [apr_network_io.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-809) · [LMX adapter: net.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-610)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_198a73cb1e943d44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L8066)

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **Call shape [`dyad_addListener`](../../docs/core_catalog/bindings/net.lm2#L8066):**

  ```lm2
  net\dyad\dyad_addListener(input_stream input_event input_callback input_udata)
  ```

  **C implementation:** [dyad.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-884)

  Source: [dyad.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-83) · [LMX adapter: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055) · [echoserv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_68440d9d1f7e342e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:83 (dyad: dyad_addListener)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-83) · [LMX adapter: net.lm2:8055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8055)

- [`net\dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L7923)

  **Call shape [`dyad_atPanic`](../../docs/core_catalog/bindings/net.lm2#L7923):**

  ```lm2
  net\dyad\dyad_atPanic(input_func)
  ```

  **C implementation:** [dyad.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-859)

  Source: [dyad.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-76) · [LMX adapter: net.lm2:7918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7918)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_ca09e4186464a2bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:76 (dyad: dyad_atPanic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-76) · [LMX adapter: net.lm2:7918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7918)

- [`net\dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8189)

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

  The server needs TCP port 8000. Try paths `/`, `/date`, `/count` and `/ip`. Example license — MIT.

  **Call shape [`dyad_end`](../../docs/core_catalog/bindings/net.lm2#L8189):**

  ```lm2
  net\dyad\dyad_end(input_stream)
  ```

  **C implementation:** [dyad.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-941)

  Source: [dyad.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-88) · [LMX adapter: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178) · [httpserv.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=en#line-42)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_5162133b7573cf20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:88 (dyad: dyad_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-88) · [LMX adapter: net.lm2:8178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8178)

- [`net\dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8156)

  **Call shape [`dyad_getBytesReceived`](../../docs/core_catalog/bindings/net.lm2#L8156):**

  ```lm2
  net\dyad\dyad_getBytesReceived(input_stream)
  ```

  **C implementation:** [dyad.c:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1149)

  Source: [dyad.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-99) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_080bdce2df9904b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:99 (dyad: dyad_getBytesReceived)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-99) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

- [`net\dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8162)

  **Call shape [`dyad_getBytesSent`](../../docs/core_catalog/bindings/net.lm2#L8162):**

  ```lm2
  net\dyad\dyad_getBytesSent(input_stream)
  ```

  **C implementation:** [dyad.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1144)

  Source: [dyad.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-98) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_5d416440fd4f8901).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:98 (dyad: dyad_getBytesSent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-98) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

- [`net\dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8168)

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

  The server needs TCP port 8000. Try paths `/`, `/date`, `/count` and `/ip`. Example license — MIT.

  **Call shape [`dyad_getPort`](../../docs/core_catalog/bindings/net.lm2#L8168):**

  ```lm2
  net\dyad\dyad_getPort(input_stream)
  ```

  **C implementation:** [dyad.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1139)

  Source: [dyad.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-97) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150) · [httpserv.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fhttpserv.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_f486148b4b283820).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:97 (dyad: dyad_getPort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-97) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

- [`net\dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8146)

  **Call shape [`dyad_getSocket`](../../docs/core_catalog/bindings/net.lm2#L8146):**

  ```lm2
  net\dyad\dyad_getSocket(input_stream)
  ```

  **C implementation:** [dyad.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1154)

  Source: [dyad.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-100) · [LMX adapter: net.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8140)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_bc0802f1d25621ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:100 (dyad: dyad_getSocket)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-100) · [LMX adapter: net.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8140)

- [`net\dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8174)

  **Call shape [`dyad_getState`](../../docs/core_catalog/bindings/net.lm2#L8174):**

  ```lm2
  net\dyad\dyad_getState(input_stream)
  ```

  **C implementation:** [dyad.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1129)

  Source: [dyad.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-95) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_eb501fb38ddf8645).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:95 (dyad: dyad_getState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-95) · [LMX adapter: net.lm2:8150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8150)

- [`net\dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L8100)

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **Call shape [`dyad_getStreamCount`](../../docs/core_catalog/bindings/net.lm2#L8100):**

  ```lm2
  net\dyad\dyad_getStreamCount()
  ```

  **C implementation:** [dyad.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-844)

  Source: [dyad.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-73) · [LMX adapter: net.lm2:8095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8095) · [echoserv.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_c4c65c183a0edbeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:73 (dyad: dyad_getStreamCount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-73) · [LMX adapter: net.lm2:8095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8095)

- [`net\dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L8092)

  **Call shape [`dyad_getTime`](../../docs/core_catalog/bindings/net.lm2#L8092):**

  ```lm2
  net\dyad\dyad_getTime()
  ```

  <a id="worked-capi_afb91618be6565a4"></a>
  **LMX example · `dyad_getTime`**

  Measure how far the result of `dyad_getTime` lies from `reference`.

  ```lm2
  double: observed := net\dyad\dyad_getTime()
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [dyad.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-831)

  Source: [dyad.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-72) · [LMX adapter: net.lm2:8087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8087)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_afb91618be6565a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:72 (dyad: dyad_getTime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-72) · [LMX adapter: net.lm2:8087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8087)

- [`net\dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L8084)

  **Call shape [`dyad_getVersion`](../../docs/core_catalog/bindings/net.lm2#L8084):**

  ```lm2
  net\dyad\dyad_getVersion()
  ```

  **C implementation:** [dyad.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-826)

  Source: [dyad.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-71) · [LMX adapter: net.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8079)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_881aefd1e87296ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:71 (dyad: dyad_getVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-71) · [LMX adapter: net.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8079)

- [`net\dyad_init`](../../docs/core_catalog/bindings/net.lm2#L8115)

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **Call shape [`dyad_init`](../../docs/core_catalog/bindings/net.lm2#L8115):**

  ```lm2
  net\dyad\dyad_init()
  ```

  **C implementation:** [dyad.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-798)

  Source: [dyad.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-68) · [LMX adapter: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111) · [echoserv.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-23)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_f3883e3d797134ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:68 (dyad: dyad_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-68) · [LMX adapter: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)

  <a id="scenario-more_systems_dyad_listener_lifetime"></a>
  **Remove a listener before a Dyad stream is destroyed**

  Create two unconnected streams and attach a destruction listener to each. Remove the second stream’s listener before running the event loop.

  ```lm3
  include: "../bindings/net.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/systems_dyad.lm2"

  MoreSystemsDyadListenerLifetime:
      return: int
      run:
          int: destroyed := 0
          net\dyad\dyad_init()
          net\dyad\dyad_setUpdateTimeout(0)
          @net\dyad\dyad_Stream: first := net\dyad\dyad_newStream()
          @net\dyad\dyad_Stream: second := net\dyad\dyad_newStream()
          Standard\assert(first != 0 && second != 0 && net\dyad\dyad_getStreamCount() = 2)
          net\dyad\dyad_addListener(first DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
          net\dyad\dyad_addListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
          net\dyad\dyad_removeListener(second DyadNative\DYAD_EVENT_DESTROY() DyadNative\destroyCallback() @destroyed)
          net\dyad\dyad_update()
          Standard\assert(net\dyad\dyad_getStreamCount() = 0 && destroyed = 1)
          net\dyad\dyad_shutdown()
          Standard\puts("Dyad: 2 streams released, 1 listener called")
          return: 0
  ```

  The loop releases both closed streams but increments the callback counter only once. Listener registration and stream lifetime are managed separately.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_dyad_listener_lifetime.lm3&lang=en&ref=main#line-1)

- [`net\dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L8038)

  **Call shape [`dyad_setNoDelay`](../../docs/core_catalog/bindings/net.lm2#L8038):**

  ```lm2
  net\dyad\dyad_setNoDelay(input_stream input_opt)
  ```

  **C implementation:** [dyad.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1123)

  Source: [dyad.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-94) · [LMX adapter: net.lm2:8031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8031)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_38999bb868130675).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:94 (dyad: dyad_setNoDelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-94) · [LMX adapter: net.lm2:8031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8031)

- [`net\dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L7888)

  **Call shape [`dyad_setTickInterval`](../../docs/core_catalog/bindings/net.lm2#L7888):**

  ```lm2
  net\dyad\dyad_setTickInterval(input_seconds)
  ```

  **C implementation:** [dyad.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-849)

  Source: [dyad.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-74) · [LMX adapter: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_fc57773ffeb3deb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:74 (dyad: dyad_setTickInterval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-74) · [LMX adapter: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)

- [`net\dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L8015)

  **Call shape [`dyad_setTimeout`](../../docs/core_catalog/bindings/net.lm2#L8015):**

  ```lm2
  net\dyad\dyad_setTimeout(input_stream input_seconds)
  ```

  **C implementation:** [dyad.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1118)

  Source: [dyad.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-93) · [LMX adapter: net.lm2:8008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8008)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_982ae3c518460d9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:93 (dyad: dyad_setTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-93) · [LMX adapter: net.lm2:8008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8008)

- [`net\dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L7893)

  **Call shape [`dyad_setUpdateTimeout`](../../docs/core_catalog/bindings/net.lm2#L7893):**

  ```lm2
  net\dyad\dyad_setUpdateTimeout(input_seconds)
  ```

  **C implementation:** [dyad.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-854)

  Source: [dyad.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-75) · [LMX adapter: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_5b61c4462fba5bdb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:75 (dyad: dyad_setUpdateTimeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-75) · [LMX adapter: net.lm2:7884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7884)

- [`net\dyad_update`](../../docs/core_catalog/bindings/net.lm2#L8125)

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **Call shape [`dyad_update`](../../docs/core_catalog/bindings/net.lm2#L8125):**

  ```lm2
  net\dyad\dyad_update()
  ```

  **C implementation:** [dyad.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-677)

  Source: [dyad.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-69) · [LMX adapter: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111) · [echoserv.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_3b09078e8b02fff1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:69 (dyad: dyad_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-69) · [LMX adapter: net.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8111)

- [`net\enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L8467)

  **Call shape [`enet_socket_destroy`](../../docs/core_catalog/bindings/net.lm2#L8467):**

  ```lm2
  net\enet\enet_socket_destroy(input_arg1)
  ```

  **C implementation — source variants:** [unix.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-433) · [win32.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-316)

  Source: [enet.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-511) · [LMX adapter: net.lm2:8463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8463) · [unix.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-433)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_459544fb1e50a070).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:511 (enet: enet_socket_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-511) · [LMX adapter: net.lm2:8463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8463)

- [`net\enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L8581)

  **Call shape [`enet_socket_get_option`](../../docs/core_catalog/bindings/net.lm2#L8581):**

  ```lm2
  net\enet\enet_socket_get_option(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [unix.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-362) · [win32.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-246)

  Source: [enet.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-509) · [LMX adapter: net.lm2:8572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8572) · [unix.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-362)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_8ad77c281a13f935).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:509 (enet: enet_socket_get_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-509) · [LMX adapter: net.lm2:8572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8572)

- [`net\enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L8645)

  **Call shape [`enet_socket_receive`](../../docs/core_catalog/bindings/net.lm2#L8645):**

  ```lm2
  net\enet\enet_socket_receive(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [unix.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-480) · [win32.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-360)

  Source: [enet.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-506) · [LMX adapter: net.lm2:8633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8633) · [unix.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-480)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_bddda9c53cbe1a94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:506 (enet: enet_socket_receive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-506) · [LMX adapter: net.lm2:8633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8633)

- [`net\enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L8567)

  **Call shape [`enet_socket_set_option`](../../docs/core_catalog/bindings/net.lm2#L8567):**

  ```lm2
  net\enet\enet_socket_set_option(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [unix.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-300) · [win32.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-195)

  Source: [enet.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-508) · [LMX adapter: net.lm2:8558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8558) · [unix.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-300)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_0843378ecce8241f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:508 (enet: enet_socket_set_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-508) · [LMX adapter: net.lm2:8558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8558)

- [`net\enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L8710)

  **Call shape [`enet_socket_wait`](../../docs/core_catalog/bindings/net.lm2#L8710):**

  ```lm2
  net\enet\enet_socket_wait(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation — source variants:** [unix.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-536) · [win32.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-416)

  Source: [enet.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-507) · [LMX adapter: net.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8701) · [unix.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-536)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_97a47f0b07fdfda4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:507 (enet: enet_socket_wait)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-507) · [LMX adapter: net.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8701)

- [`net\enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L8661)

  **Call shape [`enet_socketset_select`](../../docs/core_catalog/bindings/net.lm2#L8661):**

  ```lm2
  net\enet\enet_socketset_select(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [unix.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-525) · [win32.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-405)

  Source: [enet.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-512) · [LMX adapter: net.lm2:8650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8650) · [unix.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-525)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_9b0259f2a5e010de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:512 (enet: enet_socketset_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-512) · [LMX adapter: net.lm2:8650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8650)

- [`net\fcntl`](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8008d92d81012e1e)

  This helps code parsers/code completion by not having the COMPAT functions as defines

  **Call form `fcntl`:** variadic arguments require a finite typed specialization

  Source: [sockets.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-552) · [LMX description: control_extra_lwip.lmx:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=en#line-555) · [sockets.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-588) · [LMX description: control_extra_lwip.lmx:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fcontrol_extra_lwip.lmx&lang=en#line-555)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8008d92d81012e1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L19049)

  **Call shape [`lwip_fcntl`](../../docs/core_catalog/bindings/net.lm2#L19049):**

  ```lm2
  net\lwip\lwip_fcntl(input_s input_cmd input_val)
  ```

  Source: [sockets.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-626) · [LMX adapter: net.lm2:19040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19040)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_dff443e26cbe27f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L19773)

  **Call shape [`lwip_getpeername`](../../docs/core_catalog/bindings/net.lm2#L19773):**

  ```lm2
  net\lwip\lwip_getpeername(input_s input_name input_namelen)
  ```

  Source: [sockets.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-598) · [LMX adapter: net.lm2:19764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19764)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2955d42c79e1f5fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L19780)

  **Call shape [`lwip_getsockname`](../../docs/core_catalog/bindings/net.lm2#L19780):**

  ```lm2
  net\lwip\lwip_getsockname(input_s input_name input_namelen)
  ```

  Source: [sockets.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-599) · [LMX adapter: net.lm2:19764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19764)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_4ab31ae92650b714).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L19585)

  **Call shape [`lwip_getsockopt`](../../docs/core_catalog/bindings/net.lm2#L19585):**

  ```lm2
  net\lwip\lwip_getsockopt(input_s input_level input_optname input_optval input_optlen)
  ```

  Source: [sockets.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-600) · [LMX adapter: net.lm2:19572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19572)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5b0e353bbd618ef9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L19599)

  **Call shape [`lwip_ioctl`](../../docs/core_catalog/bindings/net.lm2#L19599):**

  ```lm2
  net\lwip\lwip_ioctl(input_s input_cmd input_argp)
  ```

  Source: [sockets.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-625) · [LMX adapter: net.lm2:19590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19590)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_bd13573fb483e6c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22411)

  **Call shape [`lwip_poll`](../../docs/core_catalog/bindings/net.lm2#L22411):**

  ```lm2
  net\lwip\lwip_poll(input_fds input_nfds input_timeout)
  ```

  Source: [sockets.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-623) · [LMX adapter: net.lm2:22402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22402)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_78cb9f398c26a8e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_select`](../../docs/core_catalog/bindings/net.lm2#L19730)

  **Call shape [`lwip_select`](../../docs/core_catalog/bindings/net.lm2#L19730):**

  ```lm2
  net\lwip\lwip_select(input_maxfdp1 input_readset input_writeset input_exceptset input_timeout)
  ```

  Source: [sockets.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-619) · [LMX adapter: net.lm2:19717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19717)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7a5a65fc1c4b021d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L19567)

  **Call shape [`lwip_setsockopt`](../../docs/core_catalog/bindings/net.lm2#L19567):**

  ```lm2
  net\lwip\lwip_setsockopt(input_s input_level input_optname input_optval input_optlen)
  ```

  Source: [sockets.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-601) · [LMX adapter: net.lm2:19554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19554)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ae3b5af86fc8cb70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_err`](../../docs/core_catalog/bindings/net.lm2#L24230)

  **Call shape [`netconn_err`](../../docs/core_catalog/bindings/net.lm2#L24230):**

  ```lm2
  net\lwip\netconn_err(input_conn)
  ```

  Source: [api.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-369) · [LMX adapter: net.lm2:24210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24210)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_014e3fec705d434c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

<a id="example-capi_5d416440fd4f8901"></a>
#### LMX example · `dyad_getBytesSent`

Read the sent-byte count immediately after `dyad_newStream`, before connecting or writing.

```lm2
NewStreamBytes:
    @net\dyad\dyad_Stream: stream
    return: int
    run:
        return: net\dyad\dyad_getBytesSent(stream)
```

The count is 0. It can serve as the starting point for measuring a later transfer.

[`dyad_getBytesSent`](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_5d416440fd4f8901) · [Reference inputs](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/systems_dyad.help.lm2#L61)

**Practical examples**

- [Remove a listener before a Dyad stream is destroyed](../../docs/core_catalog/bindings/help/systems_dyad.md#scenario-more_systems_dyad_listener_lifetime)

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

- [`net\socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L594)

  Determine whether the receive part of the socket has been closed by the peer (such that a subsequent call to apr_socket_read would return APR_EOF), if the socket's receive buffer is empty. This function does not block waiting for I/O.

  **Result:** an error is returned if it was not possible to determine the
  status, in which case *atreadeof is not changed.

  **Call shape [`apr_socket_atreadeof`](../../docs/core_catalog/bindings/net.lm2#L594):**

  ```lm2
  net\apr\socket_atreadeof(input_sock input_atreadeof)
  ```

  **C implementation:** [socket_util.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsocket_util.c&lang=en#line-20)

  Source: [apr_network_io.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-388) · [LMX adapter: net.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-581) · [apr_network_io.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-400) · [LMX adapter: net.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8690cde3668e6083).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_recv`](../../docs/core_catalog/bindings/net.lm2#L532)

  Read data from a network.

  **Call shape [`apr_socket_recv`](../../docs/core_catalog/bindings/net.lm2#L532):**

  ```lm2
  net\apr\socket_recv(input_sock input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions acts like a blocking read by default.  To change
  this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK
  socket option.
  The number of bytes actually received is stored in argument 3.

  It is possible for both bytes to be received and an APR_EOF or
  other error to be returned.

  APR_EINTR is never returned.

  </details>

  **C implementation — source variants:** [beos/sendrecv.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=en#line-94) · [os2/sendrecv.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=en#line-68) · [unix/sendrecv.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-70) · [win32/sendrecv.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=en#line-68)

  Source: [apr_network_io.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-650) · [LMX adapter: net.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-522) · [apr_network_io.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-669) · [LMX adapter: net.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d350334eedb35b07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L247)

  Read data from a socket. On success, the address of the peer from which the data was sent is copied into the `from` parameter, and the len parameter is updated to give the number of bytes written to buf.

  **Call shape [`apr_socket_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L247):**

  ```lm2
  net\apr\socket_recvfrom(input_from input_sock input_flags input_buf input_len)
  ```

  **C implementation — source variants:** [beos/sendrecv.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=en#line-170) · [sendrecv_udp.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv_udp.c&lang=en#line-66) · [unix/sendrecv.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-146) · [win32/sendrecv.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=en#line-171)

  Source: [apr_network_io.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-603) · [LMX adapter: net.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-232) · [apr_network_io.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-616) · [LMX adapter: net.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b4a1b33dbe04722b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_send`](../../docs/core_catalog/bindings/net.lm2#L374)

  Send data over a network.

  **Call shape [`apr_socket_send`](../../docs/core_catalog/bindings/net.lm2#L374):**

  ```lm2
  net\apr\socket_send(input_sock input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions acts like a blocking write by default.  To change
  this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK
  socket option.

  It is possible for both bytes to be sent and an error to be returned.

  APR_EINTR is never returned.

  osreldate.h is only needed on FreeBSD for sendfile detection

  </details>

  **C implementation — source variants:** [beos/sendrecv.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=en#line-60) · [os2/sendrecv.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=en#line-24) · [unix/sendrecv.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-30) · [win32/sendrecv.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=en#line-39)

  Source: [sendrecv.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-25) · [apr_network_io.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-549) · [LMX adapter: net.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c6e0327c06e5dfa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L416)

  Send a file from an open file descriptor to a socket, along with optional headers and trailers This functions acts like a blocking write by default. To change this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK socket option. The number of bytes actually sent is stored in the len parameter. The offset parameter is passed by reference for no reason; its value will never be modified by the apr_socket_sendfile() function.

  **Call shape [`apr_socket_sendfile`](../../docs/core_catalog/bindings/net.lm2#L416):**

  ```lm2
  net\apr\socket_sendfile(input_sock input_file input_hdtr input_offset input_len input_flags)
  ```

  <details>
  <summary>C implementation — source variants (7)</summary>

  - [unix/sendrecv.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-257)
  - [unix/sendrecv.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-413)
  - [unix/sendrecv.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-531)
  - [unix/sendrecv.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-667)
  - [unix/sendrecv.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-815)
  - [unix/sendrecv.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-977)
  - [win32/sendrecv.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=en#line-241)

  </details>

  Source: [apr_network_io.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-623) · [LMX adapter: net.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-396) · [apr_network_io.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-641) · [LMX adapter: net.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6cb21d3b75285246).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L480)

  **Call shape [`apr_socket_sendto`](../../docs/core_catalog/bindings/net.lm2#L480):**

  ```lm2
  net\apr\socket_sendto(input_sock input_where input_flags input_buf input_len)
  ```

  **C implementation — source variants:** [beos/sendrecv.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=en#line-135) · [sendrecv_udp.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv_udp.c&lang=en#line-26) · [unix/sendrecv.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-112) · [win32/sendrecv.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=en#line-151)

  Source: [apr_network_io.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-591) · [LMX adapter: net.lm2:467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-467) · [apr_network_io.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-598) · [LMX adapter: net.lm2:467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-467)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_56a72a2ba0239006).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L564)

  Send multiple buffers over a network.

  **Call shape [`apr_socket_sendv`](../../docs/core_catalog/bindings/net.lm2#L564):**

  ```lm2
  net\apr\socket_sendv(input_sock input_vec input_nvec input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This functions acts like a blocking write by default.  To change
  this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK
  socket option.
  The number of bytes actually sent is stored in argument 4.

  It is possible for both bytes to be sent and an error to be returned.

  APR_EINTR is never returned.

  </details>

  **C implementation — source variants:** [beos/sendrecv.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fbeos%2Fsendrecv.c&lang=en#line-127) · [os2/sendrecv.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fos2%2Fsendrecv.c&lang=en#line-108) · [unix/sendrecv.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Funix%2Fsendrecv.c&lang=en#line-194) · [win32/sendrecv.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fnetwork_io%2Fwin32%2Fsendrecv.c&lang=en#line-97)

  Source: [apr_network_io.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-569) · [LMX adapter: net.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-552) · [apr_network_io.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_network_io.h&lang=en#line-587) · [LMX adapter: net.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-552)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dfb1277ddd06ef11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`net\dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L7989)

  **Call shape [`dyad_vwritef`](../../docs/core_catalog/bindings/net.lm2#L7989):**

  ```lm2
  net\dyad\dyad_vwritef(input_stream input_fmt input_args)
  ```

  **C implementation:** [dyad.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1048)

  Source: [dyad.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-91) · [LMX adapter: net.lm2:7980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7980)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_8532646cddeca41c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:91 (dyad: dyad_vwritef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-91) · [LMX adapter: net.lm2:7980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7980)

- [`net\dyad_write`](../../docs/core_catalog/bindings/net.lm2#L8003)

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **Call shape [`dyad_write`](../../docs/core_catalog/bindings/net.lm2#L8003):**

  ```lm2
  net\dyad\dyad_write(input_stream input_data input_size)
  ```

  **C implementation:** [dyad.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1039)

  Source: [dyad.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-90) · [LMX adapter: net.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7994) · [echoserv.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-9)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_f98987410de1e9b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:90 (dyad: dyad_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-90) · [LMX adapter: net.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7994)

- [`net\dyad_writef`](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_0e33c3e6a20bce52)

  **Call form `dyad_writef`:** variadic arguments require a finite typed specialization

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

  The server uses TCP port 8000 until stopped. Example license — MIT.

  **C implementation:** [dyad.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.c&lang=en#line-1110)

  Source: [dyad.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-92) · [LMX description: systems_dyad.lmx:71](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=en#line-71) · [echoserv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fdyad%2Fexample%2Fechoserv.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_dyad.md#method-capi_0e33c3e6a20bce52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [C source: dyad.h:92 (dyad: dyad_writef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdyad%2Fsrc%2Fdyad.h&lang=en#line-92) · [LMX description: systems_dyad.lmx:71](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_dyad.lmx&lang=en#line-71)

- [`net\enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L8696)

  **Call shape [`enet_socket_send`](../../docs/core_catalog/bindings/net.lm2#L8696):**

  ```lm2
  net\enet\enet_socket_send(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation — source variants:** [unix.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-440) · [win32.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-323)

  Source: [enet.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-505) · [LMX adapter: net.lm2:8684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8684) · [unix.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-440)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_165657401fb916e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:505 (enet: enet_socket_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-505) · [LMX adapter: net.lm2:8684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8684)

- [`net\lwip_read`](../../docs/core_catalog/bindings/net.lm2#L19614)

  **Call shape [`lwip_read`](../../docs/core_catalog/bindings/net.lm2#L19614):**

  ```lm2
  net\lwip\lwip_read(input_s input_mem input_len)
  ```

  Source: [sockets.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-606) · [LMX adapter: net.lm2:19604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19604)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_b3fce336ac426bf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L19668)

  **Call shape [`lwip_readv`](../../docs/core_catalog/bindings/net.lm2#L19668):**

  ```lm2
  net\lwip\lwip_readv(input_s input_iov input_iovcnt)
  ```

  Source: [sockets.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-607) · [LMX adapter: net.lm2:19659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19659)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_ed9b23111ed86056).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L19632)

  **Call shape [`lwip_recv`](../../docs/core_catalog/bindings/net.lm2#L19632):**

  ```lm2
  net\lwip\lwip_recv(input_s input_mem input_len input_flags)
  ```

  Source: [sockets.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-605) · [LMX adapter: net.lm2:19619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19619)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_de7570fa72eff904).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L19654)

  **Call shape [`lwip_recvfrom`](../../docs/core_catalog/bindings/net.lm2#L19654):**

  ```lm2
  net\lwip\lwip_recvfrom(input_s input_mem input_len input_flags input_from input_fromlen)
  ```

  Source: [sockets.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-608) · [LMX adapter: net.lm2:19637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19637)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_60f403675a93888a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L19746)

  **Call shape [`lwip_recvmsg`](../../docs/core_catalog/bindings/net.lm2#L19746):**

  ```lm2
  net\lwip\lwip_recvmsg(input_s input_message input_flags)
  ```

  Source: [sockets.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-610) · [LMX adapter: net.lm2:19735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19735)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_cd5858bfadb63fd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_send`](../../docs/core_catalog/bindings/net.lm2#L19528)

  **Call shape [`lwip_send`](../../docs/core_catalog/bindings/net.lm2#L19528):**

  ```lm2
  net\lwip\lwip_send(input_s input_dataptr input_size input_flags)
  ```

  Source: [sockets.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-611) · [LMX adapter: net.lm2:19516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19516)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_504f36a5299bb072).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L19691)

  **Call shape [`lwip_sendmsg`](../../docs/core_catalog/bindings/net.lm2#L19691):**

  ```lm2
  net\lwip\lwip_sendmsg(input_s input_message input_flags)
  ```

  Source: [sockets.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-612) · [LMX adapter: net.lm2:19680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19680)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f502b3f3d3b12b87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L19549)

  **Call shape [`lwip_sendto`](../../docs/core_catalog/bindings/net.lm2#L19549):**

  ```lm2
  net\lwip\lwip_sendto(input_s input_dataptr input_size input_flags input_to input_tolen)
  ```

  Source: [sockets.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-613) · [LMX adapter: net.lm2:19533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19533)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_06429e1c8fe0a337).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23672)

  LWIP_NETCONN_SEM_PER_THREAD==1: destroy thread-local semaphore

  **Call shape [`lwip_socket_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23672):**

  ```lm2
  net\lwip\lwip_socket_thread_cleanup()
  ```

  Source: [sockets.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-549) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_8ef6492aa7989f4b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23678)

  LWIP_NETCONN_SEM_PER_THREAD==1: initialize thread-local semaphore

  **Call shape [`lwip_socket_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23678):**

  ```lm2
  net\lwip\lwip_socket_thread_init()
  ```

  Source: [sockets.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-548) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_22a2ca29edd13188).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_write`](../../docs/core_catalog/bindings/net.lm2#L19511)

  **Call shape [`lwip_write`](../../docs/core_catalog/bindings/net.lm2#L19511):**

  ```lm2
  net\lwip\lwip_write(input_s input_dataptr input_size)
  ```

  Source: [sockets.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-616) · [LMX adapter: net.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19502)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fe2da290ed32a205).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L19675)

  **Call shape [`lwip_writev`](../../docs/core_catalog/bindings/net.lm2#L19675):**

  ```lm2
  net\lwip\lwip_writev(input_s input_iov input_iovcnt)
  ```

  Source: [sockets.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsockets.h&lang=en#line-617) · [LMX adapter: net.lm2:19659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19659)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_631f8ea62e29d528).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L20736)

  **Call shape [`netconn_recv`](../../docs/core_catalog/bindings/net.lm2#L20736):**

  ```lm2
  net\lwip\netconn_recv(input_conn input_new_buf)
  ```

  Source: [api.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-334) · [LMX adapter: net.lm2:20729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20729)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d8c71afae4c71ef4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_send`](../../docs/core_catalog/bindings/net.lm2#L20808)

  **Call shape [`netconn_send`](../../docs/core_catalog/bindings/net.lm2#L20808):**

  ```lm2
  net\lwip\netconn_send(input_conn input_buf)
  ```

  Source: [api.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-342) · [LMX adapter: net.lm2:20801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20801)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_270de1054b4c21a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L20824)

  **Call shape [`netconn_sendto`](../../docs/core_catalog/bindings/net.lm2#L20824):**

  ```lm2
  net\lwip\netconn_sendto(input_conn input_buf input_addr input_port)
  ```

  Source: [api.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-340) · [LMX adapter: net.lm2:20813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20813)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_a7ebeb83699684f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23712)

  **Call shape [`netconn_thread_cleanup`](../../docs/core_catalog/bindings/net.lm2#L23712):**

  ```lm2
  net\lwip\netconn_thread_cleanup()
  ```

  Source: [api.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-422) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_17a2a5153f434b06).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23717)

  **Call shape [`netconn_thread_init`](../../docs/core_catalog/bindings/net.lm2#L23717):**

  ```lm2
  net\lwip\netconn_thread_init()
  ```

  Source: [api.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-421) · [LMX adapter: net.lm2:23584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23584)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_153192d86c52bb8e).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L20654)

  **Call shape [`netconn_write_partly`](../../docs/core_catalog/bindings/net.lm2#L20654):**

  ```lm2
  net\lwip\netconn_write_partly(input_conn input_dataptr input_size input_apiflags input_bytes_written)
  ```

  Source: [api.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-343) · [LMX adapter: net.lm2:20640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20640)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_d1460d09a8475405).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L20843)

  **Call shape [`netconn_write_vectors_partly`](../../docs/core_catalog/bindings/net.lm2#L20843):**

  ```lm2
  net\lwip\netconn_write_vectors_partly(input_conn input_vectors input_vectorcnt input_apiflags input_bytes_written)
  ```

  Source: [api.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fapi.h&lang=en#line-345) · [LMX adapter: net.lm2:20829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-20829)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_7677eb51815eb520).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_recv`](../../docs/core_catalog/bindings/net.lm2#L22424)

  **Call shape [`raw_recv`](../../docs/core_catalog/bindings/net.lm2#L22424):**

  ```lm2
  net\lwip\raw_recv(input_pcb input_recv input_recv_arg)
  ```

  **C implementation:** [raw.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-334)

  Source: [raw.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-116) · [LMX adapter: net.lm2:22416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22416)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_da251f753a81227c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_send`](../../docs/core_catalog/bindings/net.lm2#L22468)

  **Call shape [`raw_send`](../../docs/core_catalog/bindings/net.lm2#L22468):**

  ```lm2
  net\lwip\raw_send(input_pcb input_p)
  ```

  **C implementation:** [raw.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-547)

  Source: [raw.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-538) · [raw.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-114) · [LMX adapter: net.lm2:22461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22461)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_e1d946b9a6b3e176).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L22482)

  **Call shape [`raw_sendto`](../../docs/core_catalog/bindings/net.lm2#L22482):**

  ```lm2
  net\lwip\raw_sendto(input_pcb input_p input_ipaddr)
  ```

  **C implementation:** [raw.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-354)

  Source: [raw.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-342) · [raw.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-112) · [LMX adapter: net.lm2:22473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22473)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3f93291dbc7b1762).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22500)

  **Call shape [`raw_sendto_if_src`](../../docs/core_catalog/bindings/net.lm2#L22500):**

  ```lm2
  net\lwip\raw_sendto_if_src(input_pcb input_p input_dst_ip input_netif input_src_ip)
  ```

  **C implementation:** [raw.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-421)

  Source: [raw.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fraw.c&lang=en#line-407) · [raw.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fraw.h&lang=en#line-113) · [LMX adapter: net.lm2:22487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-22487)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_0f60ea99136ff246).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_read`](../../docs/core_catalog/bindings/net.lm2#L23122)

  Reads from the serial device.

  **Result:** number of bytes actually received - may be 0 if aborted by sio_read_abort

  **Call shape [`sio_read`](../../docs/core_catalog/bindings/net.lm2#L23122):**

  ```lm2
  net\lwip\sio_read(input_fd input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function will block until data can be received. The blocking
  can be cancelled by calling sio_read_abort().

  </details>

  **C implementation — source variants:** [netif/sio.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=en#line-314) · [win32/sio.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=en#line-239)

  Source: [sio.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-88) · [LMX adapter: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23111) · [sio.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-99) · [LMX adapter: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23111)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2c783adea4619989).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L24840)

  Aborts a blocking sio_read() call.

  **Call shape [`sio_read_abort`](../../docs/core_catalog/bindings/net.lm2#L24840):**

  ```lm2
  net\lwip\sio_read_abort(input_fd)
  ```

  **C implementation — source variants:** [netif/sio.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=en#line-320) · [win32/sio.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=en#line-298)

  Source: [sio.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-130) · [LMX adapter: net.lm2:24835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24835) · [sio.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-135) · [LMX adapter: net.lm2:24835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24835)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_2f33fe80f0a9b8be).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_recv`](../../docs/core_catalog/bindings/net.lm2#L24831)

  Receives a single character from the serial device.

  **Call shape [`sio_recv`](../../docs/core_catalog/bindings/net.lm2#L24831):**

  ```lm2
  net\lwip\sio_recv(input_fd)
  ```

  <a id="worked-capi_979622454bff387d"></a>
  **LMX example · `sio_recv`**

  Collect the inputs of `sio_recv` in one method description.

  ```lm2
  ReadSioRecv:
      net\lwip\sio_fd_t: fd
      return: net\lwip\u8_t
      run:
          return: net\lwip\sio_recv(fd)
  ```

  Calling `run` yields a `u8_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  note: This function will block until a character is received.

  </details>

  **C implementation — source variants:** [netif/sio.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=en#line-265) · [win32/sio.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=en#line-218)

  Source: [sio.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-77) · [LMX adapter: net.lm2:24825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24825) · [sio.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-84) · [LMX adapter: net.lm2:24825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-24825)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_979622454bff387d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_send`](../../docs/core_catalog/bindings/net.lm2#L23363)

  Sends a single character to the serial device.

  **Call shape [`sio_send`](../../docs/core_catalog/bindings/net.lm2#L23363):**

  ```lm2
  net\lwip\sio_send(input_c input_fd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function will block until the character can be sent.

  </details>

  **C implementation — source variants:** [netif/sio.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=en#line-232) · [win32/sio.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=en#line-203)

  Source: [sio.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-65) · [LMX adapter: net.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23356) · [sio.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-73) · [LMX adapter: net.lm2:23356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23356)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_eaff8901b85a15f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L23132)

  Tries to read from the serial device. Same as sio_read but returns immediately if no data is available and never blocks.

  **Result:** number of bytes actually received

  **Call shape [`sio_tryread`](../../docs/core_catalog/bindings/net.lm2#L23132):**

  ```lm2
  net\lwip\sio_tryread(input_fd input_data input_len)
  ```

  **C implementation:** [sio.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=en#line-259)

  Source: [sio.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-103) · [LMX adapter: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23111) · [sio.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-112) · [LMX adapter: net.lm2:23111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23111)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fc5fbddaf2b36286).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sio_write`](../../docs/core_catalog/bindings/net.lm2#L23106)

  Writes to the serial device.

  **Result:** number of bytes actually sent

  **Call shape [`sio_write`](../../docs/core_catalog/bindings/net.lm2#L23106):**

  ```lm2
  net\lwip\sio_write(input_fd input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function will block until all data can be sent.

  </details>

  **C implementation — source variants:** [netif/sio.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fnetif%2Fsio.c&lang=en#line-308) · [win32/sio.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsio.c&lang=en#line-281)

  Source: [sio.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-116) · [LMX adapter: net.lm2:23095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23095) · [sio.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsio.h&lang=en#line-126) · [LMX adapter: net.lm2:23095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-23095)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_78a1036adf8bb843).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

- [`net\sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L19226)

  **Call shape [`sys_thread_new`](../../docs/core_catalog/bindings/net.lm2#L19226):**

  ```lm2
  net\lwip\sys_thread_new(input_name input_thread input_arg input_stacksize input_prio)
  ```

  **C implementation — source variants:** [freertos/sys_arch.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Ffreertos%2Fsys_arch.c&lang=en#line-462) · [port/sys_arch.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Funix%2Fport%2Fsys_arch.c&lang=en#line-191) · [win32/sys_arch.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fcontrib%2Fports%2Fwin32%2Fsys_arch.c&lang=en#line-448)

  Source: [sys.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-405) · [LMX adapter: net.lm2:19213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19213) · [sys.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Finclude%2Flwip%2Fsys.h&lang=en#line-420) · [LMX adapter: net.lm2:19213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-19213)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_6fd6419047b6e631).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip](https://github.com/lwip-tcpip/lwip)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
