# Peer communication

Peer communication — the cute_net and ENet libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A peer maintains a connection, packet queues and delivery state. The application regularly services events, receives packets and sends its own. Latency, loss and bandwidth statistics describe the exchange.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3604) | Client/server packet transport, endpoint values and connection tokens. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8214) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-peer"></a>
## Peer communication

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `host`, `peer`, `config`, `client_index` | Client/server, host, or peer holds connection state. Config configures the Cute Net server; client_index selects one of its clients. |
| `connect_token`, `port`, `application_id`, `use_ipv6`, `address` | Connect_token authorizes a Cute Net connection; port/application_id/use_ipv6 configures the client. ENet create uses a local address; connect uses the server address. |
| `channelCount`, `peerCount`, `channelLimit`, `incomingBandwidth`, `outgoingBandwidth` | PeerCount limits peers; channelLimit/channelCount limits channels. Incoming/outgoingBandwidth sets ENet byte-per-second limits; zero removes the corresponding limit. |
| `user_allocator_context`, `notify_client`, `data` | User_allocator_context is passed to Cute Net allocation. Notify_client selects disconnect notification. Data is a user value delivered in an ENet connection/disconnection event. |

- [`net\cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L3825)

  The client will make an attempt to connect to all servers listed in the connect token, one after another. If no server can be connected to the client's state will be set to an error state. Call `cn_client_state_get` to get the client's state. Once `cn_client_connect` is called then successive calls to `cn_client_update` is expected, where `cn_client_update` will perform the connection handshake and make connection attempts to your servers.

  **Call shape [`cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L3825):**

  ```lm2
  net\cute_net\cn_client_connect(input_client input_connect_token)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:8988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8988)

  Source: [cute_net.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L350) · [cute_net.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_a0bedad9aeabdc21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L4100)

  **Call shape [`cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L4100):**

  ```lm2
  net\cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:8957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8957)

  Source: [cute_net.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L340) · [cute_net.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_87d759b3f449d254).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L4192)

  **Call shape [`cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L4192):**

  ```lm2
  net\cute_net\cn_client_destroy(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:8979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8979)

  Source: [cute_net.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_b56355158bb3c14e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L4197)

  **Call shape [`cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L4197):**

  ```lm2
  net\cute_net\cn_client_disconnect(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8993)

  Source: [cute_net.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_4ef42a1202e7ae3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L3724)

  **Call shape [`cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L3724):**

  ```lm2
  net\cute_net\cn_server_create(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9118)

  Source: [cute_net.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5afffcee93b17b95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L4206)

  **Call shape [`cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L4206):**

  ```lm2
  net\cute_net\cn_server_destroy(input_server)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9133)

  Source: [cute_net.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_8f6a5eb711991e9f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L4055)

  **Call shape [`cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L4055):**

  ```lm2
  net\cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9283)

  Source: [cute_net.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_43dae543cc2f087d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L4042)

  **Call shape [`cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L4042):**

  ```lm2
  net\cute_net\cn_server_is_client_connected(input_server input_client_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9300)

  Source: [cute_net.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_8a777f03aeffb190).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L8849)

  Initiates a connection to a foreign host. The peer returned will have not completed the connection until enet_host_service() notifies of an ENET_EVENT_TYPE_CONNECT event for the peer.

  **Result:** a peer representing the foreign host on success, NULL on failure

  **Call shape [`enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L8849):**

  ```lm2
  net\enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-184)

  Source: [host.c:174](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L174) · [enet.h:569](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_cc3996afb49ea388).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)

- [`net\enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L9162)

  Creates a host for communicating to peers.

  **Result:** the host on success and NULL on failure

  **Call shape [`enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L9162):**

  ```lm2
  net\enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-29)

  Source: [host.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L13) · [enet.h:567](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d2bf17e64f0360d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)

- [`net\enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L9263)

  Destroys the host and all resources associated with it.

  **Call shape [`enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L9263):**

  ```lm2
  net\enet\enet_host_destroy(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-141)

  Source: [host.c:137](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L137) · [enet.h:568](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f2a35b058b676fe3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)

- [`net\enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L8912)

  Request a disconnection from a peer. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

  **Call shape [`enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L8912):**

  ```lm2
  net\enet\enet_peer_disconnect(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-538)

  Source: [peer.c:531](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L531) · [enet.h:588](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_c325e5a3b04d492e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_disconnect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)

- [`net\enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L8920)

  Request a disconnection from a peer, but only after all queued outgoing packets are sent. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

  **Call shape [`enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L8920):**

  ```lm2
  net\enet\enet_peer_disconnect_later(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-592)

  Source: [peer.c:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L585) · [enet.h:590](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_1950d17151ecb8c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_disconnect_later](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)

- [`net\enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L8929)

  Force an immediate disconnection from a peer. No ENET_EVENT_DISCONNECT event will be generated. The foreign peer is not guaranteed to receive the disconnect notification, and is reset immediately upon return from this function.

  **Call shape [`enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L8929):**

  ```lm2
  net\enet\enet_peer_disconnect_now(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-507)

  Source: [peer.c:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L499) · [enet.h:589](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_6060085453caaf07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_disconnect_now](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)

- [`net\enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L9326)

  **Call shape [`enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L9326):**

  ```lm2
  net\enet\enet_peer_on_connect(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-353)

  Source: [enet.h:601](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601) · [peer.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_41efd8f67f308ac1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_on_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601)

- [`net\enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9331)

  **Call shape [`enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9331):**

  ```lm2
  net\enet\enet_peer_on_disconnect(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-365)

  Source: [enet.h:602](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602) · [peer.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_59b59a7f1d84b768).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_on_disconnect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602)

- [`net\enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L9346)

  Forcefully disconnects a peer. The foreign host represented by the peer is not notified of the disconnection and will timeout on its connection to the local host.

  **Call shape [`enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L9346):**

  ```lm2
  net\enet\enet_peer_reset(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-382)

  Source: [peer.c:376](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L376) · [enet.h:587](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_00573c214da3068a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_reset](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)

- [`net\enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L9351)

  **Call shape [`enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L9351):**

  ```lm2
  net\enet\enet_peer_reset_queues(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-316)

  Source: [enet.h:593](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593) · [peer.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_daaa0ba8bd67a553).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_reset_queues](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593)

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `host`, `peer`, `client_index`, `state`, `address_and_port` | Client/server/host/peer selects the object; client_index selects a server client. State is converted to text. Address_and_port supplies the server bind address or advertised public address. |
| `latency`, `jitter`, `drop_chance`, `duplicate_chance` | The simulator takes latency and jitter in seconds, and drop/duplicate probabilities from 0 to 1. |
| `incomingBandwidth`, `outgoingBandwidth`, `channelLimit`, `channelID`, `packet` | Bandwidth is in bytes per second; channelLimit limits channels. Broadcast sends packet to all peers on channelID. |
| `pingInterval`, `rtt`, `interval`, `acceleration`, `deceleration`, `timeoutLimit`, `timeoutMinimum`, `timeoutMaximum` | PingInterval, rtt, interval, and timeout bounds are milliseconds. Acceleration/deceleration adjust throttling; timeoutLimit is a multiplier used to determine timeout. |
| `compressor`, `outgoingCommand` | Compressor supplies compression functions and their state; outgoingCommand is a prepared protocol command for the peer queue. |

- [`net\cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3860)

  **Call shape [`cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3860):**

  ```lm2
  net\cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9069)

  Source: [cute_net.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_74d57b9c65513642).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4169)

  **Call shape [`cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4169):**

  ```lm2
  net\cute_net\cn_client_get_incoming_kbps_estimate(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9084)

  Source: [cute_net.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_1b1863732546e743).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4174)

  **Call shape [`cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4174):**

  ```lm2
  net\cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9089)

  Source: [cute_net.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_68112a86a001af33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4184)

  **Call shape [`cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4184):**

  ```lm2
  net\cute_net\cn_client_get_rtt_estimate(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9079)

  Source: [cute_net.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_cf0e91312d94f8e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L4221)

  **Call shape [`cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L4221):**

  ```lm2
  net\cute_net\cn_client_state_get(input_client)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9046)

  Source: [cute_net.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_7198be6c17b22e60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L3622)

  **Call shape [`cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L3622):**

  ```lm2
  net\cute_net\cn_client_state_string(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9051)

  Source: [cute_net.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_e9cea56344ef5cc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L4159)

  **Call shape [`cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L4159):**

  ```lm2
  net\cute_net\cn_server_config_defaults()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [cute_net.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-446)

  Source: [cute_net.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_0550ec2dc5571007).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3988)

  **Call shape [`cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3988):**

  ```lm2
  net\cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9311)

  Source: [cute_net.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_812d61668d1143ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4013)

  **Call shape [`cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4013):**

  ```lm2
  net\cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9328)

  Source: [cute_net.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_9b1f695c0e60fe5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4019)

  **Call shape [`cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4019):**

  ```lm2
  net\cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9334)

  Source: [cute_net.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_33c9fc421c204c25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4031)

  **Call shape [`cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4031):**

  ```lm2
  net\cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9322)

  Source: [cute_net.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5ff53d56cff5b272).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3951)

  WARNING -- For test/dev builds only!

  **Call shape [`cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3951):**

  ```lm2
  net\cute_net\cn_server_set_public_ip(input_server input_address_and_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9305)

  Source: [cute_net.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L540) · [cute_net.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5f50bd2ed16fd54f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3940)

  Starts up the server, ready to receive new client connections.

  **Call shape [`cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3940):**

  ```lm2
  net\cute_net\cn_server_start(input_server input_address_and_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9143)

  Source: [cute_net.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L460) · [cute_net.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_ea836941380d6452).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L4211)

  **Call shape [`cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L4211):**

  ```lm2
  net\cute_net\cn_server_stop(input_server)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9160)

  Source: [cute_net.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_7a97c4baaa8f5669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L8785)

  Adjusts the bandwidth limits of a host. the incoming and outgoing bandwidth parameters are identical in function to those specified in enet_host_create().

  **Call shape [`enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L8785):**

  ```lm2
  net\enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-331)

  Source: [host.c:323](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L323) · [enet.h:577](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_66940a52dc133bf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_bandwidth_limit](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)

- [`net\enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L9257)

  **Call shape [`enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L9257):**

  ```lm2
  net\enet\enet_host_bandwidth_throttle(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-339)

  Source: [enet.h:578](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578) · [host.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/host.c#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_cfc8bbf50881d96e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_bandwidth_throttle](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578)

- [`net\enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L8799)

  Queues a packet to be sent to all peers associated with the host.

  **Call shape [`enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L8799):**

  ```lm2
  net\enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-272)

  Source: [host.c:266](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L266) · [enet.h:573](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_4dcc7ce8c879559e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_broadcast](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)

- [`net\enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L8874)

  Limits the maximum allowed channels of future incoming connections.

  **Call shape [`enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L8874):**

  ```lm2
  net\enet\enet_host_channel_limit(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-311)

  Source: [host.c:306](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L306) · [enet.h:576](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_031a97569f2c730e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_channel_limit](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)

- [`net\enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L8861)

  Sets the packet compressor the host should use to compress and decompress packets.

  **Call shape [`enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L8861):**

  ```lm2
  net\enet\enet_host_compress(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-295)

  Source: [host.c:290](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L290) · [enet.h:574](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_07cc1209f93ed7b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_compress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)

- [`net\enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L9280)

  Sets the packet compressor the host should use to the default range coder.

  **Result:** 0 on success, < 0 on failure

  **Call shape [`enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L9280):**

  ```lm2
  net\enet\enet_host_compress_with_range_coder(input_host)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [compress.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-638)

  Source: [compress.c:633](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/compress.c#L633) · [enet.h:575](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_9c5b94a085865ed4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_compress_with_range_coder](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)

- [`net\enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L9249)

  **Call shape [`enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L9249):**

  ```lm2
  net\enet\enet_host_random(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [host.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-165)

  Source: [enet.h:580](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580) · [host.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/host.c#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f654efcba3a07e3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_random](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580)

- [`net\enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L9193)

  **Call shape [`enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L9193):**

  ```lm2
  net\enet\enet_host_random_seed()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [unix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-78) · [win32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-46)

  Source: [enet.h:579](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_77aa20150b1ea626).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_random_seed](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)

- [`net\enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L9318)

  **Call shape [`enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L9318):**

  ```lm2
  net\enet\enet_peer_has_outgoing_commands(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-575)

  Source: [enet.h:594](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594) · [peer.c:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_5ae0330c30d19e1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_has_outgoing_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594)

- [`net\enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L9339)

  Sends a ping request to a peer. ping requests factor into the mean round trip time as designated by the roundTripTime field in the ENetPeer structure. ENet automatically pings all connected peers at regular intervals, however, this function may be called to ensure more frequent ping requests.

  **Call shape [`enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L9339):**

  ```lm2
  net\enet\enet_peer_ping(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-446)

  Source: [peer.c:438](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L438) · [enet.h:584](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_5c9e4bc633700f75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_ping](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)

- [`net\enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L8936)

  Sets the interval at which pings will be sent to a peer.

  **Call shape [`enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L8936):**

  ```lm2
  net\enet\enet_peer_ping_interval(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-469)

  Source: [peer.c:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L459) · [enet.h:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_3c4113e5ab3f07b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_ping_interval](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)

- [`net\enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9009)

  **Call shape [`enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9009):**

  ```lm2
  net\enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-637)

  Source: [enet.h:595](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595) · [peer.c:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L637)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_58e11d7479c3fa9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_setup_outgoing_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595)

- [`net\enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L8900)

  **Call shape [`enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L8900):**

  ```lm2
  net\enet\enet_peer_throttle(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-62)

  Source: [enet.h:592](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592) · [peer.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_4843059d4dc2777a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_throttle](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592)

- [`net\enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L8953)

  Configures throttle parameter for a peer.

  **Call shape [`enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L8953):**

  ```lm2
  net\enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-43)

  Source: [peer.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L13) · [enet.h:591](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d8eaace214de8a19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_throttle_configure](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)

- [`net\enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L8962)

  Sets the timeout parameters for a peer.

  **Call shape [`enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L8962):**

  ```lm2
  net\enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-492)

  Source: [peer.c:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L474) · [enet.h:586](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_dab361d10782627b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_timeout](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `peer`, `client_index` | The connection object and, for a Cute Net server, the recipient index. |
| `packet`, `size`, `send_reliably`, `channelID` | Cute Net send reads size bytes from packet; send_reliably selects reliable delivery. ENet send takes a packet and channel number; receive returns a packet directly and its channelID through a pointer. |

- [`net\cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L3843)

  Sends a packet to the server. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

  **Call shape [`cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L3843):**

  ```lm2
  net\cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9035)

  Source: [cute_net.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L372) · [cute_net.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_afdd0f2a9111ebd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L3971)

  Sends a packet to the client. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

  **Call shape [`cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L3971):**

  ```lm2
  net\cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9290)

  Source: [cute_net.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L512) · [cute_net.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_7ada3ae9978b32df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L9075)

  Attempts to dequeue any incoming queued packet.

  **Result:** a pointer to the packet, or NULL if there are no available incoming queued packets

  **Call shape [`enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L9075):**

  ```lm2
  net\enet\enet_peer_receive(input_arg1 input_channelID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-230)

  Source: [peer.c:224](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L224) · [enet.h:583](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_289a493a5e43989a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_receive](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)

- [`net\enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L8978)

  Queues a packet to be sent.

  **Result:** 0 on success
  < 0 on failure

  **Call shape [`enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L8978):**

  ```lm2
  net\enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-107)

  Source: [peer.c:92](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L92) · [enet.h:582](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f0b12ca441a9b669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_send](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `host`, `peer`, `event` | The connection object to service; event receives the next Cute Net or ENet event. |
| `dt`, `current_time`, `timeout` | Dt is elapsed time in seconds; current_time is Unix time in seconds. ENet service waits at most timeout milliseconds. |
| `channel`, `queuedCommand`, `command`, `sentTime` | Channel selects the incoming-command queue; queuedCommand/command supplies the command. SentTime is the timestamp of the ENet packet being acknowledged. |
| `data`, `dataLength`, `flags`, `fragmentCount`, `packet`, `offset`, `length` | An incoming command reads dataLength bytes of data with flags and fragmentCount. An outgoing command references length bytes of packet starting at offset. |

- [`net\cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L3874)

  You should call this one per game loop after calling `cn_client_connect`.

  **Call shape [`cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L3874):**

  ```lm2
  net\cute_net\cn_client_update(input_client input_dt input_current_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:8998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8998)

  Source: [cute_net.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L360) · [cute_net.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_d0044db4a141c00b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L4082)

  Server events notify of when a client connects/disconnects, or has sent a payload packet. You must free the payload packets with `cn_server_free_packet` when done.

  **Call shape [`cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L4082):**

  ```lm2
  net\cute_net\cn_server_pop_event(input_server input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9271)

  Source: [cute_net.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L502) · [cute_net.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_8d16859e2d296079).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L4001)

  **Call shape [`cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L4001):**

  ```lm2
  net\cute_net\cn_server_update(input_server input_dt input_current_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_net.h:9188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9188)

  Source: [cute_net.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_f24880ae276fdf53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

- [`net\enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L8813)

  Checks for any queued events on the host and dispatches one if available.

  **Result:** > 0 if an event was dispatched
  0 if no events are available
  < 0 on failure

  **Call shape [`enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L8813):**

  ```lm2
  net\enet\enet_host_check_events(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [protocol.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1769)

  Source: [protocol.c:1759](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1759) · [enet.h:570](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_9231fb418f86124f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_check_events](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)

- [`net\enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L9269)

  Sends any queued packets on the host specified to its designated peers.

  **Call shape [`enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L9269):**

  ```lm2
  net\enet\enet_host_flush(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [protocol.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1752)

  Source: [protocol.c:1745](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1745) · [enet.h:572](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_176ee1420728e47a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_flush](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)

- [`net\enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L8830)

  Waits for events on the host specified and shuttles packets between the host and its peers.

  **Result:** > 0 if an event occurred within the specified time limit
  0 if no event occurred
  < 0 on failure

  **Call shape [`enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L8830):**

  ```lm2
  net\enet\enet_host_service(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [protocol.c:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1794)

  Source: [protocol.c:1780](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1780) · [enet.h:571](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_3153064a9e075cfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_service](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)

- [`net\enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8991)

  **Call shape [`enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8991):**

  ```lm2
  net\enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-808)

  Source: [enet.h:600](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600) · [peer.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_7dc1e2c6dd57cb4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_dispatch_incoming_reliable_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600)

- [`net\enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8998)

  **Call shape [`enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8998):**

  ```lm2
  net\enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-725)

  Source: [enet.h:599](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599) · [peer.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_121daf251e11445c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_dispatch_incoming_unreliable_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599)

- [`net\enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L9043)

  **Call shape [`enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L9043):**

  ```lm2
  net\enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-605)

  Source: [enet.h:598](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598) · [peer.c:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_eb73d3dd42a634a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_queue_acknowledgement](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598)

- [`net\enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L9029)

  **Call shape [`enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L9029):**

  ```lm2
  net\enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-847)

  Source: [enet.h:597](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597) · [peer.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_7160313a754e0c09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_queue_incoming_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597)

- [`net\enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9061)

  **Call shape [`enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9061):**

  ```lm2
  net\enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [peer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-706)

  Source: [enet.h:596](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596) · [peer.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_28692119266604f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_queue_outgoing_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
