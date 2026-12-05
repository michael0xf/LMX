# TLS connections

TLS connections — the Mbed TLS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `ciphersuite_id`, `ciphersuite_name` | conf holds shared configuration and ssl connection state. A numeric ID or name selects a cipher-suite description. |
| `protos`, `ciphersuites`, `curves`, `groups`, `sig_algs`, `hashes`, `profiles`, `order` | Lists supply ALPN protocols, cipher suites, key-exchange groups, signature/hash algorithms, and SRTP profiles. Use the terminator specified for each list; order selects preference ordering. |
| `endpoint`, `transport`, `mode`, `limit`, `early_data_enabled`, `ems`, `mfl_code`, `ignore_other_cids`, `len` | endpoint selects client/server and transport TLS/DTLS; remaining options control anti-replay, bad-MAC limit, early data, extended master secret, and fragment size. For conf_cid, len is CID length and ignore_other_cids controls handling of other CIDs. |
| `f_async_sign`, `f_async_decrypt`, `f_async_resume`, `f_async_cancel`, `config_data`, `f_ca_cb`, `p_ca_cb`, `f_cookie_write`, `f_cookie_check`, `p_cookie`, `f_dbg`, `p_dbg`, `f_rng`, `p_rng` | Callbacks provide asynchronous private-key work, CA lookup, cookie writing/checking, diagnostics, and random bytes. Paired p_* values and config_data hold user state. |
| `ca_chain`, `ca_crl`, `crt`, `dhm_P`, `P_len`, `dhm_G`, `G_len`, `dhm_ctx`, `bitlen` | CA chain/CRL supplies trust and revocation data; crt supplies CA-name hints. DH takes modulus P and generator G with byte lengths or an existing dhm_ctx; bitlen is the minimum DH length in bits. |
| `buf`, `buf_len`, `olen` | Context_save writes state into buf of capacity buf_len and reports required/written length through olen; success resets ssl, which no longer represents the saved connection. Context_load reads len bytes from buf. |
| `prf`, `secret`, `slen`, `label`, `random`, `rlen`, `dstbuf`, `dlen` | PRF reads secret of length slen, label, and random data of length rlen; prf selects the algorithm and dstbuf receives dlen bytes. |

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18286)
- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18298)
- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18358) — Set the supported Application Layer Protocols.
- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18371)
- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18401) — Set the trusted certificate callback.
- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18415) — Set the data required to verify peer certificate
- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18468) — Specify the length of Connection IDs for incoming encrypted DTLS records, as well as the behaviour on unexpected CIDs.
- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18482) — Set the list of allowed ciphersuites and the preference order.
- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18495)
- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18508) — Set the debug callback
- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18522) — Set the Diffie-Hellman public P and G values from big-endian binary presentations. (Default values: MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN)
- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18538) — Set the Diffie-Hellman public P and G values, read from existing context (server-side only)
- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18551) — Set the minimum length for Diffie-Hellman parameters. (Client-side only.) (Default: 1024 bits.)
- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18564) — Set DN hints sent to client in CertificateRequest message
- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18577) — Enable or disable anti-replay protection for DTLS. (DTLS only, no effect on TLS.)
- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18590) — Set a limit on the number of records with a bad MAC before terminating the connection. (DTLS only, no effect on TLS.)
- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18603) — Register callbacks for DTLS cookies (Server only. DTLS only.)
- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18618)
- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18631) — Set the early data mode
- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18657) — Set the current endpoint type
- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18670) — Enable or disable Extended Master Secret negotiation. (Default: MBEDTLS_SSL_EXTENDED_MS_ENABLED)
- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18731)
- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18784) — Set the maximum fragment length to emit and/or negotiate. (Typical: the smaller of #MBEDTLS_SSL_IN_CONTENT_LEN and #MBEDTLS_SSL_OUT_CONTENT_LEN, usually `2^14` bytes) (Server: set maximum fragment length to emit, usually negotiated by the client during handshake) (Client: set maximum fragment length to emit *and* negotiate with the server during handshake) (Default: #MBEDTLS_SSL_MAX_FRAG_LEN_NONE)
- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18878) — Pick the ciphersuites order according to the second parameter in the SSL Server module (MBEDTLS_SSL_SRV_C). (Default, if never called: MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER)
- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18988) — Set the random number generator callback
- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19071) — Configure allowed signature algorithms for use in TLS key exchange.
- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19084)
- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19150) — Set the transport type (TLS or DTLS).
- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19228) — Load serialized connection data to an SSL context.
- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19242) — Save an active connection as serialized data in a buffer.
- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19698)
- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20222) — TLS-PRF function for key derivation.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `info`, `ciphersuite_name`, `ciphersuite_id`, `profile` | conf/ssl selects a configuration or connection; info is a cipher-suite description. Cipher names/IDs and profile are converted to the corresponding description. |
| `tls_version`, `major`, `minor`, `max_early_data_size` | conf_min/max functions set version bounds: tls_version is an enum value and major/minor the older representation. max_early_data_size limits early data in bytes. |
| `support_mki_value`, `mki_value`, `mki_len` | support_mki_value enables SRTP MKI; mki_value holds a key identifier of mki_len bytes. |
| `enabled`, `own_cid`, `own_cid_len` | get_own_cid outputs receive the CID-enabled flag, bytes, and length. own_cid has MBEDTLS_SSL_CID_IN_LEN_MAX capacity. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18322)
- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18334)
- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18683) — Retrieve the configuration data set by mbedtls_ssl_conf_async_private_cb().
- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18695) — Get the current endpoint type
- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18707) — Retrieve the user data in an SSL configuration as an integer.
- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18719) — Retrieve the user data in an SSL configuration as a pointer.
- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18771) — Set the maximum amount of 0-RTT data in bytes
- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18797) — Set the maximum supported version sent from the client side and/or accepted at the server side.
- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18810)
- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18824) — Set the minimum supported version sent from the client side and/or accepted at the server side.
- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18837)
- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19111) — Manage support for mki(master key id) value in use_srtp extension.
- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19216) — Return the SSL configuration structure associated with the given SSL context.
- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19308) — Set the mki_value for the current DTLS-SRTP session.
- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19353) — Get the name of the negotiated Application Layer Protocol.
- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19365) — Retrieve the asynchronous operation user context.
- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19377) — Return the number of application data bytes remaining to be read from the current record.
- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19389) — Return the name of the current ciphersuite
- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19401) — Return the ID of the ciphersuite associated with the given name
- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19413) — Return the id of the current ciphersuite
- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19425) — Return the name of the ciphersuite associated with the given ID
- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19450) — Get the status of the negotiation of the use of early data.
- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19511) — Get information about our request for usage of the CID extension in the current connection.
- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19578)
- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19590) — Retrieve the user data in an SSL context as an integer.
- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19602) — Retrieve the user data in an SSL context as a pointer.
- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19626) — Return the current TLS version
- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19638) — Return the (D)TLS protocol version negotiated in the given connection.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `endpoint`, `transport`, `preset` | Config_defaults fills a configuration from role, transport, and preset; setup associates initialized ssl with conf. |
| `n`, `p`, `ctx` | n/p sets a user number or pointer on a configuration/connection. In set_async_operation_data, ctx is operation state; in cookie functions it is a DTLS-cookie context. |
| `f_rng`, `p_rng`, `delay` | Cookie_setup takes a random-byte generator and its state. delay is cookie lifetime: seconds when time is available, otherwise the number of issued cookies; 0 disables expiration. |
| `p_bio`, `f_send`, `f_recv`, `f_recv_timeout`, `p_timer`, `f_set_timer`, `f_get_timer` | Transport callbacks send/receive encrypted data with p_bio; timer callbacks service DTLS timeouts with p_timer. |
| `enable`, `own_cid`, `own_cid_len`, `info`, `ilen`, `allow_packing`, `mtu` | enable and own_cid configure the local CID. info/ilen supplies the client transport ID for DTLS cookies. allow_packing permits record packing; mtu limits datagram byte size. |
| `ca_chain`, `ca_crl`, `crt`, `pw`, `pw_len`, `pwd` | The current handshake receives a trust chain/CRL and CA hints. EC-JPAKE takes password pw of pw_len bytes or opaque key ID pwd. |

- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19045) — Set the user data in an SSL configuration to an integer.
- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19058) — Set the user data in an SSL configuration to a pointer.
- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19177) — Load reasonable default SSL configuration values. (You need to call mbedtls_ssl_config_init() first.)
- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19281) — Set expiration delay for cookies (Default MBEDTLS_SSL_COOKIE_TIMEOUT)
- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19294) — Setup cookie context (generate keys)
- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19865) — Retrieve the asynchronous operation user context.
- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19878) — Set the underlying BIO callbacks for write, read and read-with-timeout.
- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19894) — Configure the use of the Connection ID (CID) extension in subsequent handshakes.
- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19909) — Set client's transport-level identification info. (Server only. DTLS only.)
- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19923) — Allow or disallow packing of multiple handshake records within a single datagram.
- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19976) — Set the data required to verify peer certificate for the current handshake
- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19990) — Set DN hints sent to client in CertificateRequest message
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20003) — Set the EC J-PAKE password for current handshake.
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20017) — Set the EC J-PAKE opaque password for current handshake.
- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20071) — Set the Maximum Transport Unit (MTU).
- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20097) — Set the timer callbacks (Mandatory for DTLS.)
- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20112) — Set the user data in an SSL context to an integer.
- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20125) — Set the user data in an SSL context to a pointer.
- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20152) — Set up an SSL context for use

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conf`, `ctx`, and `ssl` are respectively TLS configuration, cookie context, and connection. The corresponding free function releases their owned resources.

- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19192) — Free an SSL configuration context
- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19257)
- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19341) — Free referenced items in an SSL context and clear memory

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`conf`, `ctx`, and `ssl` are caller-allocated configuration, cookie, and connection structures. Init prepares them for subsequent setup and use.

- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19204) — Initialize an SSL configuration context Just makes the context ready for mbedtls_ssl_config_defaults() or mbedtls_ssl_config_free().
- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19269)
- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19674) — Initialize an SSL context Just makes the context ready for mbedtls_ssl_setup() or mbedtls_ssl_free()

<a id="purpose-identity"></a>
## Certificates and peer verification

Trusted certificates and the expected peer name define remote-peer requirements.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `ssl`, `info` | ssl is the connection to query; queries return its hostname, peer certificate, or verification flags. info selects a cipher suite whose key length is returned in bits. |
| `name_len`, `enabled`, `peer_cid`, `peer_cid_len` | Get_hs_sni returns SNI-name bytes and writes their length to name_len. Get_peer_cid fills enabled, peer_cid, and its length; buffer capacity is MBEDTLS_SSL_CID_OUT_LEN_MAX. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18310)
- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19462) — Get the hostname that checked against the received server certificate.
- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19474) — Retrieve SNI extension value for the current handshake.
- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19526) — Return the peer certificate from the current connection.
- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19538) — Get information about the use of the CID extension in the current connection.
- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19614) — Return the result of the certificate verification

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `authmode`, `profile`, `cert_req_ca_list`, `own_cert`, `pk_key`, `kex_modes` | conf/ssl selects configuration or connection. authmode selects certificate-verification requirements; profile constrains certificates and cert_req_ca_list enables the CA list. own_cert/pk_key is the local certificate/key pair; kex_modes selects TLS 1.3 exchange modes. |
| `psk`, `psk_len`, `psk_identity`, `psk_identity_len` | PSK and its identity are bytes with lengths; in conf_psk_opaque, psk is a PSA key ID rather than a byte address. |
| `f_cert_cb`, `f_psk`, `p_psk`, `f_sni`, `p_sni`, `f_vrfy`, `p_vrfy` | Callbacks select a certificate, PSK by identity, SNI-specific settings, and verification result; p_psk/p_sni/p_vrfy holds user state. |
| `out`, `key_len`, `label`, `label_len`, `context`, `context_len`, `use_context` | Export_keying_material writes key_len bytes to out. label and its length distinguish the key purpose; use_context enables additional context/context_len. |

- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18388) — Set the certificate verification mode
- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18429) — Set the certificate selection callback (server-side only).
- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18442) — Set the X.509 security profile used for verification
- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18455) — Whether to send a list of acceptable CAs in CertificateRequest messages. (Default: do send)
- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18864)
- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18891) — Configure pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.
- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18907) — Set the PSK callback (server-side only).
- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18921) — Configure one or more opaque pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.
- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19097) — Set server side ServerName TLS extension callback (optional, server-side only).
- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19137) — Set the supported key exchange modes for TLS 1.3 connections.
- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19163) — Set the verification callback (Optional).
- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19322) — TLS-Exporter to derive shared symmetric keys between server and client.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ssl`, `hostname`, `authmode`, `own_cert`, `pk_key` | Settings apply to one connection or its current handshake: hostname supplies the peer name, authmode verification mode, and own_cert/pk_key the certificate/key pair. |
| `psk`, `psk_len` | Set_hs_psk takes psk_len secret bytes; set_hs_psk_opaque takes a PSA key ID as psk. |
| `f_export_keys`, `p_export_keys`, `f_vrfy`, `p_vrfy` | Key-export and verification callbacks receive their respective user-state pointers. |

- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19936) — Configure a key export callback. (Default: none.)
- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19950) — Set or reset the hostname to check against the received peer certificate.
- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19963) — Set authmode for the current handshake.
- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20030)
- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20044) — Set the pre-shared Key (PSK) for the current handshake.
- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20058) — Set an opaque pre-shared Key (PSK) for the current handshake.
- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20138) — Set a connection-specific verification callback (optional).

<a id="purpose-handshake"></a>
## Secure connection establishment

The handshake negotiates parameters and verifies peers; continue it as transport reads or writes are requested.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl` | conf configures negotiation; ssl holds handshake/renegotiation progress. Handshake_step performs one step and is_handshake_over checks completion. |
| `min`, `max`, `allow_legacy`, `renegotiation`, `max_records`, `period` | min/max are DTLS timeout bounds in milliseconds. Flags control renegotiation; max_records limits waiting for the peer response. period is a record-counter threshold encoded as a big-endian 64-bit integer, not a time interval. |
| `dtls_srtp_info` | Output structure receiving the negotiated DTLS-SRTP profile and related parameters. |

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18744) — Set retransmit timeout values for the DTLS handshake. (DTLS only, no effect on TLS.)
- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18758) — Prevent or allow legacy renegotiation. (Default: MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION)
- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18949) — Enable / Disable renegotiation support for connection when initiated by peer (Default: MBEDTLS_SSL_RENEGOTIATION_DISABLED)
- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18962) — Enforce renegotiation requests. (Default: enforced, max_records = 16)
- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18975) — Set record counter threshold for periodic renegotiation. (Default: 2^48 - 1)
- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19437) — Get the negotiated DTLS-SRTP information: Protection profile and MKI value.
- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19650) — Perform the SSL handshake
- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19662)
- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19686) — After calling mbedtls_ssl_handshake() to start the SSL handshake you can call this function to check whether the handshake is over for a given SSL context.
- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19737) — Initiate an SSL renegotiation on the running connection.

<a id="purpose-sessions"></a>
## Sessions and resumption

Saved session data supports permitted resumption of a protected connection.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`cache`, `ctx`, and `session` are the session cache, ticket context, and saved session to release, respectively.

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18154) — Free referenced items in a cache context and clear memory
- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19763) — Free referenced items in an SSL session including the peer certificate and clear memory
- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20165) — Free a context's content and zeroize it.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `cache`, `data`, `session_id`, `session_id_len` | cache/data selects the cache; cache_get looks up session_id of session_id_len bytes. Get_timeout returns cache lifetime in seconds. |
| `ssl`, `session`, `ticket_creation_time` | Get_session copies connection ssl’s session into session; cache_get also fills session. Other queries read it; ticket_creation_time receives ticket creation time in milliseconds. |

- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18166) — Cache get callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18181) — Get the cache timeout
- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19565) — Export a session in order to resume it later.
- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19775)
- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19787) — Get the size of the session-id.
- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19799) — Get the creation time of a session ticket.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `cache`, `ctx`, `session`, `ssl` | Init prepares cache, ticket, or session structures. Session_reset clears connection ssl for reuse while retaining application-set variables and callbacks. |
| `conf`, `num_tickets`, `signal_new_session_tickets` | In the configuration, num_tickets sets the number of new TLS 1.3 tickets; signal_new_session_tickets enables notifying the application when they arrive. |

- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18193) — Initialize an SSL cache context
- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18851) — Number of NewSessionTicket messages for the server to send after handshake completion.
- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19124) — Enable / Disable handling of TLS 1.3 NewSessionTicket messages (client only, TLS 1.3 only).
- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19812) — Initialize SSL session structure
- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19838) — Reset an already initialized SSL context for re-use while retaining application-set variables, function pointers and data.
- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20177) — Initialize a ticket context. (Just make it ready for mbedtls_ssl_ticket_setup() or mbedtls_ssl_ticket_free().)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `conf`, `use_tickets` | data selects the cache and session_id with byte length the record to remove. conf/use_tickets enables tickets in connection settings. |
| `p_cache`, `f_get_cache`, `f_set_cache`, `p_ticket`, `f_ticket_write`, `f_ticket_parse` | Callbacks read/write the cache or create/parse tickets; p_cache/p_ticket holds their user state. |
| `session`, `buf`, `len`, `buf_len`, `olen` | Session_load reads len bytes from buf into session; save writes it to buf of capacity buf_len and reports required/written length through olen. |
| `ctx`, `name`, `nlength`, `k`, `klength`, `lifetime` | Ticket_rotate changes context ctx’s key: name/nlength is the key name and k/klength its bytes. lifetime is ticket lifetime in seconds. |

- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18205) — Remove the cache entry by the session ID (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19002) — Set the session cache callbacks (server-side only) If not set, no session resuming is done (except if session tickets are enabled too).
- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19017) — Enable / Disable TLS 1.2 session tickets (client only, TLS 1.2 only).
- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19030) — Configure SSL session ticket callbacks (server only). (Default: none.)
- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19824) — Load serialized session data into a session structure.
- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19850) — Save session structure as serialized data in a buffer.
- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20189) — Rotate session ticket encryption key to new specified key.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `session`, `ssl` | Cache_set stores session under session_id of the supplied length in cache data. Set_session supplies a saved session for ssl to resume. |
| `cache`, `max`, `timeout` | max limits cache entries; timeout supplies cache lifetime in seconds. |
| `ctx`, `f_rng`, `p_rng`, `cipher`, `lifetime` | Ticket_setup takes a random-byte generator and its state, ticket-protection cipher, and lifetime in seconds. |

- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18219) — Cache set callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18234) — Set the maximum number of cache entries (Default: MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES (50))
- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18247) — Set the cache timeout (Default: MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT (1 day))
- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20084) — Load a session for session resumption.
- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20206) — Prepare context to be actually used

<a id="purpose-io"></a>
## Secure data transfer

Read and write process application bytes through an established TLS session.

| Arguments | Purpose and use |
| --- | --- |
| `ssl`, `conf`, `etm`, `timeout` | ssl is the connection and conf its settings. etm selects Encrypt-then-MAC; timeout supplies the read timeout in milliseconds. |
| `buf`, `len`, `buflen` | Read fills buf of capacity len; write reads len bytes; a successful result reports the actual byte count. Check_record checks the first DTLS record in a buflen-byte buffer and modifies that buffer. |
| `level`, `message` | Level and code of the TLS alert to send to the peer; close_notify sends the connection-close notification. |

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18260) — Check if there is data already read from the underlying transport but not yet processed.
- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18272) — Check whether a buffer contains a valid and authentic record that has not been seen before. (DTLS only).
- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18346) — Notify the peer that the connection is being closed
- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18644) — Enable or disable Encrypt-then-MAC (Default: MBEDTLS_SSL_ETM_ENABLED)
- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18936) — Set the timeout period for mbedtls_ssl_read() (Default: no timeout.)
- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19487) — Return the current maximum incoming record payload in bytes.
- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19499) — Return the current maximum outgoing record payload in bytes.
- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19553) — Return the (maximum) number of bytes added by the record
- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19709) — Read at most 'len' application data bytes
- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19723) — Read at most 'len' bytes of early data
- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L19749) — Send an alert message
- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20241) — Try to write exactly 'len' application data bytes
- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20255) — Try to write exactly 'len' application data bytes while performing the handshake (early data).

[All operator groups](../operators.en.md)
