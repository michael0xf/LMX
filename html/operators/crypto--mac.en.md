# Message authentication

Message authentication — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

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

- `crypto\crypto_auth`
- `crypto\crypto_auth_bytes`
- `crypto\crypto_auth_keybytes`
- `crypto\crypto_auth_keygen`
- `crypto\crypto_auth_primitive`
- `crypto\crypto_auth_verify`
- `crypto\mbedtls_aes_cmac_prf_128` — This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).
- `crypto\mbedtls_cipher_auth_decrypt_ext` — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- `crypto\mbedtls_cipher_auth_encrypt_ext` — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- `crypto\mbedtls_cipher_cmac` — This function calculates the full generic CMAC on the input buffer with the provided key.
- `crypto\mbedtls_cipher_cmac_finish` — This function finishes an ongoing CMAC operation, and writes the result to the output buffer.
- `crypto\mbedtls_cipher_cmac_reset` — This function starts a new CMAC operation with the same key as the previous one.
- `crypto\mbedtls_cipher_cmac_starts` — This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data.
- `crypto\mbedtls_cipher_cmac_update` — This function feeds an input buffer into an ongoing CMAC computation.
- `crypto\mbedtls_cmac_self_test` — The CMAC checkup routine.
- `crypto\psa_mac_abort` — Abort a MAC operation.
- `crypto\psa_mac_compute` — Calculate the MAC (message authentication code) of a message.
- `crypto\psa_mac_operation_init`
- `crypto\psa_mac_update` — Add a message fragment to a multipart MAC operation.
- `crypto\psa_mac_verify` — Calculate the MAC of a message and compare it with a reference value.
- `crypto\psa_mac_verify_finish` — Finish the calculation of the MAC of a message and compare it with an expected value.
- `crypto\psa_mac_verify_setup` — Set up a multipart MAC verification operation.

### HMAC

HMAC combines a key with a selected hash function and supports one-shot or streaming computation.

- `crypto\crypto_auth_hmacsha256`
- `crypto\crypto_auth_hmacsha256_bytes`
- `crypto\crypto_auth_hmacsha256_final`
- `crypto\crypto_auth_hmacsha256_init`
- `crypto\crypto_auth_hmacsha256_keybytes`
- `crypto\crypto_auth_hmacsha256_keygen`
- `crypto\crypto_auth_hmacsha256_statebytes`
- `crypto\crypto_auth_hmacsha256_update`
- `crypto\crypto_auth_hmacsha256_verify`
- `crypto\crypto_auth_hmacsha512`
- `crypto\crypto_auth_hmacsha512256`
- `crypto\crypto_auth_hmacsha512256_bytes`
- `crypto\crypto_auth_hmacsha512256_final`
- `crypto\crypto_auth_hmacsha512256_init`
- `crypto\crypto_auth_hmacsha512256_keybytes`
- `crypto\crypto_auth_hmacsha512256_keygen`
- `crypto\crypto_auth_hmacsha512256_statebytes`
- `crypto\crypto_auth_hmacsha512256_update`
- `crypto\crypto_auth_hmacsha512256_verify`
- `crypto\crypto_auth_hmacsha512_bytes`
- `crypto\crypto_auth_hmacsha512_final`
- `crypto\crypto_auth_hmacsha512_init`
- `crypto\crypto_auth_hmacsha512_keybytes`
- `crypto\crypto_auth_hmacsha512_keygen`
- `crypto\crypto_auth_hmacsha512_statebytes`
- `crypto\crypto_auth_hmacsha512_update`
- `crypto\crypto_auth_hmacsha512_verify`
- `crypto\mbedtls_hmac_drbg_free` — This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().
- `crypto\mbedtls_hmac_drbg_init`
- `crypto\mbedtls_hmac_drbg_random`
- `crypto\mbedtls_hmac_drbg_random_with_add` — This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.
- `crypto\mbedtls_hmac_drbg_reseed` — This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.
- `crypto\mbedtls_hmac_drbg_seed`
- `crypto\mbedtls_hmac_drbg_seed_buf`
- `crypto\mbedtls_hmac_drbg_self_test` — The HMAC_DRBG Checkup routine.
- `crypto\mbedtls_hmac_drbg_set_entropy_len` — This function sets the amount of entropy grabbed on each seed or reseed.
- `crypto\mbedtls_hmac_drbg_set_prediction_resistance` — This function turns prediction resistance on or off.
- `crypto\mbedtls_hmac_drbg_set_reseed_interval` — Set the reseed interval.
- `crypto\mbedtls_hmac_drbg_update` — This function updates the state of the HMAC_DRBG context.
- `crypto\mbedtls_hmac_drbg_update_seed_file` — This function reads and updates a seed file.
- `crypto\mbedtls_hmac_drbg_write_seed_file` — This function writes a seed file.
- `crypto\mbedtls_md_hmac` — This function calculates the full generic HMAC on the input buffer with the provided key.
- `crypto\mbedtls_md_hmac_finish` — This function finishes the HMAC operation, and writes the result to the output buffer.
- `crypto\mbedtls_md_hmac_reset` — This function prepares to authenticate a new message with the same key as the previous HMAC operation.
- `crypto\mbedtls_md_hmac_starts` — This function sets the HMAC key and prepares to authenticate a new message.
- `crypto\mbedtls_md_hmac_update` — This function feeds an input buffer into an ongoing HMAC computation.
- `crypto\mbedtls_oid_get_md_hmac` — Translate hmac algorithm OID into md_type

### Poly1305 and one-time authenticators

Authentication and verification use a key and the exact message byte sequence.

- `crypto\crypto_onetimeauth`
- `crypto\crypto_onetimeauth_bytes`
- `crypto\crypto_onetimeauth_final`
- `crypto\crypto_onetimeauth_init`
- `crypto\crypto_onetimeauth_keybytes`
- `crypto\crypto_onetimeauth_keygen`
- `crypto\crypto_onetimeauth_poly1305`
- `crypto\crypto_onetimeauth_poly1305_bytes`
- `crypto\crypto_onetimeauth_poly1305_final`
- `crypto\crypto_onetimeauth_poly1305_init`
- `crypto\crypto_onetimeauth_poly1305_keybytes`
- `crypto\crypto_onetimeauth_poly1305_keygen`
- `crypto\crypto_onetimeauth_poly1305_statebytes`
- `crypto\crypto_onetimeauth_poly1305_update`
- `crypto\crypto_onetimeauth_poly1305_verify`
- `crypto\crypto_onetimeauth_primitive`
- `crypto\crypto_onetimeauth_statebytes`
- `crypto\crypto_onetimeauth_update`
- `crypto\crypto_onetimeauth_verify`
- `crypto\crypto_poly1305`
- `crypto\crypto_poly1305_final`
- `crypto\crypto_poly1305_init`
- `crypto\crypto_poly1305_update`
- `crypto\mbedtls_poly1305_finish` — This function generates the Poly1305 Message Authentication Code (MAC).
- `crypto\mbedtls_poly1305_free` — This function releases and clears the specified Poly1305 context.
- `crypto\mbedtls_poly1305_init` — This function initializes the specified Poly1305 context.
- `crypto\mbedtls_poly1305_mac` — This function calculates the Poly1305 MAC of the input buffer with the provided key.
- `crypto\mbedtls_poly1305_self_test` — The Poly1305 checkup routine.
- `crypto\mbedtls_poly1305_starts` — This function sets the one-time authentication key.
- `crypto\mbedtls_poly1305_update` — This functions feeds an input buffer into an ongoing Poly1305 computation.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
