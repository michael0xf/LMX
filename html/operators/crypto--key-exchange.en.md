# Key agreement

Key agreement — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt takes the recipient public key and sender secret key; open takes the sender public key and local secret key. Keypair writes both keys; a seed reproduces the pair. |
| `m`, `mlen`, `c`, `clen` | M is plaintext and c ciphertext; encrypt reads m and writes c, while open reads c and writes m. Lengths are bytes. |
| `n`, `mac`, `k` | N is the nonce for the selected box primitive; detached stores the MAC separately. Beforenm writes shared key k, and afternm reads that prepared key. |

Key/nonce/MAC buffers use their family’s sizes. Low-level padded box/open uses a zero prefix according to ZEROBYTES/BOXZEROBYTES; easy and detached take a message without that prefix.

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6797)
- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3986)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6811)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6829)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6846)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6863)
- [`crypto\crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6879)
- [`crypto\crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3992)
- [`crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3998)
- [`crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4004)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6892)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6910)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6927)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6944)
- [`crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4010)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6960)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6975)
- [`crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4016)
- [`crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4022)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6991)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4028)
- [`crypto\crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7005)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7022)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7038)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4034)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4040)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7052)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4046)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4052)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4058)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7065)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7082)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4064)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4070)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7098)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4076)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4082)

### Directional session keys

Client and server forms derive separate receive and transmit keys.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk`, `seed` | Keypair writes a public key and secret key; seed_keypair takes a seed for reproducible generation. |
| `client_pk`, `client_sk`, `server_pk`, `server_sk` | Client/server session-key generation takes the local pair and the other side’s public key. |
| `rx`, `tx` | Output receive and transmit keys: client rx matches server tx, and client tx matches server rx. Family size functions return their sizes. |

- [`crypto\crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8867)
- [`crypto\crypto_kx_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8883)
- [`crypto\crypto_kx_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8896)
- [`crypto\crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4724)
- [`crypto\crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4730)
- [`crypto\crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8907)
- [`crypto\crypto_kx_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4736)
- [`crypto\crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8921)
- [`crypto\crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4742)

### Shared-secret derivation

The computation uses a local private key and a peer public key; choose group parameters before the exchange.

| Arguments | Purpose and use |
| --- | --- |
| `n`, `p`, `q`, `private_key`, `curve_point` | Scalar multiplication reads scalar n and point p and writes q; Monocypher inverse takes private_key and curve_point and writes blind_salt. |
| `your_secret_key`, `their_public_key`, `raw_shared_secret`, `secret_key`, `public_key`, `pk`, `sk` | X25519 uses 32-byte keys and a raw shared secret. Public_key functions take a secret key and write a public key. |
| `ctx`, `dhm`, `grp`, `grp_id`, `gid`, `side`, `param` | The Mbed TLS DHM/ECDH context and group define agreement parameters; side selects local or peer state when importing a key. |
| `output`, `output_size`, `olen`, `buf`, `blen`, `input`, `ilen`, `p`, `end` | Serialize/read/write handles exchange data with byte lengths; output/olen receives the computed secret. ASN.1 parsing advances p toward end. |
| `f_rng`, `p_rng`, `P`, `G`, `d`, `Q`, `z` | DHM specifies modulus P and generator G; ECDH specifies private scalar d, peer point Q and result z. An RNG is passed with its state. |
| `dest`, `x_size`, `dhmin`, `dhminlen`, `path` | `dest` receives the selected DHM multiprecision value. `x_size` is the generated secret exponent size in bytes. `dhmin`/`dhminlen` supplies encoded DHM parameters and their length; PEM includes the terminating NUL. `path` selects a parameter file. |
| `alg`, `key`, `peer_key`, `peer_key_length`, `output_length` | For PSA, `alg` selects the algorithm, `peer_key` holds the peer public key of `peer_key_length` bytes, and `output_length` receives the secret size. For ECDH, `key` is the Mbed TLS key pair to import. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_scalarmult`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9455)
- [`crypto\crypto_scalarmult_base`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9469)
- [`crypto\crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5186)
- [`crypto\crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9482)
- [`crypto\crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9496)
- [`crypto\crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5192)
- [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5198)
- [`crypto\crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9563)
- [`crypto\crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9574)
- [`crypto\crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9588)
- [`crypto\crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5216)
- [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5222)
- [`crypto\crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5228)
- [`crypto\crypto_x25519`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1316)
- [`crypto\crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1330)
- [`crypto\crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1343)
- [`crypto\crypto_x25519_inverse`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1356)
- [`crypto\crypto_x25519_public_key`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1370)
- [`crypto\mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11907)
- [`crypto\mbedtls_dhm_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11924) — This function frees and clears the components of a DHM context.
- [`crypto\mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11936) — This function returns the size of the prime modulus in bits.
- [`crypto\mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11948) — This function returns the size of the prime modulus in bytes.
- [`crypto\mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11960) — This function copies a parameter of a DHM key.
- [`crypto\mbedtls_dhm_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11974) — This function initializes the DHM context.
- [`crypto\mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11986) — This function generates a DHM key pair and exports its public part together with the DHM parameters in the format used in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12003)
- [`crypto\mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12020) — This function parses DHM parameters in PEM or DER format.
- [`crypto\mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12034) — This function loads and parses DHM parameters from a file.
- [`crypto\mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12047) — This function parses the DHM parameters in a TLS ServerKeyExchange handshake message (DHM modulus, generator, and public key).
- [`crypto\mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12061)
- [`crypto\mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9209) — Run the DHM self-test.
- [`crypto\mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12075) — This function sets the prime modulus and generator.
- [`crypto\mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12115)
- [`crypto\mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12132) — Check whether a given group can be used for ECDH.
- [`crypto\mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12144) — This function computes the shared secret.
- [`crypto\mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12161) — This function enables restartable EC computations for this context. (Default: disabled.)
- [`crypto\mbedtls_ecdh_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12173) — This function frees a context.
- [`crypto\mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12185)
- [`crypto\mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12201) — Return the ECP group for provided context.
- [`crypto\mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12213) — This function sets up an ECDH context from an EC key.
- [`crypto\mbedtls_ecdh_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12227) — This function initializes an ECDH context.
- [`crypto\mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12239) — This function generates an EC key pair and exports its in the format used in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12256) — This function generates a public key and exports it as a TLS ClientKeyExchange payload.
- [`crypto\mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12273) — This function parses the ECDHE parameters in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12287) — This function parses and processes the ECDHE payload of a TLS ClientKeyExchange message.
- [`crypto\mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12301) — This function sets up the ECDH context with the information given.
- [`crypto\psa_raw_key_agreement`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23128)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
