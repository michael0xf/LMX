# Message authentication

Message authentication — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A MAC is a message authentication code computed with a secret key. One side computes it and the other verifies it for the same data. Large messages use init, update and final; verify checks an existing code.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2027) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9314) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L23176) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-mac"></a>
## Message authentication

### Shared MAC context

The context retains the algorithm and key between successive message chunks.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `operation`, `cipher_info`, `alg` | Context/operation holds a MAC computation; cipher_info or PSA alg selects the scheme. |
| `k`, `key`, `key_len`, `keylen`, `keybits` | The key supplies the MAC secret; byte lengths describe a raw key, and keybits counts bits. In PSA, key is a key ID. |
| `in`, `inlen`, `input`, `in_len`, `ilen`, `input_length` | Input message bytes and length; update adds the next chunk. |
| `out`, `h`, `output`, `output_len`, `mac`, `mac_size`, `mac_length` | Compute/final writes a MAC; verify reads an expected MAC. Mac_size is capacity, and mac_length is actual or expected length according to the call form. |
| `iv`, `iv_len`, `ad`, `ad_len`, `olen`, `tag_len` | Cipher_auth encrypt/decrypt takes an IV and additional data; output receives transformed bytes with a tag of the selected length. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L3079)
- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5083)
- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5103)
- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L3990)
- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3763)
- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3056)
- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L13336) — This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).
- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12312) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12317) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L12593) — This function calculates the full generic CMAC on the input buffer with the provided key.
- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L15476) — This function finishes an ongoing CMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L14911) — This function starts a new CMAC operation with the same key as the previous one.
- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L11793) — This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data.
- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L11707) — This function feeds an input buffer into an ongoing CMAC computation.
- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16604) — The CMAC checkup routine.
- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L16118) — Abort a MAC operation.
- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L14010) — Calculate the MAC (message authentication code) of a message.
- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L14257)
- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L11955) — Add a message fragment to a multipart MAC operation.
- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L14143) — Calculate the MAC of a message and compare it with a reference value.
- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L11979) — Finish the calculation of the MAC of a message and compare it with an expected value.
- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L13708) — Set up a multipart MAC verification operation.

### HMAC

HMAC combines a key with a selected hash function and supports one-shot or streaming computation.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `ctx`, `md_info` | HMAC state persists through init/starts, update and final/finish; md_info selects the hash. HMAC-DRBG uses a distinct ctx type for generation. |
| `k`, `key`, `keylen`, `in`, `inlen`, `input`, `ilen` | HMAC takes a key and message bytes with lengths; keygen fills a key. |
| `out`, `h`, `output`, `out_len`, `output_len` | HMAC final writes a MAC, while verify reads h. DRBG random writes the requested random-byte count to output. |
| `f_entropy`, `p_entropy`, `p_rng`, `additional`, `add_len`, `custom`, `len`, `data`, `data_len` | DRBG takes an entropy callback with state, optional additional input and personalization/seed buffers. |
| `resistance`, `interval`, `path`, `verbose` | Prediction resistance selects reseeding before generation; interval counts requests until reseed. Path selects a seed file, and verbose selects self-test output. |
| `oid`, `md_hmac` | `oid` is the input ASN.1 HMAC OID; `md_hmac` receives the corresponding hash-algorithm identifier. |

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L3084)
- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5085)
- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L4808)
- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L2658)
- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5087)
- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L3975)
- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5089)
- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2848)
- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3041)
- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L3089)
- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L3094)
- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5091)
- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L4813)
- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L2663)
- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5093)
- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L3980)
- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5095)
- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2853)
- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3046)
- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5097)
- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L4818)
- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L2668)
- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5099)
- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L3985)
- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5101)
- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L2858)
- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3051)
- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L15091) — This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().
- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L15096)
- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L12051)
- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L12773) — This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.
- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L11627) — This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.
- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L11405)
- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L10974)
- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16616) — The HMAC_DRBG Checkup routine.
- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L12996) — This function sets the amount of entropy grabbed on each seed or reseed.
- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L9679) — This function turns prediction resistance on or off.
- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L9630) — Set the reseed interval.
- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L11610) — This function updates the state of the HMAC_DRBG context.
- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L15554) — This function reads and updates a seed file.
- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L15559) — This function writes a seed file.
- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L12668) — This function calculates the full generic HMAC on the input buffer with the provided key.
- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L15486) — This function finishes the HMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L15141) — This function prepares to authenticate a new message with the same key as the previous HMAC operation.
- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L11805) — This function sets the HMAC key and prepares to authenticate a new message.
- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L11722) — This function feeds an input buffer into an ongoing HMAC computation.
- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L16066) — Translate hmac algorithm OID into md_type

### Poly1305 and one-time authenticators

Authentication and verification use a key and the exact message byte sequence.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `key` | Poly1305 takes a 32-byte one-time key; one such key belongs to one message. |
| `in`, `inlen`, `message`, `message_size`, `input`, `ilen` | Message bytes and their length; update adds a chunk of the same message. |
| `out`, `h`, `mac` | A Poly1305 result is 16 bytes. Final/finish writes the MAC, and verify reads the expected h. |
| `state`, `ctx`, `verbose` | State retains processed chunks until completion; verbose enables detailed self-test output. |

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L3099)
- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5363)
- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L4843)
- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L4792)
- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5365)
- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L4030)
- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L3104)
- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5367)
- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L4848)
- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L4797)
- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5369)
- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L4035)
- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5371)
- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L2893)
- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3061)
- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3798)
- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5373)
- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L2898)
- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3066)
- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L23263)
- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L23308)
- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L23297)
- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L23429)
- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L10336) — This function generates the Poly1305 Message Authentication Code (MAC).
- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L15231) — This function releases and clears the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L15236) — This function initializes the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L9409) — This function calculates the Poly1305 MAC of the input buffer with the provided key.
- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16628) — The Poly1305 checkup routine.
- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L10320) — This function sets the one-time authentication key.
- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L11732) — This functions feeds an input buffer into an ongoing Poly1305 computation.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
