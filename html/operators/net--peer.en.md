# Peer communication

Peer communication — the cute_net and ENet libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx) |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_enet.lmx) |

<a id="purpose-peer"></a>
## Peer communication

- [`net\cn_client_connect`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L158) — The client will make an attempt to connect to all servers listed in the connect token, one after another.
- [`net\cn_client_create`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L159)
- [`net\cn_client_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L160)
- [`net\cn_client_disconnect`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L161)
- [`net\cn_client_enable_network_simulator`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L162)
- [`net\cn_client_get_incoming_kbps_estimate`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L164)
- [`net\cn_client_get_outgoing_kbps_estimate`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L165)
- [`net\cn_client_get_rtt_estimate`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L167)
- [`net\cn_client_send`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L169) — Sends a packet to the server.
- [`net\cn_client_state_get`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L173)
- [`net\cn_client_state_string`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L174)
- [`net\cn_client_update`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L175) — You should call this one per game loop after calling `cn_client_connect`.
- [`net\cn_server_config_defaults`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L347)
- [`net\cn_server_create`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L348)
- [`net\cn_server_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L349)
- [`net\cn_server_disconnect_client`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L350)
- [`net\cn_server_enable_network_simulator`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L351)
- [`net\cn_server_get_incoming_kbps_estimate`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L353)
- [`net\cn_server_get_outgoing_kbps_estimate`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L354)
- [`net\cn_server_get_rtt_estimate`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L356)
- [`net\cn_server_is_client_connected`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L357)
- [`net\cn_server_pop_event`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L358) — Server events notify of when a client connects/disconnects, or has sent a payload packet.
- [`net\cn_server_send`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L359) — Sends a packet to the client.
- [`net\cn_server_set_public_ip`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L360)
- [`net\cn_server_start`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L361) — Starts up the server, ready to receive new client connections.
- [`net\cn_server_stop`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L362)
- [`net\cn_server_update`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L363)
- [`net\enet_host_bandwidth_limit`](../../docs/core_catalog/catalog/systems_enet.lmx#L83)
- [`net\enet_host_bandwidth_throttle`](../../docs/core_catalog/catalog/systems_enet.lmx#L84)
- [`net\enet_host_broadcast`](../../docs/core_catalog/catalog/systems_enet.lmx#L85)
- [`net\enet_host_channel_limit`](../../docs/core_catalog/catalog/systems_enet.lmx#L86)
- [`net\enet_host_check_events`](../../docs/core_catalog/catalog/systems_enet.lmx#L87)
- [`net\enet_host_compress`](../../docs/core_catalog/catalog/systems_enet.lmx#L88)
- [`net\enet_host_compress_with_range_coder`](../../docs/core_catalog/catalog/systems_enet.lmx#L89)
- [`net\enet_host_connect`](../../docs/core_catalog/catalog/systems_enet.lmx#L90)
- [`net\enet_host_create`](../../docs/core_catalog/catalog/systems_enet.lmx#L91)
- [`net\enet_host_destroy`](../../docs/core_catalog/catalog/systems_enet.lmx#L92)
- [`net\enet_host_flush`](../../docs/core_catalog/catalog/systems_enet.lmx#L93)
- [`net\enet_host_random`](../../docs/core_catalog/catalog/systems_enet.lmx#L94)
- [`net\enet_host_random_seed`](../../docs/core_catalog/catalog/systems_enet.lmx#L95)
- [`net\enet_host_service`](../../docs/core_catalog/catalog/systems_enet.lmx#L96)
- [`net\enet_peer_disconnect`](../../docs/core_catalog/catalog/systems_enet.lmx#L116)
- [`net\enet_peer_disconnect_later`](../../docs/core_catalog/catalog/systems_enet.lmx#L117)
- [`net\enet_peer_disconnect_now`](../../docs/core_catalog/catalog/systems_enet.lmx#L118)
- [`net\enet_peer_dispatch_incoming_reliable_commands`](../../docs/core_catalog/catalog/systems_enet.lmx#L119)
- [`net\enet_peer_dispatch_incoming_unreliable_commands`](../../docs/core_catalog/catalog/systems_enet.lmx#L120)
- [`net\enet_peer_has_outgoing_commands`](../../docs/core_catalog/catalog/systems_enet.lmx#L121)
- [`net\enet_peer_on_connect`](../../docs/core_catalog/catalog/systems_enet.lmx#L122)
- [`net\enet_peer_on_disconnect`](../../docs/core_catalog/catalog/systems_enet.lmx#L123)
- [`net\enet_peer_ping`](../../docs/core_catalog/catalog/systems_enet.lmx#L124)
- [`net\enet_peer_ping_interval`](../../docs/core_catalog/catalog/systems_enet.lmx#L125)
- [`net\enet_peer_queue_acknowledgement`](../../docs/core_catalog/catalog/systems_enet.lmx#L126)
- [`net\enet_peer_queue_incoming_command`](../../docs/core_catalog/catalog/systems_enet.lmx#L127)
- [`net\enet_peer_queue_outgoing_command`](../../docs/core_catalog/catalog/systems_enet.lmx#L128)
- [`net\enet_peer_receive`](../../docs/core_catalog/catalog/systems_enet.lmx#L129)
- [`net\enet_peer_reset`](../../docs/core_catalog/catalog/systems_enet.lmx#L130)
- [`net\enet_peer_reset_queues`](../../docs/core_catalog/catalog/systems_enet.lmx#L131)
- [`net\enet_peer_send`](../../docs/core_catalog/catalog/systems_enet.lmx#L132)
- [`net\enet_peer_setup_outgoing_command`](../../docs/core_catalog/catalog/systems_enet.lmx#L133)
- [`net\enet_peer_throttle`](../../docs/core_catalog/catalog/systems_enet.lmx#L134)
- [`net\enet_peer_throttle_configure`](../../docs/core_catalog/catalog/systems_enet.lmx#L135)
- [`net\enet_peer_timeout`](../../docs/core_catalog/catalog/systems_enet.lmx#L136)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
