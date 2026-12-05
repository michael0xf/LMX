# Peer communication

Peer communication — the cute_net and ENet libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A peer maintains a connection, packet queues and delivery state. The application regularly services events, receives packets and sends its own. Latency, loss and bandwidth statistics describe the exchange.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L4310) | Client/server packet transport, endpoint values and connection tokens. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L9234) | Reliable packet delivery over UDP and connection management. |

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

- [`net\cn_client_connect`](../../docs/core_catalog/bindings/net.lm2#L4620) — The client will make an attempt to connect to all servers listed in the connect token, one after another.
- [`net\cn_client_create`](../../docs/core_catalog/bindings/net.lm2#L4484)
- [`net\cn_client_destroy`](../../docs/core_catalog/bindings/net.lm2#L4579)
- [`net\cn_client_disconnect`](../../docs/core_catalog/bindings/net.lm2#L4584)
- [`net\cn_server_create`](../../docs/core_catalog/bindings/net.lm2#L4548)
- [`net\cn_server_destroy`](../../docs/core_catalog/bindings/net.lm2#L4686)
- [`net\cn_server_disconnect_client`](../../docs/core_catalog/bindings/net.lm2#L4428)
- [`net\cn_server_is_client_connected`](../../docs/core_catalog/bindings/net.lm2#L4415)
- [`net\enet_host_connect`](../../docs/core_catalog/bindings/net.lm2#L9452)
- [`net\enet_host_create`](../../docs/core_catalog/bindings/net.lm2#L9515)
- [`net\enet_host_destroy`](../../docs/core_catalog/bindings/net.lm2#L9716)
- [`net\enet_peer_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9558)
- [`net\enet_peer_disconnect_later`](../../docs/core_catalog/bindings/net.lm2#L9563)
- [`net\enet_peer_disconnect_now`](../../docs/core_catalog/bindings/net.lm2#L9568)
- [`net\enet_peer_on_connect`](../../docs/core_catalog/bindings/net.lm2#L9751)
- [`net\enet_peer_on_disconnect`](../../docs/core_catalog/bindings/net.lm2#L9756)
- [`net\enet_peer_reset`](../../docs/core_catalog/bindings/net.lm2#L9766)
- [`net\enet_peer_reset_queues`](../../docs/core_catalog/bindings/net.lm2#L9771)

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `host`, `peer`, `client_index`, `state`, `address_and_port` | Client/server/host/peer selects the object; client_index selects a server client. State is converted to text. Address_and_port supplies the server bind address or advertised public address. |
| `latency`, `jitter`, `drop_chance`, `duplicate_chance` | The simulator takes latency and jitter in seconds, and drop/duplicate probabilities from 0 to 1. |
| `incomingBandwidth`, `outgoingBandwidth`, `channelLimit`, `channelID`, `packet` | Bandwidth is in bytes per second; channelLimit limits channels. Broadcast sends packet to all peers on channelID. |
| `pingInterval`, `rtt`, `interval`, `acceleration`, `deceleration`, `timeoutLimit`, `timeoutMinimum`, `timeoutMaximum` | PingInterval, rtt, interval, and timeout bounds are milliseconds. Acceleration/deceleration adjust throttling; timeoutLimit is a multiplier used to determine timeout. |
| `compressor`, `outgoingCommand` | Compressor supplies compression functions and their state; outgoingCommand is a prepared protocol command for the peer queue. |

- [`net\cn_client_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L4333)
- [`net\cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4589)
- [`net\cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4594)
- [`net\cn_client_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4604)
- [`net\cn_client_state_get`](../../docs/core_catalog/bindings/net.lm2#L4609)
- [`net\cn_client_state_string`](../../docs/core_catalog/bindings/net.lm2#L4568)
- [`net\cn_server_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L4526)
- [`net\cn_server_enable_network_simulator`](../../docs/core_catalog/bindings/net.lm2#L4347)
- [`net\cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4395)
- [`net\cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/bindings/net.lm2#L4400)
- [`net\cn_server_get_rtt_estimate`](../../docs/core_catalog/bindings/net.lm2#L4410)
- [`net\cn_server_set_public_ip`](../../docs/core_catalog/bindings/net.lm2#L4702)
- [`net\cn_server_start`](../../docs/core_catalog/bindings/net.lm2#L4707) — Starts up the server, ready to receive new client connections.
- [`net\cn_server_stop`](../../docs/core_catalog/bindings/net.lm2#L4691)
- [`net\enet_host_bandwidth_limit`](../../docs/core_catalog/bindings/net.lm2#L9591)
- [`net\enet_host_bandwidth_throttle`](../../docs/core_catalog/bindings/net.lm2#L9711)
- [`net\enet_host_broadcast`](../../docs/core_catalog/bindings/net.lm2#L9541)
- [`net\enet_host_channel_limit`](../../docs/core_catalog/bindings/net.lm2#L9495)
- [`net\enet_host_compress`](../../docs/core_catalog/bindings/net.lm2#L9792)
- [`net\enet_host_compress_with_range_coder`](../../docs/core_catalog/bindings/net.lm2#L9835)
- [`net\enet_host_random`](../../docs/core_catalog/bindings/net.lm2#L9726)
- [`net\enet_host_random_seed`](../../docs/core_catalog/bindings/net.lm2#L9632)
- [`net\enet_peer_has_outgoing_commands`](../../docs/core_catalog/bindings/net.lm2#L9746)
- [`net\enet_peer_ping`](../../docs/core_catalog/bindings/net.lm2#L9761)
- [`net\enet_peer_ping_interval`](../../docs/core_catalog/bindings/net.lm2#L9573)
- [`net\enet_peer_setup_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9797)
- [`net\enet_peer_throttle`](../../docs/core_catalog/bindings/net.lm2#L9578)
- [`net\enet_peer_throttle_configure`](../../docs/core_catalog/bindings/net.lm2#L9605)
- [`net\enet_peer_timeout`](../../docs/core_catalog/bindings/net.lm2#L9610)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `peer`, `client_index` | The connection object and, for a Cute Net server, the recipient index. |
| `packet`, `size`, `send_reliably`, `channelID` | Cute Net send reads size bytes from packet; send_reliably selects reliable delivery. ENet send takes a packet and channel number; receive returns a packet directly and its channelID through a pointer. |

- [`net\cn_client_send`](../../docs/core_catalog/bindings/net.lm2#L4455) — Sends a packet to the server.
- [`net\cn_server_send`](../../docs/core_catalog/bindings/net.lm2#L4470) — Sends a packet to the client.
- [`net\enet_peer_receive`](../../docs/core_catalog/bindings/net.lm2#L9825)
- [`net\enet_peer_send`](../../docs/core_catalog/bindings/net.lm2#L9546)

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

| Arguments | Purpose and use |
| --- | --- |
| `client`, `server`, `host`, `peer`, `event` | The connection object to service; event receives the next Cute Net or ENet event. |
| `dt`, `current_time`, `timeout` | Dt is elapsed time in seconds; current_time is Unix time in seconds. ENet service waits at most timeout milliseconds. |
| `channel`, `queuedCommand`, `command`, `sentTime` | Channel selects the incoming-command queue; queuedCommand/command supplies the command. SentTime is the timestamp of the ENet packet being acknowledged. |
| `data`, `dataLength`, `flags`, `fragmentCount`, `packet`, `offset`, `length` | An incoming command reads dataLength bytes of data with flags and fragmentCount. An outgoing command references length bytes of packet starting at offset. |

- [`net\cn_client_update`](../../docs/core_catalog/bindings/net.lm2#L4360) — You should call this one per game loop after calling `cn_client_connect`.
- [`net\cn_server_pop_event`](../../docs/core_catalog/bindings/net.lm2#L4718) — Server events notify of when a client connects/disconnects, or has sent a payload packet.
- [`net\cn_server_update`](../../docs/core_catalog/bindings/net.lm2#L4372)
- [`net\enet_host_check_events`](../../docs/core_catalog/bindings/net.lm2#L9787)
- [`net\enet_host_flush`](../../docs/core_catalog/bindings/net.lm2#L9721)
- [`net\enet_host_service`](../../docs/core_catalog/bindings/net.lm2#L9465)
- [`net\enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/bindings/net.lm2#L9809)
- [`net\enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/bindings/net.lm2#L9814)
- [`net\enet_peer_queue_acknowledgement`](../../docs/core_catalog/bindings/net.lm2#L9478)
- [`net\enet_peer_queue_incoming_command`](../../docs/core_catalog/bindings/net.lm2#L9389)
- [`net\enet_peer_queue_outgoing_command`](../../docs/core_catalog/bindings/net.lm2#L9373)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
