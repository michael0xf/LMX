# TLS connections

TLS connections — the Mbed TLS library.

[All operator groups](../operators.en.md)

Group: `net\tls`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |

## Contents

- [Contexts, protocols and options](#purpose-configuration)
- [Certificates and peer verification](#purpose-identity)
- [Secure connection establishment](#purpose-handshake)
- [Sessions and resumption](#purpose-sessions)
- [Secure data transfer](#purpose-io)

<a id="purpose-configuration"></a>
## Contexts, protocols and options

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1078)
- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1079)
- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1081)
- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1082)
- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1084) — Set the supported Application Layer Protocols.
- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1085)
- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1087) — Set the trusted certificate callback.
- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1088) — Set the data required to verify peer certificate
- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1092) — Specify the length of Connection IDs for incoming encrypted DTLS records, as well as the behaviour on unexpected CIDs.
- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1093) — Set the list of allowed ciphersuites and the preference order.
- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1094)
- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1095) — Set the debug callback
- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1096) — Set the Diffie-Hellman public P and G values from big-endian binary presentations. (Default values: MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN)
- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1097) — Set the Diffie-Hellman public P and G values, read from existing context (server-side only)
- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1098) — Set the minimum length for Diffie-Hellman parameters. (Client-side only.) (Default: 1024 bits.)
- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1099) — Set DN hints sent to client in CertificateRequest message
- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1100) — Enable or disable anti-replay protection for DTLS. (DTLS only, no effect on TLS.)
- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1101) — Set a limit on the number of records with a bad MAC before terminating the connection. (DTLS only, no effect on TLS.)
- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1102) — Register callbacks for DTLS cookies (Server only. DTLS only.)
- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1103)
- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1104) — Set the early data mode
- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1106) — Set the current endpoint type
- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1107) — Enable or disable Extended Master Secret negotiation. (Default: MBEDTLS_SSL_EXTENDED_MS_ENABLED)
- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1108) — Retrieve the configuration data set by mbedtls_ssl_conf_async_private_cb().
- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1109) — Get the current endpoint type
- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1110) — Retrieve the user data in an SSL configuration as an integer.
- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1111) — Retrieve the user data in an SSL configuration as a pointer.
- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1112)
- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1115) — Set the maximum amount of 0-RTT data in bytes
- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1116) — Set the maximum fragment length to emit and/or negotiate. (Typical: the smaller of #MBEDTLS_SSL_IN_CONTENT_LEN and #MBEDTLS_SSL_OUT_CONTENT_LEN, usually `2^14` bytes) (Server: set maximum fragment length to emit, usually negotiated by the client during handshake) (Client: set maximum fragment length to emit *and* negotiate with the server during handshake) (Default: #MBEDTLS_SSL_MAX_FRAG_LEN_NONE)
- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1117) — Set the maximum supported version sent from the client side and/or accepted at the server side.
- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1118)
- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1119) — Set the minimum supported version sent from the client side and/or accepted at the server side.
- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1120)
- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1123) — Pick the ciphersuites order according to the second parameter in the SSL Server module (MBEDTLS_SSL_SRV_C). (Default, if never called: MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER)
- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1131) — Set the random number generator callback
- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1135) — Set the user data in an SSL configuration to an integer.
- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1136) — Set the user data in an SSL configuration to a pointer.
- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1137) — Configure allowed signature algorithms for use in TLS key exchange.
- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1138)
- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1140) — Manage support for mki(master key id) value in use_srtp extension.
- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1143) — Set the transport type (TLS or DTLS).
- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1145) — Load reasonable default SSL configuration values. (You need to call mbedtls_ssl_config_init() first.)
- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1146) — Free an SSL configuration context
- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1147) — Initialize an SSL configuration context Just makes the context ready for mbedtls_ssl_config_defaults() or mbedtls_ssl_config_free().
- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1148) — Return the SSL configuration structure associated with the given SSL context.
- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1149) — Load serialized connection data to an SSL context.
- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1150) — Save an active connection as serialized data in a buffer.
- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1152)
- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1153)
- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1154) — Set expiration delay for cookies (Default MBEDTLS_SSL_COOKIE_TIMEOUT)
- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1155) — Setup cookie context (generate keys)
- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1157) — Set the mki_value for the current DTLS-SRTP session.
- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1160) — Free referenced items in an SSL context and clear memory
- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1161) — Get the name of the negotiated Application Layer Protocol.
- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1162) — Retrieve the asynchronous operation user context.
- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1163) — Return the number of application data bytes remaining to be read from the current record.
- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1164) — Return the name of the current ciphersuite
- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1165) — Return the ID of the ciphersuite associated with the given name
- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1166) — Return the id of the current ciphersuite
- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1167) — Return the name of the ciphersuite associated with the given ID
- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1169) — Get the status of the negotiation of the use of early data.
- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1174) — Get information about our request for usage of the CID extension in the current connection.
- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1179)
- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1181) — Retrieve the user data in an SSL context as an integer.
- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1182) — Retrieve the user data in an SSL context as a pointer.
- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1184) — Return the current TLS version
- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1185) — Return the (D)TLS protocol version negotiated in the given connection.
- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1189) — Initialize an SSL context Just makes the context ready for mbedtls_ssl_setup() or mbedtls_ssl_free()
- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1191)
- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1207) — Retrieve the asynchronous operation user context.
- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1208) — Set the underlying BIO callbacks for write, read and read-with-timeout.
- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1209) — Configure the use of the Connection ID (CID) extension in subsequent handshakes.
- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1210) — Set client's transport-level identification info. (Server only. DTLS only.)
- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1211) — Allow or disallow packing of multiple handshake records within a single datagram.
- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1215) — Set the data required to verify peer certificate for the current handshake
- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1216) — Set DN hints sent to client in CertificateRequest message
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1217) — Set the EC J-PAKE password for current handshake.
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1218) — Set the EC J-PAKE opaque password for current handshake.
- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1222) — Set the Maximum Transport Unit (MTU).
- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1224) — Set the timer callbacks (Mandatory for DTLS.)
- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1226) — Set the user data in an SSL context to an integer.
- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1227) — Set the user data in an SSL context to a pointer.
- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1229) — Set up an SSL context for use
- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1236) — TLS-PRF function for key derivation.

<a id="purpose-identity"></a>
## Certificates and peer verification

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1080)
- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1086) — Set the certificate verification mode
- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1089) — Set the certificate selection callback (server-side only).
- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1090) — Set the X.509 security profile used for verification
- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1091) — Whether to send a list of acceptable CAs in CertificateRequest messages. (Default: do send)
- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1122)
- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1124) — Configure pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.
- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1125) — Set the PSK callback (server-side only).
- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1126) — Configure one or more opaque pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.
- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1139) — Set server side ServerName TLS extension callback (optional, server-side only).
- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1142) — Set the supported key exchange modes for TLS 1.3 connections.
- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1144) — Set the verification callback (Optional).
- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1158) — TLS-Exporter to derive shared symmetric keys between server and client.
- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1170) — Get the hostname that checked against the received server certificate.
- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1171) — Retrieve SNI extension value for the current handshake.
- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1175) — Return the peer certificate from the current connection.
- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1176) — Get information about the use of the CID extension in the current connection.
- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1183) — Return the result of the certificate verification
- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1212) — Configure a key export callback. (Default: none.)
- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1213) — Set or reset the hostname to check against the received peer certificate.
- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1214) — Set authmode for the current handshake.
- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1219)
- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1220) — Set the pre-shared Key (PSK) for the current handshake.
- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1221) — Set an opaque pre-shared Key (PSK) for the current handshake.
- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1228) — Set a connection-specific verification callback (optional).

<a id="purpose-handshake"></a>
## Secure connection establishment

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1113) — Set retransmit timeout values for the DTLS handshake. (DTLS only, no effect on TLS.)
- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1114) — Prevent or allow legacy renegotiation. (Default: MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION)
- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1128) — Enable / Disable renegotiation support for connection when initiated by peer (Default: MBEDTLS_SSL_RENEGOTIATION_DISABLED)
- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1129) — Enforce renegotiation requests. (Default: enforced, max_records = 16)
- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1130) — Set record counter threshold for periodic renegotiation. (Default: 2^48 - 1)
- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1168) — Get the negotiated DTLS-SRTP information: Protection profile and MKI value.
- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1186) — Perform the SSL handshake
- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1187)
- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1190) — After calling mbedtls_ssl_handshake() to start the SSL handshake you can call this function to check whether the handshake is over for a given SSL context.
- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1196) — Initiate an SSL renegotiation on the running connection.

<a id="purpose-sessions"></a>
## Sessions and resumption

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1066) — Free referenced items in a cache context and clear memory
- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1067) — Cache get callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1069) — Get the cache timeout
- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1070) — Initialize an SSL cache context
- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1071) — Remove the cache entry by the session ID (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1072) — Cache set callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1073) — Set the maximum number of cache entries (Default: MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES (50))
- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1075) — Set the cache timeout (Default: MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT (1 day))
- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1121) — Number of NewSessionTicket messages for the server to send after handshake completion.
- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1132) — Set the session cache callbacks (server-side only) If not set, no session resuming is done (except if session tickets are enabled too).
- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1133) — Enable / Disable TLS 1.2 session tickets (client only, TLS 1.2 only).
- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1134) — Configure SSL session ticket callbacks (server only). (Default: none.)
- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1141) — Enable / Disable handling of TLS 1.3 NewSessionTicket messages (client only, TLS 1.3 only).
- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1178) — Export a session in order to resume it later.
- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1199) — Free referenced items in an SSL session including the peer certificate and clear memory
- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1200)
- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1201) — Get the size of the session-id.
- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1202) — Get the creation time of a session ticket.
- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1203) — Initialize SSL session structure
- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1204) — Load serialized session data into a session structure.
- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1205) — Reset an already initialized SSL context for re-use while retaining application-set variables, function pointers and data.
- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1206) — Save session structure as serialized data in a buffer.
- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1223) — Load a session for session resumption.
- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1230) — Free a context's content and zeroize it.
- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1231) — Initialize a ticket context. (Just make it ready for mbedtls_ssl_ticket_setup() or mbedtls_ssl_ticket_free().)
- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1233) — Rotate session ticket encryption key to new specified key.
- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1234) — Prepare context to be actually used

<a id="purpose-io"></a>
## Secure data transfer

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1076) — Check if there is data already read from the underlying transport but not yet processed.
- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1077) — Check whether a buffer contains a valid and authentic record that has not been seen before. (DTLS only).
- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1083) — Notify the peer that the connection is being closed
- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1105) — Enable or disable Encrypt-then-MAC (Default: MBEDTLS_SSL_ETM_ENABLED)
- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1127) — Set the timeout period for mbedtls_ssl_read() (Default: no timeout.)
- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1172) — Return the current maximum incoming record payload in bytes.
- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1173) — Return the current maximum outgoing record payload in bytes.
- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1177) — Return the (maximum) number of bytes added by the record
- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1192) — Read at most 'len' application data bytes
- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1193) — Read at most 'len' bytes of early data
- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1197) — Send an alert message
- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1237) — Try to write exactly 'len' application data bytes
- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1238) — Try to write exactly 'len' application data bytes while performing the handshake (early data).

[All operator groups](../operators.en.md)
