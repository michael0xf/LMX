# Message authentication

Message authentication — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-mac"></a>
## Message authentication

- [`crypto\crypto_auth`](../../docs/core_catalog/catalog/base_libsodium.lmx#L170)
- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L171)
- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/catalog/base_libsodium.lmx#L172)
- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L173)
- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/catalog/base_libsodium.lmx#L174)
- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L175)
- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L176)
- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L177)
- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L178)
- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/catalog/base_libsodium.lmx#L179)
- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L180)
- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/catalog/base_libsodium.lmx#L181)
- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/catalog/base_libsodium.lmx#L182)
- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L183)
- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/catalog/base_libsodium.lmx#L184)
- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L185)
- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L186)
- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L187)
- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L188)
- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/catalog/base_libsodium.lmx#L189)
- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L190)
- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L191)
- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/catalog/base_libsodium.lmx#L192)
- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L193)
- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L194)
- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L195)
- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L196)
- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/catalog/base_libsodium.lmx#L197)
- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L198)
- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L199)
- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L200)
- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L201)
- [`crypto\crypto_auth_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L202)
- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/catalog/base_libsodium.lmx#L486)
- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L487)
- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/catalog/base_libsodium.lmx#L488)
- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L489)
- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L490)
- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L491)
- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/catalog/base_libsodium.lmx#L492)
- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L493)
- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/catalog/base_libsodium.lmx#L494)
- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L495)
- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L496)
- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L497)
- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L498)
- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/catalog/base_libsodium.lmx#L499)
- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L500)
- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L501)
- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L502)
- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/catalog/base_libsodium.lmx#L503)
- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/catalog/base_libsodium.lmx#L504)
- [`crypto\crypto_poly1305`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L81)
- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L82)
- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L83)
- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L84)
- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L369) — This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).
- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L474) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L475) — Perform authenticated encryption or decryption (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L477) — This function calculates the full generic CMAC on the input buffer with the provided key.
- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L478) — This function finishes an ongoing CMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L479) — This function starts a new CMAC operation with the same key as the previous one.
- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L480) — This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data.
- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L481) — This function feeds an input buffer into an ongoing CMAC computation.
- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L515) — The CMAC checkup routine.
- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L696) — This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().
- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L697)
- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L698)
- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L699) — This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.
- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L700) — This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.
- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L701)
- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L702)
- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L703) — The HMAC_DRBG Checkup routine.
- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L704) — This function sets the amount of entropy grabbed on each seed or reseed.
- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L705) — This function turns prediction resistance on or off.
- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L706) — Set the reseed interval.
- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L707) — This function updates the state of the HMAC_DRBG context.
- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L709) — This function reads and updates a seed file.
- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L710) — This function writes a seed file.
- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L751) — This function calculates the full generic HMAC on the input buffer with the provided key.
- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L752) — This function finishes the HMAC operation, and writes the result to the output buffer.
- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L753) — This function prepares to authenticate a new message with the same key as the previous HMAC operation.
- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L754) — This function sets the HMAC key and prepares to authenticate a new message.
- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L755) — This function feeds an input buffer into an ongoing HMAC computation.
- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L860) — Translate hmac algorithm OID into md_type
- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L951) — This function generates the Poly1305 Message Authentication Code (MAC).
- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L952) — This function releases and clears the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L953) — This function initializes the specified Poly1305 context.
- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L954) — This function calculates the Poly1305 MAC of the input buffer with the provided key.
- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L955) — The Poly1305 checkup routine.
- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L956) — This function sets the one-time authentication key.
- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L957) — This functions feeds an input buffer into an ongoing Poly1305 computation.
- [`crypto\psa_mac_abort`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1453) — Abort a MAC operation.
- [`crypto\psa_mac_compute`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1454) — Calculate the MAC (message authentication code) of a message.
- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1455)
- [`crypto\psa_mac_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1458) — Add a message fragment to a multipart MAC operation.
- [`crypto\psa_mac_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1459) — Calculate the MAC of a message and compare it with a reference value.
- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1460) — Finish the calculation of the MAC of a message and compare it with an expected value.
- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1461) — Set up a multipart MAC verification operation.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
