# Key agreement

Key agreement — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Key agreement derives a shared secret from a local private key and a peer public key. Box functions use the peers’ keys for protected messages; beforenm/afternm variants separate shared-state preparation from repeated message operations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2027) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9314) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L23176) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4332)
- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5109)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2239)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2469)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L3316)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3157)
- [`crypto\crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4449)
- [`crypto\crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5111)
- [`crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5113)
- [`crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5115)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2260)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2499)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L3341)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3241)
- [`crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5117)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/crypto.lm2#L3023)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L3290)
- [`crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5119)
- [`crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5121)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4496)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5123)
- [`crypto\crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L3321)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3162)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4337)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5125)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L5127)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4454)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5129)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5131)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5133)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L3346)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3246)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5135)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5137)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4501)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5139)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L5141)

### Directional session keys

Client and server forms derive separate receive and transmit keys.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk`, `seed` | Keypair writes a public key and secret key; seed_keypair takes a seed for reproducible generation. |
| `client_pk`, `client_sk`, `server_pk`, `server_sk` | Client/server session-key generation takes the local pair and the other side’s public key. |
| `rx`, `tx` | Output receive and transmit keys: client rx matches server tx, and client tx matches server rx. Family size functions return their sizes. |

- [`crypto\crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L4222)
- [`crypto\crypto_kx_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4171)
- [`crypto\crypto_kx_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3793)
- [`crypto\crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5355)
- [`crypto\crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5357)
- [`crypto\crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4193)
- [`crypto\crypto_kx_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5359)
- [`crypto\crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L4236)
- [`crypto\crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5361)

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

- [`crypto\crypto_scalarmult`](../../docs/core_catalog/bindings/crypto.lm2#L4589)
- [`crypto\crypto_scalarmult_base`](../../docs/core_catalog/bindings/crypto.lm2#L4557)
- [`crypto\crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5499)
- [`crypto\crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L4594)
- [`crypto\crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L4562)
- [`crypto\crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5501)
- [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5503)
- [`crypto\crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3828)
- [`crypto\crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/crypto.lm2#L4609)
- [`crypto\crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/crypto.lm2#L4577)
- [`crypto\crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5509)
- [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5511)
- [`crypto\crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5513)
- [`crypto\crypto_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L23745)
- [`crypto\crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/crypto.lm2#L23693)
- [`crypto\crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/crypto.lm2#L23698)
- [`crypto\crypto_x25519_inverse`](../../docs/core_catalog/bindings/crypto.lm2#L23625)
- [`crypto\crypto_x25519_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L23720)
- [`crypto\mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L12212)
- [`crypto\mbedtls_dhm_free`](../../docs/core_catalog/bindings/crypto.lm2#L14996) — This function frees and clears the components of a DHM context.
- [`crypto\mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L15001) — This function returns the size of the prime modulus in bits.
- [`crypto\mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L15006) — This function returns the size of the prime modulus in bytes.
- [`crypto\mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/crypto.lm2#L10728) — This function copies a parameter of a DHM key.
- [`crypto\mbedtls_dhm_init`](../../docs/core_catalog/bindings/crypto.lm2#L15011) — This function initializes the DHM context.
- [`crypto\mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L9832) — This function generates a DHM key pair and exports its public part together with the DHM parameters in the format used in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L9881)
- [`crypto\mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/crypto.lm2#L11856) — This function parses DHM parameters in PEM or DER format.
- [`crypto\mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/crypto.lm2#L15612) — This function loads and parses DHM parameters from a file.
- [`crypto\mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15533) — This function parses the DHM parameters in a TLS ServerKeyExchange handshake message (DHM modulus, generator, and public key).
- [`crypto\mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L11712)
- [`crypto\mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16608) — Run the DHM self-test.
- [`crypto\mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/crypto.lm2#L15386) — This function sets the prime modulus and generator.
- [`crypto\mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L11421)
- [`crypto\mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L14441) — Check whether a given group can be used for ECDH.
- [`crypto\mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/crypto.lm2#L11369) — This function computes the shared secret.
- [`crypto\mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/crypto.lm2#L15016) — This function enables restartable EC computations for this context. (Default: disabled.)
- [`crypto\mbedtls_ecdh_free`](../../docs/core_catalog/bindings/crypto.lm2#L15021) — This function frees a context.
- [`crypto\mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/crypto.lm2#L11285)
- [`crypto\mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L15026) — Return the ECP group for provided context.
- [`crypto\mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/crypto.lm2#L10921) — This function sets up an ECDH context from an EC key.
- [`crypto\mbedtls_ecdh_init`](../../docs/core_catalog/bindings/crypto.lm2#L15031) — This function initializes an ECDH context.
- [`crypto\mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L11426) — This function generates an EC key pair and exports its in the format used in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L11431) — This function generates a public key and exports it as a TLS ClientKeyExchange payload.
- [`crypto\mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15398) — This function parses the ECDHE parameters in a TLS ServerKeyExchange handshake message.
- [`crypto\mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L11639) — This function parses and processes the ECDHE payload of a TLS ClientKeyExchange message.
- [`crypto\mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/crypto.lm2#L10444) — This function sets up the ECDH context with the information given.
- [`crypto\psa_raw_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L13978)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
