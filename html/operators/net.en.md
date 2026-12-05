# Network operations

Network operations — the Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP and Mbed TLS libraries.

[All operator groups](../operators.en.md)

Group: `net`.

Network communication includes addressing, connection or datagram setup, transfer and event handling. This page contains shared operations; TCP, sockets, HTTP and other large families have separate pages.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | Client/server packet transport, endpoint values and connection tokens. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | Reliable packet delivery over UDP and connection management. |

## Related groups

- [CAN communication](net-can.en.md) — `net\can`.
- [Network service discovery](net-discovery.en.md) — `net\discovery`.
- [DNS name resolution](net-dns.en.md) — `net\dns`.
- [Network events](net-event.en.md) — `net\event`.
- [HTTP requests](net-http.en.md) — `net\http`.
- [Modbus communication](net-modbus.en.md) — `net\modbus`.
- [MQTT messaging](net-mqtt.en.md) — `net\mqtt`.
- [SSH connections](net-ssh.en.md) — `net\ssh`.
- [TLS connections](net-tls.en.md) — `net\tls`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Addresses and name resolution](net--address.en.md) | 84 |
| [Network interfaces and routing](net--interfaces.en.md) | 125 |
| [IP, ICMP and packets](net--ip.en.md) | 77 |
| [TCP connections](net--tcp.en.md) | 71 |
| [Sockets and connection operations](net--sockets.en.md) | 130 |
| [Peer communication](net--peer.en.md) | 62 |
| [Data transfers and requests](net--http-transfer.en.md) | 166 |
| [Buffers, timers and system services](net--runtime.en.md) | 89 |

## Contents

- [UDP datagrams](#purpose-udp)
- [Multicast and node groups](#purpose-multicast)
- [Secure connections](#purpose-tls)
- [Packet compression and checksums](#purpose-packet-coding)

<a id="purpose-udp"></a>
## UDP datagrams

Each send transmits a separate datagram; destination addresses and message boundaries remain explicit.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\netconn_recv_udp_raw_netbuf`
- `net\netconn_recv_udp_raw_netbuf_flags`
- `net\udp_bind`
- `net\udp_connect`
- `net\udp_debug_print`
- `net\udp_disconnect`
- `net\udp_input`
- `net\udp_recv`
- `net\udp_remove`
- `net\udp_send`
- `net\udp_send_chksum`
- `net\udp_sendto`
- `net\udp_sendto_chksum`
- `net\udp_sendto_if`
- `net\udp_sendto_if_chksum`
- `net\udp_sendto_if_src`
- `net\udp_sendto_if_src_chksum`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\udp_init`
- `net\udp_new`

<a id="purpose-multicast"></a>
## Multicast and node groups

Group membership determines which multicast messages an interface receives.

- `net\apr_mcast_hops` — Set the Multicast Time to Live (ttl) for a multicast transmission.
- `net\apr_mcast_interface` — Set the Interface to be used for outgoing Multicast Transmissions.
- `net\apr_mcast_join` — Join a Multicast Group
- `net\apr_mcast_leave` — Leave a Multicast Group.
- `net\apr_mcast_loopback` — Toggle IP Multicast Loopback
- `net\netconn_join_leave_group`
- `net\netconn_join_leave_group_netif`

<a id="purpose-tls"></a>
## Secure connections

Secure-channel settings connect a transport with keys and peer verification.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\altcp_tls_alloc` — Create new ALTCP_TLS layer pcb and its inner tcp pcb.
- `net\altcp_tls_create_config_client` — Create an ALTCP_TLS client configuration handle
- `net\altcp_tls_create_config_client_2wayauth` — Create an ALTCP_TLS client configuration handle with two-way server/client authentication
- `net\altcp_tls_create_config_server` — Create an ALTCP_TLS server configuration handle prepared for multiple certificates
- `net\altcp_tls_create_config_server_privkey_cert` — Create an ALTCP_TLS server configuration handle with one certificate (short version of calling altcp_tls_create_config_server and altcp_tls_config_server_add_privkey_cert)
- `net\altcp_tls_init_session` — Initialise a TLS session buffer.
- `net\altcp_tls_new` — Create new ALTCP_TLS pcb and its inner tcp pcb
- `net\mbedtls_net_init` — Initialize a context Just makes the context ready to be used or freed safely.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\altcp_tls_config_server_add_privkey_cert` — Add a certificate to an ALTCP_TLS server configuration handle
- `net\altcp_tls_configure_alpn_protocols` — Configure the ALPN TLS extension.
- `net\altcp_tls_set_session` — Restore a previously saved session.
- `net\mbedtls_net_set_block` — Set the socket blocking
- `net\mbedtls_net_set_nonblock` — Set the socket non-blocking

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\altcp_tls_context` — Return pointer to internal TLS context so application can tweak it.
- `net\altcp_tls_wrap` — Create new ALTCP_TLS layer wrapping an existing pcb as inner connection (e.g. TLS over TCP)
- `net\cn_crypto_generate_key` — Generates a cryptography key in a cryptographically secure way.
- `net\cn_crypto_sign_keygen` — Generates a cryptographically secure keypair, used for facilitating connect tokens.
- `net\mbedtls_net_accept` — Accept a connection from a remote client
- `net\mbedtls_net_bind` — Create a receiving socket on bind_ip:port in the chosen protocol.
- `net\mbedtls_net_connect` — Initiate a connection with host:port in the given protocol
- `net\mbedtls_net_poll` — Check and wait for the context to be ready for read/write
- `net\mbedtls_net_recv` — Read at most 'len' characters.
- `net\mbedtls_net_recv_timeout` — Read at most 'len' characters, blocking for at most 'timeout' seconds.
- `net\mbedtls_net_send` — Write at most 'len' characters.
- `net\mbedtls_net_usleep`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\altcp_tls_free_config` — Free an ALTCP_TLS configuration handle
- `net\altcp_tls_free_entropy` — Free an ALTCP_TLS global entropy instance.
- `net\altcp_tls_free_session` — Free allocated data inside a TLS session buffer.
- `net\mbedtls_net_close` — Closes down the connection and free associated data
- `net\mbedtls_net_free` — Gracefully shutdown the connection and free associated data

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\altcp_tls_get_session` — Save current connected session to reuse it later.
- `net\cn_crypto_random_bytes` — Fill a buffer with cryptographically secure random bytes.

<a id="purpose-packet-coding"></a>
## Packet compression and checksums

Compression changes the representation of a transmitted block; a check value validates its contents.

- `net\enet_crc32`
- `net\enet_protocol_command_size`
- `net\enet_range_coder_compress`
- `net\enet_range_coder_create`
- `net\enet_range_coder_decompress`
- `net\enet_range_coder_destroy`

[All operator groups](../operators.en.md)
