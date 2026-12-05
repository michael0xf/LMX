# Message authentication

Message authentication — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A MAC is a message authentication code computed with a secret key. One side computes it and the other verifies it for the same data. Large messages use init, update and final; verify checks an existing code.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6448)
- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3908)
- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3968)
- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6712)
- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6724)
- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6735)
- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9448) — This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).
- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10915) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10937) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10973) — This function calculates the full generic CMAC on the input buffer with the provided key.
- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10990) — This function finishes an ongoing CMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11003) — This function starts a new CMAC operation with the same key as the previous one.
- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11015) — This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data.
- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11029) — This function feeds an input buffer into an ongoing CMAC computation.
- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9186) — The CMAC checkup routine.
- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22694) — Abort a MAC operation.
- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22706) — Calculate the MAC (message authentication code) of a message.
- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22724)
- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22764) — Add a message fragment to a multipart MAC operation.
- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22778) — Calculate the MAC of a message and compare it with a reference value.
- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22795) — Finish the calculation of the MAC of a message and compare it with an expected value.
- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22809) — Set up a multipart MAC verification operation.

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

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6463)
- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3914)
- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6478)
- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6491)
- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3920)
- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6505)
- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3926)
- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6517)
- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6531)
- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6546)
- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6561)
- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3932)
- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6576)
- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6589)
- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3938)
- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6603)
- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3944)
- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6615)
- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6629)
- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3950)
- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6644)
- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6657)
- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3956)
- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6671)
- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3962)
- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6683)
- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6697)
- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13825) — This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().
- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13837)
- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13849)
- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13863) — This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.
- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13879) — This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.
- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13893)
- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13910)
- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9270) — The HMAC_DRBG Checkup routine.
- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13925) — This function sets the amount of entropy grabbed on each seed or reseed.
- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13938) — This function turns prediction resistance on or off.
- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13951) — Set the reseed interval.
- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13964) — This function updates the state of the HMAC_DRBG context.
- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13978) — This function reads and updates a seed file.
- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13991) — This function writes a seed file.
- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14470) — This function calculates the full generic HMAC on the input buffer with the provided key.
- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14487) — This function finishes the HMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14500) — This function prepares to authenticate a new message with the same key as the previous HMAC operation.
- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14512) — This function sets the HMAC key and prepares to authenticate a new message.
- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14526) — This function feeds an input buffer into an ongoing HMAC computation.
- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15732) — Translate hmac algorithm OID into md_type

### Poly1305 and one-time authenticators

Authentication and verification use a key and the exact message byte sequence.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `key` | Poly1305 takes a 32-byte one-time key; one such key belongs to one message. |
| `in`, `inlen`, `message`, `message_size`, `input`, `ilen` | Message bytes and their length; update adds a chunk of the same message. |
| `out`, `h`, `mac` | A Poly1305 result is 16 bytes. Final/finish writes the MAC, and verify reads the expected h. |
| `state`, `ctx`, `verbose` | State retains processed chunks until completion; verbose enables detailed self-test output. |

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8937)
- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4748)
- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8952)
- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8965)
- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4754)
- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8978)
- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8990)
- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4760)
- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9005)
- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9018)
- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4766)
- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9031)
- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4772)
- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9043)
- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9057)
- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9072)
- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4778)
- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9083)
- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9097)
- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1063)
- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1078)
- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1091)
- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1104)
- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16989) — This function generates the Poly1305 Message Authentication Code (MAC).
- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17002) — This function releases and clears the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17014) — This function initializes the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17026) — This function calculates the Poly1305 MAC of the input buffer with the provided key.
- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9346) — The Poly1305 checkup routine.
- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17041) — This function sets the one-time authentication key.
- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17054) — This functions feeds an input buffer into an ongoing Poly1305 computation.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
