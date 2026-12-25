# Peer communication

Peer communication — the cute_net and ENet libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A peer maintains a connection, packet queues and delivery state. The application regularly services events, receives packets and sends its own. Latency, loss and bandwidth statistics describe the exchange.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L3640) | Client/server packet transport, endpoint values and connection tokens. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_enet.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L8191) | Reliable packet delivery over UDP and connection management. |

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

- [`net.cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L3734)

  The client will make an attempt to connect to all servers listed in the connect token, one after another. If no server can be connected to the client's state will be set to an error state. Call `cn_client_state_get` to get the client's state. Once `cn_client_connect` is called then successive calls to `cn_client_update` is expected, where `cn_client_update` will perform the connection handshake and make connection attempts to your servers.

  **Call shape [`cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L3734):**

  ```lm2
  net.cute_net\cn_client_connect(input_client input_connect_token)
  ```

  **Implementation in header:** [cute_net.h:8988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8988) · [LMX adapter: net.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3721)

  Source: [cute_net.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-350) · [LMX adapter: net.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3721) · [cute_net.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-357) · [LMX adapter: net.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3721)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_a0bedad9aeabdc21).

  <a id="reading-method-capi_a0bedad9aeabdc21"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L4015)

  **Call shape [`cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L4015):**

  ```lm2
  net.cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
  ```

  **Implementation in header:** [cute_net.h:8957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8957) · [LMX adapter: net.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4002)

  Source: [cute_net.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-340) · [LMX adapter: net.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4002) · [cute_net.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-342) · [LMX adapter: net.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4002)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_87d759b3f449d254).

  <a id="reading-method-capi_87d759b3f449d254"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L4110)

  **Call shape [`cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L4110):**

  ```lm2
  net.cute_net\cn_client_destroy(input_client)
  ```

  **Implementation in header:** [cute_net.h:8979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8979) · [LMX adapter: net.lm2:4105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4105)

  Source: [cute_net.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-348) · [LMX adapter: net.lm2:4105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4105)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_b56355158bb3c14e).

  <a id="reading-method-capi_b56355158bb3c14e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L4116)

  **Call shape [`cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L4116):**

  ```lm2
  net.cute_net\cn_client_disconnect(input_client)
  ```

  **Implementation in header:** [cute_net.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8993) · [LMX adapter: net.lm2:4105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4105)

  Source: [cute_net.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-358) · [LMX adapter: net.lm2:4105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4105)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_4ef42a1202e7ae3b).

  <a id="reading-method-capi_4ef42a1202e7ae3b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L3681)

  **Call shape [`cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L3681):**

  ```lm2
  net.cute_net\cn_server_create(input_config)
  ```

  **Implementation in header:** [cute_net.h:9118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9118) · [LMX adapter: net.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3675)

  Source: [cute_net.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-457) · [LMX adapter: net.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3675)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5afffcee93b17b95).

  <a id="reading-method-capi_5afffcee93b17b95"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L4125)

  **Call shape [`cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L4125):**

  ```lm2
  net.cute_net\cn_server_destroy(input_server)
  ```

  **Implementation in header:** [cute_net.h:9133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9133) · [LMX adapter: net.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4121)

  Source: [cute_net.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-458) · [LMX adapter: net.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4121)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_8f6a5eb711991e9f).

  <a id="reading-method-capi_8f6a5eb711991e9f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L3969)

  **Call shape [`cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L3969):**

  ```lm2
  net.cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
  ```

  **Implementation in header:** [cute_net.h:9283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9283) · [LMX adapter: net.lm2:3961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3961)

  Source: [cute_net.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-510) · [LMX adapter: net.lm2:3961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3961)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_43dae543cc2f087d).

  <a id="reading-method-capi_43dae543cc2f087d"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L3956)

  **Call shape [`cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L3956):**

  ```lm2
  net.cute_net\cn_server_is_client_connected(input_server input_client_index)
  ```

  <a id="worked-capi_8a777f03aeffb190"></a>
  **LMX example · `cn_server_is_client_connected`**

  Record the answer from `cn_server_is_client_connected` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool net.cute_net\cn_server_is_client_connected(server client_index)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [cute_net.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9300) · [LMX adapter: net.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3949)

  Source: [cute_net.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-538) · [LMX adapter: net.lm2:3949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3949)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_8a777f03aeffb190).

  <a id="reading-method-capi_8a777f03aeffb190"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L8766)

  Initiates a connection to a foreign host. The peer returned will have not completed the connection until enet_host_service() notifies of an ENET_EVENT_TYPE_CONNECT event for the peer.

  **Result:** a peer representing the foreign host on success, NULL on failure

  **Call shape [`enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L8766):**

  ```lm2
  net.enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [host.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-184)

  Source: [host.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-174) · [enet.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-569) · [LMX adapter: net.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8752)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_cc3996afb49ea388).

  <a id="reading-method-capi_cc3996afb49ea388"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L9085)

  Creates a host for communicating to peers.

  **Result:** the host on success and NULL on failure

  **Call shape [`enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L9085):**

  ```lm2
  net.enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ENet will strategically drop packets on specific sides of a connection between hosts
  to ensure the host's bandwidth is not overwhelmed.  The bandwidth parameters also determine
  the window size of a connection which limits the amount of reliable packets that may be in transit
  at any given time.

  </details>

  **C implementation:** [host.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-29)

  Source: [host.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-13) · [enet.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-567) · [LMX adapter: net.lm2:9068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d2bf17e64f0360d4).

  <a id="reading-method-capi_d2bf17e64f0360d4"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L9188)

  Destroys the host and all resources associated with it.

  **Call shape [`enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L9188):**

  ```lm2
  net.enet\enet_host_destroy(input_arg1)
  ```

  **C implementation:** [host.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-141)

  Source: [host.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-137) · [enet.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-568) · [LMX adapter: net.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9177)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f2a35b058b676fe3).

  <a id="reading-method-capi_f2a35b058b676fe3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L8830)

  Request a disconnection from a peer. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

  **Call shape [`enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L8830):**

  ```lm2
  net.enet\enet_peer_disconnect(input_arg1 input_arg2)
  ```

  **C implementation:** [peer.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-538)

  Source: [peer.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-531) · [enet.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-588) · [LMX adapter: net.lm2:8822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8822)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_c325e5a3b04d492e).

  <a id="reading-method-capi_c325e5a3b04d492e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L8838)

  Request a disconnection from a peer, but only after all queued outgoing packets are sent. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

  **Call shape [`enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L8838):**

  ```lm2
  net.enet\enet_peer_disconnect_later(input_arg1 input_arg2)
  ```

  **C implementation:** [peer.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-592)

  Source: [peer.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-585) · [enet.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-590) · [LMX adapter: net.lm2:8822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8822)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_1950d17151ecb8c9).

  <a id="reading-method-capi_1950d17151ecb8c9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L8847)

  Force an immediate disconnection from a peer. No ENET_EVENT_DISCONNECT event will be generated. The foreign peer is not guaranteed to receive the disconnect notification, and is reset immediately upon return from this function.

  **Call shape [`enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L8847):**

  ```lm2
  net.enet\enet_peer_disconnect_now(input_arg1 input_arg2)
  ```

  **C implementation:** [peer.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-507)

  Source: [peer.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-499) · [enet.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-589) · [LMX adapter: net.lm2:8822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8822)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_6060085453caaf07).

  <a id="reading-method-capi_6060085453caaf07"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L9253)

  **Call shape [`enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L9253):**

  ```lm2
  net.enet\enet_peer_on_connect(input_arg1)
  ```

  **C implementation:** [peer.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-353)

  Source: [enet.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-601) · [LMX adapter: net.lm2:9248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9248) · [peer.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-353)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_41efd8f67f308ac1).

  <a id="reading-method-capi_41efd8f67f308ac1"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9259)

  **Call shape [`enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9259):**

  ```lm2
  net.enet\enet_peer_on_disconnect(input_arg1)
  ```

  **C implementation:** [peer.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-365)

  Source: [enet.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-602) · [LMX adapter: net.lm2:9248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9248) · [peer.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-365)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_59b59a7f1d84b768).

  <a id="reading-method-capi_59b59a7f1d84b768"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L9274)

  Forcefully disconnects a peer. The foreign host represented by the peer is not notified of the disconnection and will timeout on its connection to the local host.

  **Call shape [`enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L9274):**

  ```lm2
  net.enet\enet_peer_reset(input_arg1)
  ```

  **C implementation:** [peer.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-382)

  Source: [peer.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-376) · [enet.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-587) · [LMX adapter: net.lm2:9248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9248)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_00573c214da3068a).

  <a id="reading-method-capi_00573c214da3068a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L9280)

  **Call shape [`enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L9280):**

  ```lm2
  net.enet\enet_peer_reset_queues(input_arg1)
  ```

  **C implementation:** [peer.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-316)

  Source: [enet.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-593) · [LMX adapter: net.lm2:9248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9248) · [peer.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-316)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_daaa0ba8bd67a553).

  <a id="reading-method-capi_daaa0ba8bd67a553"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `host`, `peer`, `client_index`, `state`, `address_and_port` | Client/server/host/peer selects the object; client_index selects a server client. State is converted to text. Address_and_port supplies the server bind address or advertised public address. |
| `latency`, `jitter`, `drop_chance`, `duplicate_chance` | The simulator takes latency and jitter in seconds, and drop/duplicate probabilities from 0 to 1. |
| `incomingBandwidth`, `outgoingBandwidth`, `channelLimit`, `channelID`, `packet` | Bandwidth is in bytes per second; channelLimit limits channels. Broadcast sends packet to all peers on channelID. |
| `pingInterval`, `rtt`, `interval`, `acceleration`, `deceleration`, `timeoutLimit`, `timeoutMinimum`, `timeoutMaximum` | PingInterval, rtt, interval, and timeout bounds are milliseconds. Acceleration/deceleration adjust throttling; timeoutLimit is a multiplier used to determine timeout. |
| `compressor`, `outgoingCommand` | Compressor supplies compression functions and their state; outgoingCommand is a prepared protocol command for the peer queue. |

- [`net.cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3770)

  **Call shape [`cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3770):**

  ```lm2
  net.cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  **Implementation in header:** [cute_net.h:9069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9069) · [LMX adapter: net.lm2:3759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3759)

  Source: [cute_net.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-415) · [LMX adapter: net.lm2:3759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3759)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_74d57b9c65513642).

  <a id="reading-method-capi_74d57b9c65513642"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4083)

  **Call shape [`cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4083):**

  ```lm2
  net.cute_net\cn_client_get_incoming_kbps_estimate(input_client)
  ```

  **Implementation in header:** [cute_net.h:9084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9084) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  Source: [cute_net.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-418) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_1b1863732546e743).

  <a id="reading-method-capi_1b1863732546e743"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4089)

  **Call shape [`cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4089):**

  ```lm2
  net.cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
  ```

  **Implementation in header:** [cute_net.h:9089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9089) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  Source: [cute_net.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-419) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_68112a86a001af33).

  <a id="reading-method-capi_68112a86a001af33"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4101)

  **Call shape [`cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4101):**

  ```lm2
  net.cute_net\cn_client_get_rtt_estimate(input_client)
  ```

  **Implementation in header:** [cute_net.h:9079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9079) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  Source: [cute_net.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-417) · [LMX adapter: net.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4077)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_cf0e91312d94f8e9).

  <a id="reading-method-capi_cf0e91312d94f8e9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L4141)

  **Call shape [`cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L4141):**

  ```lm2
  net.cute_net\cn_client_state_get(input_client)
  ```

  **Implementation in header:** [cute_net.h:9046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9046) · [LMX adapter: net.lm2:4135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4135)

  Source: [cute_net.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-413) · [LMX adapter: net.lm2:4135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4135)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_7198be6c17b22e60).

  <a id="reading-method-capi_7198be6c17b22e60"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L3649)

  **Call shape [`cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L3649):**

  ```lm2
  net.cute_net\cn_client_state_string(input_state)
  ```

  **Implementation in header:** [cute_net.h:9051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9051) · [LMX adapter: net.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3644)

  Source: [cute_net.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-414) · [LMX adapter: net.lm2:3644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3644)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_e9cea56344ef5cc6).

  <a id="reading-method-capi_e9cea56344ef5cc6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L4072)

  **Call shape [`cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L4072):**

  ```lm2
  net.cute_net\cn_server_config_defaults()
  ```

  **Implementation in header:** [cute_net.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-446) · [LMX adapter: net.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4067)

  Source: [cute_net.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-446) · [LMX adapter: net.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4067)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_0550ec2dc5571007).

  <a id="reading-method-capi_0550ec2dc5571007"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3901)

  **Call shape [`cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L3901):**

  ```lm2
  net.cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
  ```

  **Implementation in header:** [cute_net.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9311) · [LMX adapter: net.lm2:3891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3891)

  Source: [cute_net.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-557) · [LMX adapter: net.lm2:3891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3891)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_812d61668d1143ec).

  <a id="reading-method-capi_812d61668d1143ec"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3927)

  **Call shape [`cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3927):**

  ```lm2
  net.cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
  ```

  **Implementation in header:** [cute_net.h:9328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9328) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  Source: [cute_net.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-560) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_9b1f695c0e60fe5a).

  <a id="reading-method-capi_9b1f695c0e60fe5a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3933)

  **Call shape [`cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L3933):**

  ```lm2
  net.cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
  ```

  **Implementation in header:** [cute_net.h:9334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9334) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  Source: [cute_net.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-561) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_33c9fc421c204c25).

  <a id="reading-method-capi_33c9fc421c204c25"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L3945)

  **Call shape [`cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L3945):**

  ```lm2
  net.cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
  ```

  **Implementation in header:** [cute_net.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9322) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  Source: [cute_net.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-559) · [LMX adapter: net.lm2:3920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3920)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5ff53d56cff5b272).

  <a id="reading-method-capi_5ff53d56cff5b272"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3866)

  WARNING -- For test/dev builds only!

  **Call shape [`cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L3866):**

  ```lm2
  net.cute_net\cn_server_set_public_ip(input_server input_address_and_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If your server runs in the cloud with a public ip (highly recommended) this function is not at all necessary. However,
  for testing purposes a lot of developers want to start out with port forwarding on their personal machine. Unfortunately
  routers nowadays will likely act as your public IP. The connect token a client uses must use the router's IP address. As
  the token is opened up by the server the server will notice it's local IP (something like 192.168.1.3) will not match the
  the server's public ip listed in the connect token, causing a disconnect.

  Instead you may specify the server to match against it's *local IP*, instead of the public IP. This of course compromises
  the entire security design, but it's a great way to get going before learning how to setup a proper dedicated server with
  a real public IP address.

  For some more info/context you can see the original GitHub issue on this topic: https://github.com/RandyGaul/cute_headers/issues/344

  </details>

  **Implementation in header:** [cute_net.h:9305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9305) · [LMX adapter: net.lm2:3859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3859)

  Source: [cute_net.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-540) · [LMX adapter: net.lm2:3859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3859) · [cute_net.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-555) · [LMX adapter: net.lm2:3859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3859)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_5f50bd2ed16fd54f).

  <a id="reading-method-capi_5f50bd2ed16fd54f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3855)

  Starts up the server, ready to receive new client connections.

  **Call shape [`cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L3855):**

  ```lm2
  net.cute_net\cn_server_start(input_server input_address_and_port)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note that not all users will be able to access an ipv6 server address, so it might
  be good to also provide a way to connect through ipv4.

  </details>

  **Implementation in header:** [cute_net.h:9143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9143) · [LMX adapter: net.lm2:3847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3847)

  Source: [cute_net.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-460) · [LMX adapter: net.lm2:3847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3847) · [cute_net.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-466) · [LMX adapter: net.lm2:3847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3847)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_ea836941380d6452).

  <a id="reading-method-capi_ea836941380d6452"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L4130)

  **Call shape [`cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L4130):**

  ```lm2
  net.cute_net\cn_server_stop(input_server)
  ```

  **Implementation in header:** [cute_net.h:9160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9160) · [LMX adapter: net.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4121)

  Source: [cute_net.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-467) · [LMX adapter: net.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4121)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_7a97c4baaa8f5669).

  <a id="reading-method-capi_7a97c4baaa8f5669"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L8702)

  Adjusts the bandwidth limits of a host. the incoming and outgoing bandwidth parameters are identical in function to those specified in enet_host_create().

  **Call shape [`enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L8702):**

  ```lm2
  net.enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [host.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-331)

  Source: [host.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-323) · [enet.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-577) · [LMX adapter: net.lm2:8693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8693)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_66940a52dc133bf4).

  <a id="reading-method-capi_66940a52dc133bf4"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L9182)

  **Call shape [`enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L9182):**

  ```lm2
  net.enet\enet_host_bandwidth_throttle(input_arg1)
  ```

  **C implementation:** [host.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-339)

  Source: [enet.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-578) · [LMX adapter: net.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9177) · [host.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-339)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_cfc8bbf50881d96e).

  <a id="reading-method-capi_cfc8bbf50881d96e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L8716)

  Queues a packet to be sent to all peers associated with the host.

  **Call shape [`enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L8716):**

  ```lm2
  net.enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [host.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-272)

  Source: [host.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-266) · [enet.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-573) · [LMX adapter: net.lm2:8707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8707)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_4dcc7ce8c879559e).

  <a id="reading-method-capi_4dcc7ce8c879559e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L8791)

  Limits the maximum allowed channels of future incoming connections.

  **Call shape [`enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L8791):**

  ```lm2
  net.enet\enet_host_channel_limit(input_arg1 input_arg2)
  ```

  <a id="worked-capi_031a97569f2c730e"></a>
  **LMX example · `enet_host_channel_limit`**

  Count calls to `enet_host_channel_limit` while processing the next item.

  ```lm2
  if: hasItem
      net.enet\enet_host_channel_limit(inputENetHost1 inputSizeT2)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [host.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-311)

  Source: [host.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-306) · [enet.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-576) · [LMX adapter: net.lm2:8783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8783)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_031a97569f2c730e).

  <a id="reading-method-capi_031a97569f2c730e"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L8778)

  Sets the packet compressor the host should use to compress and decompress packets.

  **Call shape [`enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L8778):**

  ```lm2
  net.enet\enet_host_compress(input_arg1 input_arg2)
  ```

  **C implementation:** [host.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-295)

  Source: [host.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-290) · [enet.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-574) · [LMX adapter: net.lm2:8771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8771)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_07cc1209f93ed7b7).

  <a id="reading-method-capi_07cc1209f93ed7b7"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L9205)

  Sets the packet compressor the host should use to the default range coder.

  **Result:** 0 on success, < 0 on failure

  **Call shape [`enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L9205):**

  ```lm2
  net.enet\enet_host_compress_with_range_coder(input_host)
  ```

  **C implementation:** [compress.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-638)

  Source: [compress.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-633) · [enet.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-575) · [LMX adapter: net.lm2:9198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9198)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_9c5b94a085865ed4).

  <a id="reading-method-capi_9c5b94a085865ed4"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L9173)

  **Call shape [`enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L9173):**

  ```lm2
  net.enet\enet_host_random(input_arg1)
  ```

  **C implementation:** [host.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-165)

  Source: [enet.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-580) · [LMX adapter: net.lm2:9167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9167) · [host.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f654efcba3a07e3f).

  <a id="reading-method-capi_f654efcba3a07e3f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L9116)

  **Call shape [`enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L9116):**

  ```lm2
  net.enet\enet_host_random_seed()
  ```

  **C implementation — source variants:** [unix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-78) · [win32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-46)

  Source: [enet.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-579) · [LMX adapter: net.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9111)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_77aa20150b1ea626).

  <a id="reading-method-capi_77aa20150b1ea626"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L9244)

  **Call shape [`enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L9244):**

  ```lm2
  net.enet\enet_peer_has_outgoing_commands(input_arg1)
  ```

  **C implementation:** [peer.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-575)

  Source: [enet.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-594) · [LMX adapter: net.lm2:9238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9238) · [peer.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-575)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_5ae0330c30d19e1f).

  <a id="reading-method-capi_5ae0330c30d19e1f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L9267)

  Sends a ping request to a peer. ping requests factor into the mean round trip time as designated by the roundTripTime field in the ENetPeer structure. ENet automatically pings all connected peers at regular intervals, however, this function may be called to ensure more frequent ping requests.

  **Call shape [`enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L9267):**

  ```lm2
  net.enet\enet_peer_ping(input_arg1)
  ```

  **C implementation:** [peer.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-446)

  Source: [peer.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-438) · [enet.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-584) · [LMX adapter: net.lm2:9248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9248)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_5c9e4bc633700f75).

  <a id="reading-method-capi_5c9e4bc633700f75"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L8854)

  Sets the interval at which pings will be sent to a peer.

  **Call shape [`enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L8854):**

  ```lm2
  net.enet\enet_peer_ping_interval(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Pings are used both to monitor the liveness of the connection and also to dynamically
  adjust the throttle during periods of low traffic so that the throttle has reasonable
  responsiveness during traffic spikes.

  </details>

  **C implementation:** [peer.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-469)

  Source: [peer.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-459) · [enet.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-585) · [LMX adapter: net.lm2:8822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8822)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_3c4113e5ab3f07b0).

  <a id="reading-method-capi_3c4113e5ab3f07b0"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L8929)

  **Call shape [`enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L8929):**

  ```lm2
  net.enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
  ```

  **C implementation:** [peer.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-637)

  Source: [enet.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-595) · [LMX adapter: net.lm2:8921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8921) · [peer.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-637)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_58e11d7479c3fa9c).

  <a id="reading-method-capi_58e11d7479c3fa9c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L8818)

  **Call shape [`enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L8818):**

  ```lm2
  net.enet\enet_peer_throttle(input_arg1 input_arg2)
  ```

  **C implementation:** [peer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-62)

  Source: [enet.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-592) · [LMX adapter: net.lm2:8810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8810) · [peer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_4843059d4dc2777a).

  <a id="reading-method-capi_4843059d4dc2777a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L8869)

  Configures throttle parameter for a peer.

  **Call shape [`enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L8869):**

  ```lm2
  net.enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unreliable packets are dropped by ENet in response to the varying conditions
  of the Internet connection to the peer. The throttle represents a probability
  that an unreliable packet should not be dropped and thus sent by ENet to the peer. The lowest mean round trip time from the sending of a reliable packet to the
  receipt of its acknowledgement is measured over an amount of time specified by
  the interval parameter in milliseconds.

  If a measured round trip time happens to
  be significantly less than the mean round trip time measured over the interval,
  then the throttle probability is increased to allow more traffic by an amount
  specified in the acceleration parameter, which is a ratio to the ENET_PEER_PACKET_THROTTLE_SCALE
  constant.

  If a measured round trip time happens to be significantly greater than
  the mean round trip time measured over the interval, then the throttle probability
  is decreased to limit traffic by an amount specified in the deceleration parameter, which
  is a ratio to the ENET_PEER_PACKET_THROTTLE_SCALE constant. When the throttle has
  a value of ENET_PEER_PACKET_THROTTLE_SCALE, no unreliable packets are dropped by
  ENet, and so 100% of all unreliable packets will be sent. When the throttle has a
  value of 0, all unreliable packets are dropped by ENet, and so 0% of all unreliable
  packets will be sent.

  Intermediate values for the throttle represent intermediate
  probabilities between 0% and 100% of unreliable packets being sent. The bandwidth
  limits of the local and foreign hosts are taken into account to determine a
  sensible limit for the throttle probability above which it should not raise even in
  the best of conditions.

  </details>

  **C implementation:** [peer.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-43)

  Source: [peer.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-13) · [enet.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-591) · [LMX adapter: net.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8859)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_d8eaace214de8a19).

  <a id="reading-method-capi_d8eaace214de8a19"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L8878)

  Sets the timeout parameters for a peer.

  **Call shape [`enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L8878):**

  ```lm2
  net.enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The timeout parameter control how and when a peer will timeout from a failure to acknowledge
  reliable traffic. Timeout values use an exponential backoff mechanism, where if a reliable
  packet is not acknowledge within some multiple of the average RTT plus a variance tolerance,
  the timeout will be doubled until it reaches a set limit. If the timeout is thus at this
  limit and reliable packets have been sent but not acknowledged within a certain minimum time
  period, the peer will be disconnected. Alternatively, if reliable packets have been sent
  but not acknowledged for a certain maximum time period, the peer will be disconnected regardless
  of the current timeout limit value.

  </details>

  **C implementation:** [peer.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-492)

  Source: [peer.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-474) · [enet.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-586) · [LMX adapter: net.lm2:8859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8859)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_dab361d10782627b).

  <a id="reading-method-capi_dab361d10782627b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `peer`, `client_index` | The connection object and, for a Cute Net server, the recipient index. |
| `packet`, `size`, `send_reliably`, `channelID` | Cute Net send reads size bytes from packet; send_reliably selects reliable delivery. ENet send takes a packet and channel number; receive returns a packet directly and its channelID through a pointer. |

- [`net.cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L3754)

  Sends a packet to the server. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

  **Call shape [`cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L3754):**

  ```lm2
  net.cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `send_reliably` as true means the packet will be sent reliably an in-order relative to other
  reliable packets. Under packet loss the packet will continually be sent until an acknowledgement
  from the server is received. False means to send a typical UDP packet, with no special mechanisms
  regarding packet loss.

  Reliable packets are significantly more expensive than unreliable packets, so try to send any data
  that can be lost due to packet loss as an unreliable packet. Of course, some packets are required
  to be sent, and so reliable is appropriate. As an optimization some kinds of data, such as frequent
  transform updates, can be sent unreliably.

  Will return an error result if the packet cannot be queued up for some reason. This typically means
  you are sending way too much data to the other end and need to slow down.

  IMPORTANT NOTE -- If you send reliable packets you _MUST_ be sending packets both to the server
  and to the client. Two-way communication is required. If you only send reliable
  packets one-way, it will never hear back from the other end whether or not those
  packets safely arrived, and you will stall the connection. It's recommended to
  constantly send packets back and forth each game tick. Each packet can confirm
  32 other packets, so as a rule of thumb make sure you are sending at least one
  packet for every 16 received.

  </details>

  **Implementation in header:** [cute_net.h:9035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9035) · [LMX adapter: net.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3739)

  Source: [cute_net.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-372) · [LMX adapter: net.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3739) · [cute_net.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-397) · [LMX adapter: net.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3739)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_afdd0f2a9111ebd6).

  <a id="reading-method-capi_afdd0f2a9111ebd6"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L3886)

  Sends a packet to the client. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

  **Call shape [`cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L3886):**

  ```lm2
  net.cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `send_reliably` as true means the packet will be sent reliably an in-order relative to other
  reliable packets. Under packet loss the packet will continually be sent until an acknowledgement
  from the client is received. False means to send a typical UDP packet, with no special mechanisms
  regarding packet loss.

  Reliable packets are significantly more expensive than unreliable packets, so try to send any data
  that can be lost due to packet loss as an unreliable packet. Of course, some packets are required
  to be sent, and so reliable is appropriate. As an optimization some kinds of data, such as frequent
  transform updates, can be sent unreliably.

  Will return an error result if the packet cannot be queued up for some reason. This typically means
  you are sending way too much data to the other end and need to slow down.

  IMPORTANT NOTE -- If you send reliable packets you _MUST_ be sending packets both to the server
  and to the client. Two-way communication is required. If you only send reliable
  packets one-way, it will never hear back from the other end whether or not those
  packets safely arrived, and you will stall the connection. It's recommended to
  constantly send packets back and forth each game tick. Each packet can confirm
  32 other packets, so as a rule of thumb make sure you are sending at least one
  packet for every 16 received.

  </details>

  **Implementation in header:** [cute_net.h:9290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9290) · [LMX adapter: net.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3871)

  Source: [cute_net.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-512) · [LMX adapter: net.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3871) · [cute_net.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-537) · [LMX adapter: net.lm2:3871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3871)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_7ada3ae9978b32df).

  <a id="reading-method-capi_7ada3ae9978b32df"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L9000)

  Attempts to dequeue any incoming queued packet.

  **Result:** a pointer to the packet, or NULL if there are no available incoming queued packets

  **Call shape [`enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L9000):**

  ```lm2
  net.enet\enet_peer_receive(input_arg1 input_channelID)
  ```

  <a id="worked-capi_289a493a5e43989a"></a>
  **LMX example · `enet_peer_receive`**

  Save the address returned by `enet_peer_receive` and check it before accessing the data.

  ```lm2
  address :@net.enet\ENetPacket net.enet\enet_peer_receive(inputENetPeer1 channelID)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [peer.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-230)

  Source: [peer.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-224) · [enet.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-583) · [LMX adapter: net.lm2:8991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8991)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_289a493a5e43989a).

  <a id="reading-method-capi_289a493a5e43989a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L8894)

  Queues a packet to be sent.

  **Result:** 0 on success
  < 0 on failure

  **Call shape [`enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L8894):**

  ```lm2
  net.enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_f0b12ca441a9b669"></a>
  **LMX example · `enet_peer_send`**

  payload is the four bytes PING. The packet is created with flags 0. peer is a connected ENet peer.

  ```lm2
  payload :[]uchar [80 73 78 71]
  packet :@net.enet\ENetPacket net.enet\enet_packet_create(@payload[0] 4 0)
  net.enet\enet_peer_send(peer 0 packet)
  ```

  On success ENet takes packet ownership. On failure the caller remains responsible. Subsequent service calls advance the queue.

  <details>
  <summary>Details from the library documentation</summary>

  On success, ENet will assume ownership of the packet, and so enet_packet_destroy
  should not be called on it thereafter. On failure, the caller still must destroy
  the packet on its own as ENet has not queued the packet. The caller can also
  check the packet's referenceCount field after sending to check if ENet queued
  the packet and thus incremented the referenceCount.

  </details>

  **C implementation:** [peer.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-107)

  Source: [peer.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-92) · [enet.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-582) · [LMX adapter: net.lm2:8883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8883)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_f0b12ca441a9b669).

  <a id="reading-method-capi_f0b12ca441a9b669"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `host`, `peer`, `event` | The connection object to service; event receives the next Cute Net or ENet event. |
| `dt`, `current_time`, `timeout` | Dt is elapsed time in seconds; current_time is Unix time in seconds. ENet service waits at most timeout milliseconds. |
| `channel`, `queuedCommand`, `command`, `sentTime` | Channel selects the incoming-command queue; queuedCommand/command supplies the command. SentTime is the timestamp of the ENet packet being acknowledged. |
| `data`, `dataLength`, `flags`, `fragmentCount`, `packet`, `offset`, `length` | An incoming command reads dataLength bytes of data with flags and fragmentCount. An outgoing command references length bytes of packet starting at offset. |

- [`net.cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L3786)

  You should call this one per game loop after calling `cn_client_connect`.

  **Call shape [`cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L3786):**

  ```lm2
  net.cute_net\cn_client_update(input_client input_dt input_current_time)
  ```

  **Implementation in header:** [cute_net.h:8998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8998) · [LMX adapter: net.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3775)

  Source: [cute_net.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-360) · [LMX adapter: net.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3775) · [cute_net.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-363) · [LMX adapter: net.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3775)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_d0044db4a141c00b).

  <a id="reading-method-capi_d0044db4a141c00b"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L3997)

  Server events notify of when a client connects/disconnects, or has sent a payload packet. You must free the payload packets with `cn_server_free_packet` when done.

  **Call shape [`cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L3997):**

  ```lm2
  net.cute_net\cn_server_pop_event(input_server input_event)
  ```

  <a id="worked-capi_8d16859e2d296079"></a>
  **LMX example · `cn_server_pop_event`**

  Record the answer from `cn_server_pop_event` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool net.cute_net\cn_server_pop_event(server event)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [cute_net.h:9271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9271) · [LMX adapter: net.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3987)

  Source: [cute_net.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-502) · [LMX adapter: net.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3987) · [cute_net.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-506) · [LMX adapter: net.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3987)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_8d16859e2d296079).

  <a id="reading-method-capi_8d16859e2d296079"></a>

  [Explore: How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en)

- [`net.cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L3915)

  **Call shape [`cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L3915):**

  ```lm2
  net.cute_net\cn_server_update(input_server input_dt input_current_time)
  ```

  **Implementation in header:** [cute_net.h:9188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9188) · [LMX adapter: net.lm2:3906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3906)

  Source: [cute_net.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-509) · [LMX adapter: net.lm2:3906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3906)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_net.md#method-capi_f24880ae276fdf53).

  <a id="reading-method-capi_f24880ae276fdf53"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L8730)

  Checks for any queued events on the host and dispatches one if available.

  **Result:** > 0 if an event was dispatched
  0 if no events are available
  < 0 on failure

  **Call shape [`enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L8730):**

  ```lm2
  net.enet\enet_host_check_events(input_arg1 input_arg2)
  ```

  **C implementation:** [protocol.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1769)

  Source: [protocol.c:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1759) · [enet.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-570) · [LMX adapter: net.lm2:8721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8721)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_9231fb418f86124f).

  <a id="reading-method-capi_9231fb418f86124f"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L9194)

  Sends any queued packets on the host specified to its designated peers.

  **Call shape [`enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L9194):**

  ```lm2
  net.enet\enet_host_flush(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function need only be used in circumstances where one wishes to send queued packets earlier than in a call to enet_host_service().

  </details>

  **C implementation:** [protocol.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1752)

  Source: [protocol.c:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1745) · [enet.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-572) · [LMX adapter: net.lm2:9177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9177)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_176ee1420728e47a).

  <a id="reading-method-capi_176ee1420728e47a"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L8747)

  Waits for events on the host specified and shuttles packets between the host and its peers.

  **Result:** > 0 if an event occurred within the specified time limit
  0 if no event occurred
  < 0 on failure

  **Call shape [`enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L8747):**

  ```lm2
  net.enet\enet_host_service(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_3153064a9e075cfd"></a>
  **LMX example · `enet_host_service`**

  The fragment prepares an ENetEvent. host is a created ENetHost; timeout 0 does not wait for a new event.

  ```lm2
  net.enet\enet_initialize()
  event :net.enet\ENetEvent
  net.enet\enet_host_service(host @event 0)
  ```

  A positive result reports an event, zero means none is ready, and a negative result means failure. Service also advances transport work.

  <details>
  <summary>Details from the library documentation</summary>

  enet_host_service should be called fairly regularly for adequate performance

  </details>

  **C implementation:** [protocol.c:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1794)

  Source: [protocol.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1780) · [enet.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-571) · [LMX adapter: net.lm2:8735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8735)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_3153064a9e075cfd).

  <a id="reading-method-capi_3153064a9e075cfd"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8908)

  **Call shape [`enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8908):**

  ```lm2
  net.enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [peer.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-808)

  Source: [enet.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-600) · [LMX adapter: net.lm2:8899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8899) · [peer.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-808)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_7dc1e2c6dd57cb4c).

  <a id="reading-method-capi_7dc1e2c6dd57cb4c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8916)

  **Call shape [`enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L8916):**

  ```lm2
  net.enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [peer.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-725)

  Source: [enet.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-599) · [LMX adapter: net.lm2:8899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8899) · [peer.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-725)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_121daf251e11445c).

  <a id="reading-method-capi_121daf251e11445c"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L8966)

  **Call shape [`enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L8966):**

  ```lm2
  net.enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [peer.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-605)

  Source: [enet.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-598) · [LMX adapter: net.lm2:8955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8955) · [peer.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-605)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_eb73d3dd42a634a3).

  <a id="reading-method-capi_eb73d3dd42a634a3"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L8950)

  **Call shape [`enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L8950):**

  ```lm2
  net.enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [peer.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-847)

  Source: [enet.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-597) · [LMX adapter: net.lm2:8934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8934) · [peer.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-847)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_7160313a754e0c09).

  <a id="reading-method-capi_7160313a754e0c09"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`net.enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L8986)

  **Call shape [`enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L8986):**

  ```lm2
  net.enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [peer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-706)

  Source: [enet.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-596) · [LMX adapter: net.lm2:8971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8971) · [peer.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-706)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_enet.md#method-capi_28692119266604f9).

  <a id="reading-method-capi_28692119266604f9"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
