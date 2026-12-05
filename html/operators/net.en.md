# Network operations

Network operations — the Apache APR, Apache APR-util, cute_net, Dyad, ENet, libcurl, lwIP and Mbed TLS libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `pcb` | The netconn connection or UDP PCB whose address and datagram handler are configured. |
| `p`, `new_buf`, `udphdr`, `inp`, `netif` | Send reads packet p; input takes p and receiving interface inp. Recv_netbuf returns a received packet through new_buf. Netif selects the sending interface; udphdr is the header to print. |
| `ipaddr`, `port`, `dst_ip`, `dst_port`, `src_ip` | Bind sets the local address/port; connect sets the recipient address/port. Sendto takes dst_ip/dst_port as its destination; src_ip explicitly selects the source address. |
| `recv`, `recv_arg`, `apiflags` | Recv installs a callback and its recv_arg user data. Apiflags controls netbuf reception, including whether to wait for data. |
| `have_chksum`, `chksum` | Have_chksum indicates that the payload checksum has already been computed; chksum supplies its value. |

- [`net\netconn_recv_udp_raw_netbuf`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8188)
- [`net\netconn_recv_udp_raw_netbuf_flags`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8201)
- [`net\udp_bind`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10591)
- [`net\udp_connect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10618)
- [`net\udp_debug_print`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10632)
- [`net\udp_disconnect`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10644)
- [`net\udp_input`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10656)
- [`net\udp_recv`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10705)
- [`net\udp_remove`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10719)
- [`net\udp_send`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10731)
- [`net\udp_send_chksum`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10744)
- [`net\udp_sendto`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10759)
- [`net\udp_sendto_chksum`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10774)
- [`net\udp_sendto_if`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10791)
- [`net\udp_sendto_if_chksum`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10807)
- [`net\udp_sendto_if_src`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10825)
- [`net\udp_sendto_if_src_chksum`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10842)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

There are no arguments: udp_init prepares the UDP subsystem, and udp_new returns a new UDP PCB.

- [`net\udp_init`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4470)
- [`net\udp_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L10682)

<a id="purpose-multicast"></a>
## Multicast and node groups

Group membership determines which multicast messages an interface receives.

| Arguments | Purpose and use |
| --- | --- |
| `sock`, `conn` | The APR socket or netconn whose multicast behavior is configured. |
| `join`, `addr`, `multiaddr`, `source` | Join/addr/multiaddr selects the multicast group. Source restricts membership to a specified sender when supplied. |
| `iface`, `netif_addr`, `if_idx` | The membership interface, specified by its address or index. |
| `ttl`, `opt`, `join_or_leave` | Ttl limits packet hops; opt enables multicast loopback. Join_or_leave selects joining or leaving the group. |

- [`net\apr_mcast_hops`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7761) — Set the Multicast Time to Live (ttl) for a multicast transmission.
- [`net\apr_mcast_interface`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7774) — Set the Interface to be used for outgoing Multicast Transmissions.
- [`net\apr_mcast_join`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7787) — Join a Multicast Group
- [`net\apr_mcast_leave`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7802) — Leave a Multicast Group.
- [`net\apr_mcast_loopback`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7817) — Toggle IP Multicast Loopback
- [`net\netconn_join_leave_group`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8079)
- [`net\netconn_join_leave_group_netif`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L8094)

<a id="purpose-tls"></a>
## Secure connections

Secure-channel settings connect a transport with keys and peer verification.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `arg`, `config`, `ip_type` | Config is the prepared ALTCP TLS configuration; alloc receives it as arg. Ip_type selects IPv4/IPv6 for the new PCB. |
| `ca`, `ca_len`, `cert`, `cert_len` | Certificates and their byte lengths. In create_config_client, cert is a trusted CA; in variants with an own key, cert is the local certificate and ca holds trusted CAs. |
| `privkey`, `privkey_len`, `privkey_pass`, `privkey_pass_len` | Private-key data and length; an encrypted key password is a separate byte array with its length. |
| `cert_count`, `dest`, `ctx` | Cert_count sets the number of key/certificate pairs in a server configuration. Dest is the TLS session to initialize; ctx is the Mbed TLS network context to initialize. |

- [`net\altcp_tls_alloc`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L4993) — Create new ALTCP_TLS layer pcb and its inner tcp pcb.
- [`net\altcp_tls_create_config_client`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5049) — Create an ALTCP_TLS client configuration handle
- [`net\altcp_tls_create_config_client_2wayauth`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5062) — Create an ALTCP_TLS client configuration handle with two-way server/client authentication
- [`net\altcp_tls_create_config_server`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5081) — Create an ALTCP_TLS server configuration handle prepared for multiple certificates
- [`net\altcp_tls_create_config_server_privkey_cert`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5093) — Create an ALTCP_TLS server configuration handle with one certificate (short version of calling altcp_tls_create_config_server and altcp_tls_config_server_add_privkey_cert)
- [`net\altcp_tls_init_session`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5158) — Initialise a TLS session buffer.
- [`net\altcp_tls_new`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5170) — Create new ALTCP_TLS pcb and its inner tcp pcb
- [`net\mbedtls_net_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15446) — Initialize a context Just makes the context ready to be used or freed safely.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `config`, `conf`, `privkey`, `privkey_len`, `privkey_pass`, `privkey_pass_len`, `cert`, `cert_len` | Config/conf receives a private-key/certificate pair and an optional key password; associated lengths are byte counts. |
| `protos` | A NULL-terminated list of ALPN protocol names in preference order. |
| `conn`, `from` | Conn is the ALTCP TLS connection; from holds a saved session to resume. |
| `ctx` | The Mbed TLS network context to switch into blocking or nonblocking mode. |

- [`net\altcp_tls_config_server_add_privkey_cert`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5006) — Add a certificate to an ALTCP_TLS server configuration handle
- [`net\altcp_tls_configure_alpn_protocols`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5024) — Configure the ALPN TLS extension.
- [`net\altcp_tls_set_session`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5183) — Restore a previously saved session.
- [`net\mbedtls_net_set_block`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15515) — Set the socket blocking
- [`net\mbedtls_net_set_nonblock`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15527) — Set the socket non-blocking

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `config`, `inner_pcb`, `ctx` | Conn/ctx selects the connection. Wrap creates a TLS layer configured by config over an existing inner_pcb. |
| `bind_ctx`, `client_ctx`, `client_ip`, `buf_size`, `cip_len` | Accept receives a connection from bind_ctx into client_ctx. Client_ip receives the client address, buf_size is its byte capacity, and cip_len receives the address length. |
| `bind_ip`, `host`, `port`, `proto` | Bind_ip selects a local address, host a remote peer; port is a port/service string, and proto selects TCP or UDP. |
| `buf`, `len` | Send reads len bytes from buf; recv writes at most len bytes into buf. A successful return value gives the actual transferred byte count. |
| `rw`, `timeout`, `usec` | Rw selects read/write readiness. Poll and recv_timeout use millisecond timeouts; net_usleep takes microseconds in usec. |
| `public_key`, `secret_key` | Output objects for a Cute Net signing-key pair; sign_keygen fills both. |

- [`net\altcp_tls_context`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5037) — Return pointer to internal TLS context so application can tweak it.
- [`net\altcp_tls_wrap`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5196) — Create new ALTCP_TLS layer wrapping an existing pcb as inner connection (e.g. TLS over TCP)
- [`net\cn_crypto_generate_key`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L584) — Generates a cryptography key in a cryptographically secure way.
- [`net\cn_crypto_sign_keygen`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L608) — Generates a cryptographically secure keypair, used for facilitating connect tokens.
- [`net\mbedtls_net_accept`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15376) — Accept a connection from a remote client
- [`net\mbedtls_net_bind`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15392) — Create a receiving socket on bind_ip:port in the chosen protocol.
- [`net\mbedtls_net_connect`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15419) — Initiate a connection with host:port in the given protocol
- [`net\mbedtls_net_poll`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15458) — Check and wait for the context to be ready for read/write
- [`net\mbedtls_net_recv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15472) — Read at most 'len' characters.
- [`net\mbedtls_net_recv_timeout`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15486) — Read at most 'len' characters, blocking for at most 'timeout' seconds.
- [`net\mbedtls_net_send`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15501) — Write at most 'len' characters.
- [`net\mbedtls_net_usleep`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15539)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conf` is an ALT TCP TLS configuration, `dest` is a saved TLS session, and `ctx` is an Mbed TLS network context. The corresponding free/close operation ends use of that object.

- [`net\altcp_tls_free_config`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5110) — Free an ALTCP_TLS configuration handle
- [`net\altcp_tls_free_entropy`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5122) — Free an ALTCP_TLS global entropy instance.
- [`net\altcp_tls_free_session`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5133) — Free allocated data inside a TLS session buffer.
- [`net\mbedtls_net_close`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15407) — Closes down the connection and free associated data
- [`net\mbedtls_net_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15434) — Gracefully shutdown the connection and free associated data

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `conn`, `dest` | Conn is an active ALTCP TLS connection; get_session writes its session into dest. |
| `data`, `byte_count` | Random_bytes fills data with byte_count random bytes. |

- [`net\altcp_tls_get_session`](../../docs/core_catalog/bindings/control_extra_lwip.lm3#L5145) — Save current connected session to reuse it later.
- [`net\cn_crypto_random_bytes`](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3#L595) — Fill a buffer with cryptographically secure random bytes.

<a id="purpose-packet-coding"></a>
## Packet compression and checksums

Compression changes the representation of a transmitted block; a check value validates its contents.

| Arguments | Purpose and use |
| --- | --- |
| `context` | The range-coder context returned by create; compress/decompress uses it, and destroy releases it. |
| `buffers`, `bufferCount` | For crc32, buffers is the input ENetBuffer array and bufferCount is its element count. |
| `inBuffers`, `inBufferCount`, `inLimit`, `inData` | Compress reads inBufferCount input spans, up to inLimit bytes in total. Decompress reads contiguous inData of inLimit bytes. |
| `outData`, `outLimit` | Output storage and its byte capacity. Compress/decompress returns the written length. |
| `commandNumber` | The ENet command code whose protocol representation size is queried. |

- [`net\enet_crc32`](../../docs/core_catalog/bindings/systems_enet.lm3#L734)
- [`net\enet_protocol_command_size`](../../docs/core_catalog/bindings/systems_enet.lm3#L1362)
- [`net\enet_range_coder_compress`](../../docs/core_catalog/bindings/systems_enet.lm3#L1374)
- [`net\enet_range_coder_create`](../../docs/core_catalog/bindings/systems_enet.lm3#L1391)
- [`net\enet_range_coder_decompress`](../../docs/core_catalog/bindings/systems_enet.lm3#L1402)
- [`net\enet_range_coder_destroy`](../../docs/core_catalog/bindings/systems_enet.lm3#L1418)

[All operator groups](../operators.en.md)
