# Message authentication

Message authentication — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A MAC is a message authentication code computed with a secret key. One side computes it and the other verifies it for the same data. Large messages use init, update and final; verify checks an existing code.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L27451)
- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27452)
- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27480)
- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27481)
- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27482)
- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27483)
- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L28163) — This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).
- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28268) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28269) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L28271) — This function calculates the full generic CMAC on the input buffer with the provided key.
- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28272) — This function finishes an ongoing CMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L28273) — This function starts a new CMAC operation with the same key as the previous one.
- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28274) — This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data.
- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L28275) — This function feeds an input buffer into an ongoing CMAC computation.
- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28309) — The CMAC checkup routine.
- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28902) — Abort a MAC operation.
- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L28903) — Calculate the MAC (message authentication code) of a message.
- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28904)
- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L28907) — Add a message fragment to a multipart MAC operation.
- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28908) — Calculate the MAC of a message and compare it with a reference value.
- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28909) — Finish the calculation of the MAC of a message and compare it with an expected value.
- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28910) — Set up a multipart MAC verification operation.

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

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L27453)
- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27454)
- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L27455)
- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L27456)
- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27457)
- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27458)
- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27459)
- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L27460)
- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27461)
- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L27462)
- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L27463)
- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27464)
- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L27465)
- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L27466)
- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27467)
- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27468)
- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27469)
- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L27470)
- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27471)
- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27472)
- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L27473)
- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L27474)
- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27475)
- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27476)
- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27477)
- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L27478)
- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27479)
- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L28474) — This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().
- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L28475)
- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L28476)
- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L28477) — This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.
- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L28478) — This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.
- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L28479)
- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L28480)
- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28481) — The HMAC_DRBG Checkup routine.
- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L28482) — This function sets the amount of entropy grabbed on each seed or reseed.
- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L28483) — This function turns prediction resistance on or off.
- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L28484) — Set the reseed interval.
- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L28485) — This function updates the state of the HMAC_DRBG context.
- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L28486) — This function reads and updates a seed file.
- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L28487) — This function writes a seed file.
- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L28524) — This function calculates the full generic HMAC on the input buffer with the provided key.
- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28525) — This function finishes the HMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L28526) — This function prepares to authenticate a new message with the same key as the previous HMAC operation.
- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28527) — This function sets the HMAC key and prepares to authenticate a new message.
- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L28528) — This function feeds an input buffer into an ongoing HMAC computation.
- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L28612) — Translate hmac algorithm OID into md_type

### Poly1305 and one-time authenticators

Authentication and verification use a key and the exact message byte sequence.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `key` | Poly1305 takes a 32-byte one-time key; one such key belongs to one message. |
| `in`, `inlen`, `message`, `message_size`, `input`, `ilen` | Message bytes and their length; update adds a chunk of the same message. |
| `out`, `h`, `mac` | A Poly1305 result is 16 bytes. Final/finish writes the MAC, and verify reads the expected h. |
| `state`, `ctx`, `verbose` | State retains processed chunks until completion; verbose enables detailed self-test output. |

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L27813)
- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27814)
- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L27815)
- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L27816)
- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27817)
- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27818)
- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L27819)
- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27820)
- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L27821)
- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L27822)
- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27823)
- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27824)
- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27825)
- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L27826)
- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27827)
- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27828)
- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27829)
- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L27830)
- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L27831)
- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L27833)
- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L27834)
- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L27835)
- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L27836)
- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28700) — This function generates the Poly1305 Message Authentication Code (MAC).
- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L28701) — This function releases and clears the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L28702) — This function initializes the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L28703) — This function calculates the Poly1305 MAC of the input buffer with the provided key.
- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28704) — The Poly1305 checkup routine.
- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28705) — This function sets the one-time authentication key.
- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L28706) — This functions feeds an input buffer into an ongoing Poly1305 computation.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
