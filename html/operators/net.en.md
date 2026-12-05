# Network operations

Network operations — the Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP and Mbed TLS libraries.

[All operator groups](../operators.en.md)

Group: `net`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| cute_net | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx) |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_lwip.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_lwip.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| ENet | [Help](../../docs/core_catalog/bindings/systems_enet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_enet.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_enet.lmx) |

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

- [`net\netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1013)
- [`net\netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1014)
- [`net\udp_bind`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1387)
- [`net\udp_connect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1390)
- [`net\udp_debug_print`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1391)
- [`net\udp_disconnect`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1393)
- [`net\udp_init`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1398)
- [`net\udp_input`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1399)
- [`net\udp_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1402)
- [`net\udp_recv`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1405)
- [`net\udp_remove`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1407)
- [`net\udp_send`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1408)
- [`net\udp_send_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1409)
- [`net\udp_sendto`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1410)
- [`net\udp_sendto_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1411)
- [`net\udp_sendto_if`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1412)
- [`net\udp_sendto_if_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1413)
- [`net\udp_sendto_if_src`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1414)
- [`net\udp_sendto_if_src_chksum`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1415)

<a id="purpose-multicast"></a>
## Multicast and node groups

- [`net\apr_mcast_hops`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L478) — Set the Multicast Time to Live (ttl) for a multicast transmission.
- [`net\apr_mcast_interface`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L479) — Set the Interface to be used for outgoing Multicast Transmissions.
- [`net\apr_mcast_join`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L480) — Join a Multicast Group
- [`net\apr_mcast_leave`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L481) — Leave a Multicast Group.
- [`net\apr_mcast_loopback`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L482) — Toggle IP Multicast Loopback
- [`net\netconn_join_leave_group`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1000)
- [`net\netconn_join_leave_group_netif`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L1001)

<a id="purpose-tls"></a>
## Secure connections

- [`net\altcp_tls_alloc`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L475) — Create new ALTCP_TLS layer pcb and its inner tcp pcb.
- [`net\altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L476) — Add a certificate to an ALTCP_TLS server configuration handle
- [`net\altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L477) — Configure the ALPN TLS extension.
- [`net\altcp_tls_context`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L478) — Return pointer to internal TLS context so application can tweak it.
- [`net\altcp_tls_create_config_client`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L479) — Create an ALTCP_TLS client configuration handle
- [`net\altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L480) — Create an ALTCP_TLS client configuration handle with two-way server/client authentication
- [`net\altcp_tls_create_config_server`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L481) — Create an ALTCP_TLS server configuration handle prepared for multiple certificates
- [`net\altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L482) — Create an ALTCP_TLS server configuration handle with one certificate (short version of calling altcp_tls_create_config_server and altcp_tls_config_server_add_privkey_cert)
- [`net\altcp_tls_free_config`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L483) — Free an ALTCP_TLS configuration handle
- [`net\altcp_tls_free_entropy`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L484) — Free an ALTCP_TLS global entropy instance.
- [`net\altcp_tls_free_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L485) — Free allocated data inside a TLS session buffer.
- [`net\altcp_tls_get_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L486) — Save current connected session to reuse it later.
- [`net\altcp_tls_init_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L487) — Initialise a TLS session buffer.
- [`net\altcp_tls_new`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L488) — Create new ALTCP_TLS pcb and its inner tcp pcb
- [`net\altcp_tls_set_session`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L489) — Restore a previously saved session.
- [`net\altcp_tls_wrap`](../../docs/core_catalog/catalog/control_extra_lwip.lmx#L490) — Create new ALTCP_TLS layer wrapping an existing pcb as inner connection (e.g. TLS over TCP)
- [`net\cn_crypto_generate_key`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L180) — Generates a cryptography key in a cryptographically secure way.
- [`net\cn_crypto_random_bytes`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L182) — Fill a buffer with cryptographically secure random bytes.
- [`net\cn_crypto_sign_keygen`](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx#L184) — Generates a cryptographically secure keypair, used for facilitating connect tokens.
- [`net\mbedtls_net_accept`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L829) — Accept a connection from a remote client
- [`net\mbedtls_net_bind`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L830) — Create a receiving socket on bind_ip:port in the chosen protocol.
- [`net\mbedtls_net_close`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L831) — Closes down the connection and free associated data
- [`net\mbedtls_net_connect`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L832) — Initiate a connection with host:port in the given protocol
- [`net\mbedtls_net_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L833) — Gracefully shutdown the connection and free associated data
- [`net\mbedtls_net_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L834) — Initialize a context Just makes the context ready to be used or freed safely.
- [`net\mbedtls_net_poll`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L835) — Check and wait for the context to be ready for read/write
- [`net\mbedtls_net_recv`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L836) — Read at most 'len' characters.
- [`net\mbedtls_net_recv_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L837) — Read at most 'len' characters, blocking for at most 'timeout' seconds.
- [`net\mbedtls_net_send`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L838) — Write at most 'len' characters.
- [`net\mbedtls_net_set_block`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L839) — Set the socket blocking
- [`net\mbedtls_net_set_nonblock`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L840) — Set the socket non-blocking
- [`net\mbedtls_net_usleep`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L841)

<a id="purpose-packet-coding"></a>
## Packet compression and checksums

- [`net\enet_crc32`](../../docs/core_catalog/catalog/systems_enet.lmx#L80)
- [`net\enet_protocol_command_size`](../../docs/core_catalog/catalog/systems_enet.lmx#L137)
- [`net\enet_range_coder_compress`](../../docs/core_catalog/catalog/systems_enet.lmx#L138)
- [`net\enet_range_coder_create`](../../docs/core_catalog/catalog/systems_enet.lmx#L139)
- [`net\enet_range_coder_decompress`](../../docs/core_catalog/catalog/systems_enet.lmx#L140)
- [`net\enet_range_coder_destroy`](../../docs/core_catalog/catalog/systems_enet.lmx#L141)

[All operator groups](../operators.en.md)
