# Key agreement

Key agreement — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-key-exchange"></a>
## Key agreement

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L208)
- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L209)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L210)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L211)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L212)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L213)
- [`crypto\crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L214)
- [`crypto\crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L215)
- [`crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L216)
- [`crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L217)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L218)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L219)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L220)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L221)
- [`crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L222)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/catalog/base_libsodium.lmx#L223)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L224)
- [`crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L225)
- [`crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L226)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L227)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L228)
- [`crypto\crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/catalog/base_libsodium.lmx#L229)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L230)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L231)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L232)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L233)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L234)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L235)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L236)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L237)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L238)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L239)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L240)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L241)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L242)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L243)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L244)
- [`crypto\crypto_kx_client_session_keys`](../../docs/core_catalog/catalog/base_libsodium.lmx#L477)
- [`crypto\crypto_kx_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L478)
- [`crypto\crypto_kx_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L479)
- [`crypto\crypto_kx_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L480)
- [`crypto\crypto_kx_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L481)
- [`crypto\crypto_kx_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L482)
- [`crypto\crypto_kx_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L483)
- [`crypto\crypto_kx_server_session_keys`](../../docs/core_catalog/catalog/base_libsodium.lmx#L484)
- [`crypto\crypto_kx_sessionkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L485)
- [`crypto\crypto_scalarmult`](../../docs/core_catalog/catalog/base_libsodium.lmx#L595)
- [`crypto\crypto_scalarmult_base`](../../docs/core_catalog/catalog/base_libsodium.lmx#L596)
- [`crypto\crypto_scalarmult_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L597)
- [`crypto\crypto_scalarmult_curve25519`](../../docs/core_catalog/catalog/base_libsodium.lmx#L598)
- [`crypto\crypto_scalarmult_curve25519_base`](../../docs/core_catalog/catalog/base_libsodium.lmx#L599)
- [`crypto\crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L600)
- [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L601)
- [`crypto\crypto_scalarmult_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L608)
- [`crypto\crypto_scalarmult_ristretto255`](../../docs/core_catalog/catalog/base_libsodium.lmx#L609)
- [`crypto\crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/catalog/base_libsodium.lmx#L610)
- [`crypto\crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L611)
- [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L612)
- [`crypto\crypto_scalarmult_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L613)
- [`crypto\crypto_x25519`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L99)
- [`crypto\crypto_x25519_dirty_fast`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L100)
- [`crypto\crypto_x25519_dirty_small`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L101)
- [`crypto\crypto_x25519_inverse`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L102)
- [`crypto\crypto_x25519_public_key`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L103)
- [`crypto\mbedtls_dhm_calc_secret`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L552)
- [`crypto\mbedtls_dhm_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L553) — This function frees and clears the components of a DHM context.
- [`crypto\mbedtls_dhm_get_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L554) — This function returns the size of the prime modulus in bits.
- [`crypto\mbedtls_dhm_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L555) — This function returns the size of the prime modulus in bytes.
- [`crypto\mbedtls_dhm_get_value`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L556) — This function copies a parameter of a DHM key.
- [`crypto\mbedtls_dhm_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L557) — This function initializes the DHM context.
- [`crypto\mbedtls_dhm_make_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L558) — This function generates a DHM key pair and exports its public part together with the DHM parameters in the format used in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_dhm_make_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L559)
- [`crypto\mbedtls_dhm_parse_dhm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L560) — This function parses DHM parameters in PEM or DER format.
- [`crypto\mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L561) — This function loads and parses DHM parameters from a file.
- [`crypto\mbedtls_dhm_read_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L562) — This function parses the DHM parameters in a TLS ServerKeyExchange handshake message (DHM modulus, generator, and public key).
- [`crypto\mbedtls_dhm_read_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L563)
- [`crypto\mbedtls_dhm_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L564) — Run the DHM self-test.
- [`crypto\mbedtls_dhm_set_group`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L565) — This function sets the prime modulus and generator.
- [`crypto\mbedtls_ecdh_calc_secret`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L568)
- [`crypto\mbedtls_ecdh_can_do`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L569) — Check whether a given group can be used for ECDH.
- [`crypto\mbedtls_ecdh_compute_shared`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L570) — This function computes the shared secret.
- [`crypto\mbedtls_ecdh_enable_restart`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L571) — This function enables restartable EC computations for this context. (Default: disabled.)
- [`crypto\mbedtls_ecdh_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L572) — This function frees a context.
- [`crypto\mbedtls_ecdh_gen_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L573)
- [`crypto\mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L574) — Return the ECP group for provided context.
- [`crypto\mbedtls_ecdh_get_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L575) — This function sets up an ECDH context from an EC key.
- [`crypto\mbedtls_ecdh_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L576) — This function initializes an ECDH context.
- [`crypto\mbedtls_ecdh_make_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L577) — This function generates an EC key pair and exports its in the format used in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_ecdh_make_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L578) — This function generates a public key and exports it as a TLS ClientKeyExchange payload.
- [`crypto\mbedtls_ecdh_read_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L579) — This function parses the ECDHE parameters in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_ecdh_read_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L580) — This function parses and processes the ECDHE payload of a TLS ClientKeyExchange message.
- [`crypto\mbedtls_ecdh_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L581) — This function sets up the ECDH context with the information given.
- [`crypto\psa_raw_key_agreement`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1486)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
