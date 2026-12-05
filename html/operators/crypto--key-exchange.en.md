# Key agreement

Key agreement — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

Key agreement derives a shared secret from a local private key and a peer public key. Box functions use the peers’ keys for protected messages; beforenm/afternm variants separate shared-state preparation from repeated message operations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-key-exchange"></a>
## Key agreement

### Protected messages between peers

Peer keys and a nonce define the message context; open verifies and decrypts the received result.

- `crypto\crypto_box_curve25519xchacha20poly1305_beforenm`
- `crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_detached`
- `crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_easy`
- `crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_keypair`
- `crypto\crypto_box_curve25519xchacha20poly1305_macbytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`
- `crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_detached`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_easy`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_seal`
- `crypto\crypto_box_curve25519xchacha20poly1305_seal_open`
- `crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`
- `crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305`
- `crypto\crypto_box_curve25519xsalsa20poly1305_afternm`
- `crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`
- `crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_keypair`
- `crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`
- `crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_open`
- `crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`
- `crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`
- `crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`

### Directional session keys

Client and server forms derive separate receive and transmit keys.

- `crypto\crypto_kx_client_session_keys`
- `crypto\crypto_kx_keypair`
- `crypto\crypto_kx_primitive`
- `crypto\crypto_kx_publickeybytes`
- `crypto\crypto_kx_secretkeybytes`
- `crypto\crypto_kx_seed_keypair`
- `crypto\crypto_kx_seedbytes`
- `crypto\crypto_kx_server_session_keys`
- `crypto\crypto_kx_sessionkeybytes`

### Shared-secret derivation

The computation uses a local private key and a peer public key; choose group parameters before the exchange.

- `crypto\crypto_scalarmult`
- `crypto\crypto_scalarmult_base`
- `crypto\crypto_scalarmult_bytes`
- `crypto\crypto_scalarmult_curve25519`
- `crypto\crypto_scalarmult_curve25519_base`
- `crypto\crypto_scalarmult_curve25519_bytes`
- `crypto\crypto_scalarmult_curve25519_scalarbytes`
- `crypto\crypto_scalarmult_primitive`
- `crypto\crypto_scalarmult_ristretto255`
- `crypto\crypto_scalarmult_ristretto255_base`
- `crypto\crypto_scalarmult_ristretto255_bytes`
- `crypto\crypto_scalarmult_ristretto255_scalarbytes`
- `crypto\crypto_scalarmult_scalarbytes`
- `crypto\crypto_x25519`
- `crypto\crypto_x25519_dirty_fast`
- `crypto\crypto_x25519_dirty_small`
- `crypto\crypto_x25519_inverse`
- `crypto\crypto_x25519_public_key`
- `crypto\mbedtls_dhm_calc_secret`
- `crypto\mbedtls_dhm_free` — This function frees and clears the components of a DHM context.
- `crypto\mbedtls_dhm_get_bitlen` — This function returns the size of the prime modulus in bits.
- `crypto\mbedtls_dhm_get_len` — This function returns the size of the prime modulus in bytes.
- `crypto\mbedtls_dhm_get_value` — This function copies a parameter of a DHM key.
- `crypto\mbedtls_dhm_init` — This function initializes the DHM context.
- `crypto\mbedtls_dhm_make_params` — This function generates a DHM key pair and exports its public part together with the DHM parameters in the format used in a TLS ServerKeyExchange handshake message.
- `crypto\mbedtls_dhm_make_public`
- `crypto\mbedtls_dhm_parse_dhm` — This function parses DHM parameters in PEM or DER format.
- `crypto\mbedtls_dhm_parse_dhmfile` — This function loads and parses DHM parameters from a file.
- `crypto\mbedtls_dhm_read_params` — This function parses the DHM parameters in a TLS ServerKeyExchange handshake message (DHM modulus, generator, and public key).
- `crypto\mbedtls_dhm_read_public`
- `crypto\mbedtls_dhm_self_test` — Run the DHM self-test.
- `crypto\mbedtls_dhm_set_group` — This function sets the prime modulus and generator.
- `crypto\mbedtls_ecdh_calc_secret`
- `crypto\mbedtls_ecdh_can_do` — Check whether a given group can be used for ECDH.
- `crypto\mbedtls_ecdh_compute_shared` — This function computes the shared secret.
- `crypto\mbedtls_ecdh_enable_restart` — This function enables restartable EC computations for this context. (Default: disabled.)
- `crypto\mbedtls_ecdh_free` — This function frees a context.
- `crypto\mbedtls_ecdh_gen_public`
- `crypto\mbedtls_ecdh_get_grp_id` — Return the ECP group for provided context.
- `crypto\mbedtls_ecdh_get_params` — This function sets up an ECDH context from an EC key.
- `crypto\mbedtls_ecdh_init` — This function initializes an ECDH context.
- `crypto\mbedtls_ecdh_make_params` — This function generates an EC key pair and exports its in the format used in a TLS ServerKeyExchange handshake message.
- `crypto\mbedtls_ecdh_make_public` — This function generates a public key and exports it as a TLS ClientKeyExchange payload.
- `crypto\mbedtls_ecdh_read_params` — This function parses the ECDHE parameters in a TLS ServerKeyExchange handshake message.
- `crypto\mbedtls_ecdh_read_public` — This function parses and processes the ECDHE payload of a TLS ClientKeyExchange message.
- `crypto\mbedtls_ecdh_setup` — This function sets up the ECDH context with the information given.
- `crypto\psa_raw_key_agreement`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
