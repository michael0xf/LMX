# TLS connections

TLS connections — the Mbed TLS library.

[All operator groups](../operators.en.md)

Group: `net\tls`.

TLS protects an underlying transport connection. Prepare settings and trusted certificates, create a session, perform the handshake and then exchange data. Session reuse allows negotiated parameters to be resumed.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

## Contents

- [Contexts, protocols and options](#purpose-configuration)
- [Certificates and peer verification](#purpose-identity)
- [Secure connection establishment](#purpose-handshake)
- [Sessions and resumption](#purpose-sessions)
- [Secure data transfer](#purpose-io)

<a id="purpose-configuration"></a>
## Contexts, protocols and options

Configuration selects protocols, algorithms and transport callbacks before the handshake.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\tls\mbedtls_ssl_ciphersuite_from_id`
- `net\tls\mbedtls_ssl_ciphersuite_from_string`
- `net\tls\mbedtls_ssl_conf_alpn_protocols` — Set the supported Application Layer Protocols.
- `net\tls\mbedtls_ssl_conf_async_private_cb`
- `net\tls\mbedtls_ssl_conf_ca_cb` — Set the trusted certificate callback.
- `net\tls\mbedtls_ssl_conf_ca_chain` — Set the data required to verify peer certificate
- `net\tls\mbedtls_ssl_conf_cid` — Specify the length of Connection IDs for incoming encrypted DTLS records, as well as the behaviour on unexpected CIDs.
- `net\tls\mbedtls_ssl_conf_ciphersuites` — Set the list of allowed ciphersuites and the preference order.
- `net\tls\mbedtls_ssl_conf_curves`
- `net\tls\mbedtls_ssl_conf_dbg` — Set the debug callback
- `net\tls\mbedtls_ssl_conf_dh_param_bin` — Set the Diffie-Hellman public P and G values from big-endian binary presentations. (Default values: MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN)
- `net\tls\mbedtls_ssl_conf_dh_param_ctx` — Set the Diffie-Hellman public P and G values, read from existing context (server-side only)
- `net\tls\mbedtls_ssl_conf_dhm_min_bitlen` — Set the minimum length for Diffie-Hellman parameters. (Client-side only.) (Default: 1024 bits.)
- `net\tls\mbedtls_ssl_conf_dn_hints` — Set DN hints sent to client in CertificateRequest message
- `net\tls\mbedtls_ssl_conf_dtls_anti_replay` — Enable or disable anti-replay protection for DTLS. (DTLS only, no effect on TLS.)
- `net\tls\mbedtls_ssl_conf_dtls_badmac_limit` — Set a limit on the number of records with a bad MAC before terminating the connection. (DTLS only, no effect on TLS.)
- `net\tls\mbedtls_ssl_conf_dtls_cookies` — Register callbacks for DTLS cookies (Server only. DTLS only.)
- `net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`
- `net\tls\mbedtls_ssl_conf_early_data` — Set the early data mode
- `net\tls\mbedtls_ssl_conf_endpoint` — Set the current endpoint type
- `net\tls\mbedtls_ssl_conf_extended_master_secret` — Enable or disable Extended Master Secret negotiation. (Default: MBEDTLS_SSL_EXTENDED_MS_ENABLED)
- `net\tls\mbedtls_ssl_conf_groups`
- `net\tls\mbedtls_ssl_conf_max_frag_len` — Set the maximum fragment length to emit and/or negotiate. (Typical: the smaller of #MBEDTLS_SSL_IN_CONTENT_LEN and #MBEDTLS_SSL_OUT_CONTENT_LEN, usually `2^14` bytes) (Server: set maximum fragment length to emit, usually negotiated by the client during handshake) (Client: set maximum fragment length to emit *and* negotiate with the server during handshake) (Default: #MBEDTLS_SSL_MAX_FRAG_LEN_NONE)
- `net\tls\mbedtls_ssl_conf_preference_order` — Pick the ciphersuites order according to the second parameter in the SSL Server module (MBEDTLS_SSL_SRV_C). (Default, if never called: MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER)
- `net\tls\mbedtls_ssl_conf_rng` — Set the random number generator callback
- `net\tls\mbedtls_ssl_conf_sig_algs` — Configure allowed signature algorithms for use in TLS key exchange.
- `net\tls\mbedtls_ssl_conf_sig_hashes`
- `net\tls\mbedtls_ssl_conf_transport` — Set the transport type (TLS or DTLS).
- `net\tls\mbedtls_ssl_context_load` — Load serialized connection data to an SSL context.
- `net\tls\mbedtls_ssl_context_save` — Save an active connection as serialized data in a buffer.
- `net\tls\mbedtls_ssl_list_ciphersuites`
- `net\tls\mbedtls_ssl_tls_prf` — TLS-PRF function for key derivation.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\tls\mbedtls_ssl_ciphersuite_get_id`
- `net\tls\mbedtls_ssl_ciphersuite_get_name`
- `net\tls\mbedtls_ssl_conf_get_async_config_data` — Retrieve the configuration data set by mbedtls_ssl_conf_async_private_cb().
- `net\tls\mbedtls_ssl_conf_get_endpoint` — Get the current endpoint type
- `net\tls\mbedtls_ssl_conf_get_user_data_n` — Retrieve the user data in an SSL configuration as an integer.
- `net\tls\mbedtls_ssl_conf_get_user_data_p` — Retrieve the user data in an SSL configuration as a pointer.
- `net\tls\mbedtls_ssl_conf_max_early_data_size` — Set the maximum amount of 0-RTT data in bytes
- `net\tls\mbedtls_ssl_conf_max_tls_version` — Set the maximum supported version sent from the client side and/or accepted at the server side.
- `net\tls\mbedtls_ssl_conf_max_version`
- `net\tls\mbedtls_ssl_conf_min_tls_version` — Set the minimum supported version sent from the client side and/or accepted at the server side.
- `net\tls\mbedtls_ssl_conf_min_version`
- `net\tls\mbedtls_ssl_conf_srtp_mki_value_supported` — Manage support for mki(master key id) value in use_srtp extension.
- `net\tls\mbedtls_ssl_context_get_config` — Return the SSL configuration structure associated with the given SSL context.
- `net\tls\mbedtls_ssl_dtls_srtp_set_mki_value` — Set the mki_value for the current DTLS-SRTP session.
- `net\tls\mbedtls_ssl_get_alpn_protocol` — Get the name of the negotiated Application Layer Protocol.
- `net\tls\mbedtls_ssl_get_async_operation_data` — Retrieve the asynchronous operation user context.
- `net\tls\mbedtls_ssl_get_bytes_avail` — Return the number of application data bytes remaining to be read from the current record.
- `net\tls\mbedtls_ssl_get_ciphersuite` — Return the name of the current ciphersuite
- `net\tls\mbedtls_ssl_get_ciphersuite_id` — Return the ID of the ciphersuite associated with the given name
- `net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl` — Return the id of the current ciphersuite
- `net\tls\mbedtls_ssl_get_ciphersuite_name` — Return the name of the ciphersuite associated with the given ID
- `net\tls\mbedtls_ssl_get_early_data_status` — Get the status of the negotiation of the use of early data.
- `net\tls\mbedtls_ssl_get_own_cid` — Get information about our request for usage of the CID extension in the current connection.
- `net\tls\mbedtls_ssl_get_srtp_profile_as_string`
- `net\tls\mbedtls_ssl_get_user_data_n` — Retrieve the user data in an SSL context as an integer.
- `net\tls\mbedtls_ssl_get_user_data_p` — Retrieve the user data in an SSL context as a pointer.
- `net\tls\mbedtls_ssl_get_version` — Return the current TLS version
- `net\tls\mbedtls_ssl_get_version_number` — Return the (D)TLS protocol version negotiated in the given connection.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\tls\mbedtls_ssl_conf_set_user_data_n` — Set the user data in an SSL configuration to an integer.
- `net\tls\mbedtls_ssl_conf_set_user_data_p` — Set the user data in an SSL configuration to a pointer.
- `net\tls\mbedtls_ssl_config_defaults` — Load reasonable default SSL configuration values. (You need to call mbedtls_ssl_config_init() first.)
- `net\tls\mbedtls_ssl_cookie_set_timeout` — Set expiration delay for cookies (Default MBEDTLS_SSL_COOKIE_TIMEOUT)
- `net\tls\mbedtls_ssl_cookie_setup` — Setup cookie context (generate keys)
- `net\tls\mbedtls_ssl_set_async_operation_data` — Retrieve the asynchronous operation user context.
- `net\tls\mbedtls_ssl_set_bio` — Set the underlying BIO callbacks for write, read and read-with-timeout.
- `net\tls\mbedtls_ssl_set_cid` — Configure the use of the Connection ID (CID) extension in subsequent handshakes.
- `net\tls\mbedtls_ssl_set_client_transport_id` — Set client's transport-level identification info. (Server only. DTLS only.)
- `net\tls\mbedtls_ssl_set_datagram_packing` — Allow or disallow packing of multiple handshake records within a single datagram.
- `net\tls\mbedtls_ssl_set_hs_ca_chain` — Set the data required to verify peer certificate for the current handshake
- `net\tls\mbedtls_ssl_set_hs_dn_hints` — Set DN hints sent to client in CertificateRequest message
- `net\tls\mbedtls_ssl_set_hs_ecjpake_password` — Set the EC J-PAKE password for current handshake.
- `net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque` — Set the EC J-PAKE opaque password for current handshake.
- `net\tls\mbedtls_ssl_set_mtu` — Set the Maximum Transport Unit (MTU).
- `net\tls\mbedtls_ssl_set_timer_cb` — Set the timer callbacks (Mandatory for DTLS.)
- `net\tls\mbedtls_ssl_set_user_data_n` — Set the user data in an SSL context to an integer.
- `net\tls\mbedtls_ssl_set_user_data_p` — Set the user data in an SSL context to a pointer.
- `net\tls\mbedtls_ssl_setup` — Set up an SSL context for use

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\tls\mbedtls_ssl_config_free` — Free an SSL configuration context
- `net\tls\mbedtls_ssl_cookie_free`
- `net\tls\mbedtls_ssl_free` — Free referenced items in an SSL context and clear memory

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\tls\mbedtls_ssl_config_init` — Initialize an SSL configuration context Just makes the context ready for mbedtls_ssl_config_defaults() or mbedtls_ssl_config_free().
- `net\tls\mbedtls_ssl_cookie_init`
- `net\tls\mbedtls_ssl_init` — Initialize an SSL context Just makes the context ready for mbedtls_ssl_setup() or mbedtls_ssl_free()

<a id="purpose-identity"></a>
## Certificates and peer verification

Trusted certificates and the expected peer name define remote-peer requirements.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`
- `net\tls\mbedtls_ssl_get_hostname` — Get the hostname that checked against the received server certificate.
- `net\tls\mbedtls_ssl_get_hs_sni` — Retrieve SNI extension value for the current handshake.
- `net\tls\mbedtls_ssl_get_peer_cert` — Return the peer certificate from the current connection.
- `net\tls\mbedtls_ssl_get_peer_cid` — Get information about the use of the CID extension in the current connection.
- `net\tls\mbedtls_ssl_get_verify_result` — Return the result of the certificate verification

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\tls\mbedtls_ssl_conf_authmode` — Set the certificate verification mode
- `net\tls\mbedtls_ssl_conf_cert_cb` — Set the certificate selection callback (server-side only).
- `net\tls\mbedtls_ssl_conf_cert_profile` — Set the X.509 security profile used for verification
- `net\tls\mbedtls_ssl_conf_cert_req_ca_list` — Whether to send a list of acceptable CAs in CertificateRequest messages. (Default: do send)
- `net\tls\mbedtls_ssl_conf_own_cert`
- `net\tls\mbedtls_ssl_conf_psk` — Configure pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.
- `net\tls\mbedtls_ssl_conf_psk_cb` — Set the PSK callback (server-side only).
- `net\tls\mbedtls_ssl_conf_psk_opaque` — Configure one or more opaque pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.
- `net\tls\mbedtls_ssl_conf_sni` — Set server side ServerName TLS extension callback (optional, server-side only).
- `net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes` — Set the supported key exchange modes for TLS 1.3 connections.
- `net\tls\mbedtls_ssl_conf_verify` — Set the verification callback (Optional).
- `net\tls\mbedtls_ssl_export_keying_material` — TLS-Exporter to derive shared symmetric keys between server and client.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\tls\mbedtls_ssl_set_export_keys_cb` — Configure a key export callback. (Default: none.)
- `net\tls\mbedtls_ssl_set_hostname` — Set or reset the hostname to check against the received peer certificate.
- `net\tls\mbedtls_ssl_set_hs_authmode` — Set authmode for the current handshake.
- `net\tls\mbedtls_ssl_set_hs_own_cert`
- `net\tls\mbedtls_ssl_set_hs_psk` — Set the pre-shared Key (PSK) for the current handshake.
- `net\tls\mbedtls_ssl_set_hs_psk_opaque` — Set an opaque pre-shared Key (PSK) for the current handshake.
- `net\tls\mbedtls_ssl_set_verify` — Set a connection-specific verification callback (optional).

<a id="purpose-handshake"></a>
## Secure connection establishment

The handshake negotiates parameters and verifies peers; continue it as transport reads or writes are requested.

- `net\tls\mbedtls_ssl_conf_handshake_timeout` — Set retransmit timeout values for the DTLS handshake. (DTLS only, no effect on TLS.)
- `net\tls\mbedtls_ssl_conf_legacy_renegotiation` — Prevent or allow legacy renegotiation. (Default: MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION)
- `net\tls\mbedtls_ssl_conf_renegotiation` — Enable / Disable renegotiation support for connection when initiated by peer (Default: MBEDTLS_SSL_RENEGOTIATION_DISABLED)
- `net\tls\mbedtls_ssl_conf_renegotiation_enforced` — Enforce renegotiation requests. (Default: enforced, max_records = 16)
- `net\tls\mbedtls_ssl_conf_renegotiation_period` — Set record counter threshold for periodic renegotiation. (Default: 2^48 - 1)
- `net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result` — Get the negotiated DTLS-SRTP information: Protection profile and MKI value.
- `net\tls\mbedtls_ssl_handshake` — Perform the SSL handshake
- `net\tls\mbedtls_ssl_handshake_step`
- `net\tls\mbedtls_ssl_is_handshake_over` — After calling mbedtls_ssl_handshake() to start the SSL handshake you can call this function to check whether the handshake is over for a given SSL context.
- `net\tls\mbedtls_ssl_renegotiate` — Initiate an SSL renegotiation on the running connection.

<a id="purpose-sessions"></a>
## Sessions and resumption

Saved session data supports permitted resumption of a protected connection.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\tls\mbedtls_ssl_cache_free` — Free referenced items in a cache context and clear memory
- `net\tls\mbedtls_ssl_session_free` — Free referenced items in an SSL session including the peer certificate and clear memory
- `net\tls\mbedtls_ssl_ticket_free` — Free a context's content and zeroize it.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\tls\mbedtls_ssl_cache_get` — Cache get callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)
- `net\tls\mbedtls_ssl_cache_get_timeout` — Get the cache timeout
- `net\tls\mbedtls_ssl_get_session` — Export a session in order to resume it later.
- `net\tls\mbedtls_ssl_session_get_ciphersuite_id`
- `net\tls\mbedtls_ssl_session_get_id_len` — Get the size of the session-id.
- `net\tls\mbedtls_ssl_session_get_ticket_creation_time` — Get the creation time of a session ticket.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\tls\mbedtls_ssl_cache_init` — Initialize an SSL cache context
- `net\tls\mbedtls_ssl_conf_new_session_tickets` — Number of NewSessionTicket messages for the server to send after handshake completion.
- `net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets` — Enable / Disable handling of TLS 1.3 NewSessionTicket messages (client only, TLS 1.3 only).
- `net\tls\mbedtls_ssl_session_init` — Initialize SSL session structure
- `net\tls\mbedtls_ssl_session_reset` — Reset an already initialized SSL context for re-use while retaining application-set variables, function pointers and data.
- `net\tls\mbedtls_ssl_ticket_init` — Initialize a ticket context. (Just make it ready for mbedtls_ssl_ticket_setup() or mbedtls_ssl_ticket_free().)

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\tls\mbedtls_ssl_cache_remove` — Remove the cache entry by the session ID (Thread-safe if MBEDTLS_THREADING_C is enabled)
- `net\tls\mbedtls_ssl_conf_session_cache` — Set the session cache callbacks (server-side only) If not set, no session resuming is done (except if session tickets are enabled too).
- `net\tls\mbedtls_ssl_conf_session_tickets` — Enable / Disable TLS 1.2 session tickets (client only, TLS 1.2 only).
- `net\tls\mbedtls_ssl_conf_session_tickets_cb` — Configure SSL session ticket callbacks (server only). (Default: none.)
- `net\tls\mbedtls_ssl_session_load` — Load serialized session data into a session structure.
- `net\tls\mbedtls_ssl_session_save` — Save session structure as serialized data in a buffer.
- `net\tls\mbedtls_ssl_ticket_rotate` — Rotate session ticket encryption key to new specified key.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\tls\mbedtls_ssl_cache_set` — Cache set callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)
- `net\tls\mbedtls_ssl_cache_set_max_entries` — Set the maximum number of cache entries (Default: MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES (50))
- `net\tls\mbedtls_ssl_cache_set_timeout` — Set the cache timeout (Default: MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT (1 day))
- `net\tls\mbedtls_ssl_set_session` — Load a session for session resumption.
- `net\tls\mbedtls_ssl_ticket_setup` — Prepare context to be actually used

<a id="purpose-io"></a>
## Secure data transfer

Read and write process application bytes through an established TLS session.

- `net\tls\mbedtls_ssl_check_pending` — Check if there is data already read from the underlying transport but not yet processed.
- `net\tls\mbedtls_ssl_check_record` — Check whether a buffer contains a valid and authentic record that has not been seen before. (DTLS only).
- `net\tls\mbedtls_ssl_close_notify` — Notify the peer that the connection is being closed
- `net\tls\mbedtls_ssl_conf_encrypt_then_mac` — Enable or disable Encrypt-then-MAC (Default: MBEDTLS_SSL_ETM_ENABLED)
- `net\tls\mbedtls_ssl_conf_read_timeout` — Set the timeout period for mbedtls_ssl_read() (Default: no timeout.)
- `net\tls\mbedtls_ssl_get_max_in_record_payload` — Return the current maximum incoming record payload in bytes.
- `net\tls\mbedtls_ssl_get_max_out_record_payload` — Return the current maximum outgoing record payload in bytes.
- `net\tls\mbedtls_ssl_get_record_expansion` — Return the (maximum) number of bytes added by the record
- `net\tls\mbedtls_ssl_read` — Read at most 'len' application data bytes
- `net\tls\mbedtls_ssl_read_early_data` — Read at most 'len' bytes of early data
- `net\tls\mbedtls_ssl_send_alert_message` — Send an alert message
- `net\tls\mbedtls_ssl_write` — Try to write exactly 'len' application data bytes
- `net\tls\mbedtls_ssl_write_early_data` — Try to write exactly 'len' application data bytes while performing the handshake (early data).

[All operator groups](../operators.en.md)
