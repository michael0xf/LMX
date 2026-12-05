# Peer communication

Peer communication — the cute_net and ENet libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

A peer maintains a connection, packet queues and delivery state. The application regularly services events, receives packets and sends its own. Latency, loss and bandwidth statistics describe the exchange.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Client/server packet transport, endpoint values and connection tokens. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | Reliable packet delivery over UDP and connection management. |

<a id="purpose-peer"></a>
## Peer communication

### Connection and its state

Creation, address binding and connect or listen prepare a connection for communication.

- `net\cn_client_connect` — The client will make an attempt to connect to all servers listed in the connect token, one after another.
- `net\cn_client_create`
- `net\cn_client_destroy`
- `net\cn_client_disconnect`
- `net\cn_server_create`
- `net\cn_server_destroy`
- `net\cn_server_disconnect_client`
- `net\cn_server_is_client_connected`
- `net\enet_host_connect`
- `net\enet_host_create`
- `net\enet_host_destroy`
- `net\enet_peer_disconnect`
- `net\enet_peer_disconnect_later`
- `net\enet_peer_disconnect_now`
- `net\enet_peer_on_connect`
- `net\enet_peer_on_disconnect`
- `net\enet_peer_reset`
- `net\enet_peer_reset_queues`

### Connection options

Options control timeouts, buffer sizes and how a connection is serviced.

- `net\cn_client_enable_network_simulator`
- `net\cn_client_get_incoming_kbps_estimate`
- `net\cn_client_get_outgoing_kbps_estimate`
- `net\cn_client_get_rtt_estimate`
- `net\cn_client_state_get`
- `net\cn_client_state_string`
- `net\cn_server_config_defaults`
- `net\cn_server_enable_network_simulator`
- `net\cn_server_get_incoming_kbps_estimate`
- `net\cn_server_get_outgoing_kbps_estimate`
- `net\cn_server_get_rtt_estimate`
- `net\cn_server_set_public_ip`
- `net\cn_server_start` — Starts up the server, ready to receive new client connections.
- `net\cn_server_stop`
- `net\enet_host_bandwidth_limit`
- `net\enet_host_bandwidth_throttle`
- `net\enet_host_broadcast`
- `net\enet_host_channel_limit`
- `net\enet_host_compress`
- `net\enet_host_compress_with_range_coder`
- `net\enet_host_random`
- `net\enet_host_random_seed`
- `net\enet_peer_has_outgoing_commands`
- `net\enet_peer_ping`
- `net\enet_peer_ping_interval`
- `net\enet_peer_setup_outgoing_command`
- `net\enet_peer_throttle`
- `net\enet_peer_throttle_configure`
- `net\enet_peer_timeout`

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

- `net\cn_client_send` — Sends a packet to the server.
- `net\cn_server_send` — Sends a packet to the client.
- `net\enet_peer_receive`
- `net\enet_peer_send`

### Queues and event servicing

Queues retain pending work and event servicing advances communication.

- `net\cn_client_update` — You should call this one per game loop after calling `cn_client_connect`.
- `net\cn_server_pop_event` — Server events notify of when a client connects/disconnects, or has sent a payload packet.
- `net\cn_server_update`
- `net\enet_host_check_events`
- `net\enet_host_flush`
- `net\enet_host_service`
- `net\enet_peer_dispatch_incoming_reliable_commands`
- `net\enet_peer_dispatch_incoming_unreliable_commands`
- `net\enet_peer_queue_acknowledgement`
- `net\enet_peer_queue_incoming_command`
- `net\enet_peer_queue_outgoing_command`

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
