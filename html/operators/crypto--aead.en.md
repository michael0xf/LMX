# Authenticated encryption

Authenticated encryption — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

AEAD encrypts a message and authenticates it. Additional data is authenticated while remaining visible. Detached variants keep the tag separate from the ciphertext; the corresponding combined variants store it with the encrypted message.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-aead"></a>
## Authenticated encryption

### AEGIS-128L

This family combines encrypt/decrypt, detached forms and key, nonce and tag size queries.

- `crypto\crypto_aead_aegis128l_abytes`
- `crypto\crypto_aead_aegis128l_decrypt`
- `crypto\crypto_aead_aegis128l_decrypt_detached`
- `crypto\crypto_aead_aegis128l_encrypt`
- `crypto\crypto_aead_aegis128l_encrypt_detached`
- `crypto\crypto_aead_aegis128l_keybytes`
- `crypto\crypto_aead_aegis128l_keygen`
- `crypto\crypto_aead_aegis128l_messagebytes_max`
- `crypto\crypto_aead_aegis128l_npubbytes`
- `crypto\crypto_aead_aegis128l_nsecbytes`

<a id="example-capi_4ef88f9e4de8749e"></a>
#### Example: `crypto\crypto_aead_aegis128l_abytes`

Query the authentication-tag length of the pinned AEGIS-128L API.

**Checked values**

| Inputs | Result |
| --- | --- |
| No arguments | `32` |

```lmx
Examples:
    usage:
        return: size_t
        run:
            return: C99Direct_capi_4ef88f9e4de8749e\invoke()
```

The example check expects: `32`.

[LMX example](../../docs/core_catalog/bindings/base_libsodium.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/base_libsodium.help.lmx#L56)


### AEGIS-256

Family functions use the matching key, nonce and tag sizes of the selected algorithm.

- `crypto\crypto_aead_aegis256_abytes`
- `crypto\crypto_aead_aegis256_decrypt`
- `crypto\crypto_aead_aegis256_decrypt_detached`
- `crypto\crypto_aead_aegis256_encrypt`
- `crypto\crypto_aead_aegis256_encrypt_detached`
- `crypto\crypto_aead_aegis256_keybytes`
- `crypto\crypto_aead_aegis256_keygen`
- `crypto\crypto_aead_aegis256_messagebytes_max`
- `crypto\crypto_aead_aegis256_npubbytes`
- `crypto\crypto_aead_aegis256_nsecbytes`

### GCM and CCM

State associates the key, nonce and additional data with the encrypted message.

- `crypto\crypto_aead_aes256gcm_abytes`
- `crypto\crypto_aead_aes256gcm_beforenm`
- `crypto\crypto_aead_aes256gcm_decrypt`
- `crypto\crypto_aead_aes256gcm_decrypt_afternm`
- `crypto\crypto_aead_aes256gcm_decrypt_detached`
- `crypto\crypto_aead_aes256gcm_decrypt_detached_afternm`
- `crypto\crypto_aead_aes256gcm_encrypt`
- `crypto\crypto_aead_aes256gcm_encrypt_afternm`
- `crypto\crypto_aead_aes256gcm_encrypt_detached`
- `crypto\crypto_aead_aes256gcm_encrypt_detached_afternm`
- `crypto\crypto_aead_aes256gcm_is_available`
- `crypto\crypto_aead_aes256gcm_keybytes`
- `crypto\crypto_aead_aes256gcm_keygen`
- `crypto\crypto_aead_aes256gcm_messagebytes_max`
- `crypto\crypto_aead_aes256gcm_npubbytes`
- `crypto\crypto_aead_aes256gcm_nsecbytes`
- `crypto\crypto_aead_aes256gcm_statebytes`
- `crypto\mbedtls_ccm_auth_decrypt` — This function performs a CCM authenticated decryption of a buffer.
- `crypto\mbedtls_ccm_encrypt_and_tag` — This function encrypts a buffer using CCM.
- `crypto\mbedtls_ccm_finish` — This function finishes the CCM operation and generates the authentication tag.
- `crypto\mbedtls_ccm_free` — This function releases and clears the specified CCM context and underlying cipher sub-context.
- `crypto\mbedtls_ccm_init` — This function initializes the specified CCM context, to make references valid, and prepare the context for mbedtls_ccm_setkey() or mbedtls_ccm_free().
- `crypto\mbedtls_ccm_self_test` — The CCM checkup routine.
- `crypto\mbedtls_ccm_set_lengths` — This function declares the lengths of the message and additional data for a CCM encryption or decryption operation.
- `crypto\mbedtls_ccm_setkey` — This function initializes the CCM context set in the ctx parameter and sets the encryption key.
- `crypto\mbedtls_ccm_star_auth_decrypt` — This function performs a CCM* authenticated decryption of a buffer.
- `crypto\mbedtls_ccm_star_encrypt_and_tag` — This function encrypts a buffer using CCM*.
- `crypto\mbedtls_ccm_starts` — This function starts a CCM encryption or decryption operation.
- `crypto\mbedtls_ccm_update` — This function feeds an input buffer into an ongoing CCM encryption or decryption operation.
- `crypto\mbedtls_ccm_update_ad` — This function feeds an input buffer as associated data (authenticated but not encrypted data) in a CCM encryption or decryption operation.
- `crypto\mbedtls_gcm_auth_decrypt` — This function performs a GCM authenticated decryption of a buffer.
- `crypto\mbedtls_gcm_crypt_and_tag` — This function performs GCM encryption or decryption of a buffer.
- `crypto\mbedtls_gcm_finish` — This function finishes the GCM operation and generates the authentication tag.
- `crypto\mbedtls_gcm_free` — This function clears a GCM context and the underlying cipher sub-context.
- `crypto\mbedtls_gcm_init` — This function initializes the specified GCM context, to make references valid, and prepares the context for mbedtls_gcm_setkey() or mbedtls_gcm_free().
- `crypto\mbedtls_gcm_self_test` — The GCM checkup routine.
- `crypto\mbedtls_gcm_setkey` — This function associates a GCM context with a cipher algorithm and a key.
- `crypto\mbedtls_gcm_starts` — This function starts a GCM encryption or decryption operation.
- `crypto\mbedtls_gcm_update` — This function feeds an input buffer into an ongoing GCM encryption or decryption operation.
- `crypto\mbedtls_gcm_update_ad` — This function feeds an input buffer as associated data (authenticated but not encrypted data) in a GCM encryption or decryption operation.

### ChaCha20-Poly1305 and XChaCha20-Poly1305

Encryption and tag verification use the same selected variant and nonce format.

- `crypto\crypto_aead_chacha20poly1305_abytes`
- `crypto\crypto_aead_chacha20poly1305_decrypt`
- `crypto\crypto_aead_chacha20poly1305_decrypt_detached`
- `crypto\crypto_aead_chacha20poly1305_encrypt`
- `crypto\crypto_aead_chacha20poly1305_encrypt_detached`
- `crypto\crypto_aead_chacha20poly1305_ietf_abytes`
- `crypto\crypto_aead_chacha20poly1305_ietf_decrypt`
- `crypto\crypto_aead_chacha20poly1305_ietf_decrypt_detached`
- `crypto\crypto_aead_chacha20poly1305_ietf_encrypt`
- `crypto\crypto_aead_chacha20poly1305_ietf_encrypt_detached`
- `crypto\crypto_aead_chacha20poly1305_ietf_keybytes`
- `crypto\crypto_aead_chacha20poly1305_ietf_keygen`
- `crypto\crypto_aead_chacha20poly1305_ietf_messagebytes_max`
- `crypto\crypto_aead_chacha20poly1305_ietf_npubbytes`
- `crypto\crypto_aead_chacha20poly1305_ietf_nsecbytes`
- `crypto\crypto_aead_chacha20poly1305_keybytes`
- `crypto\crypto_aead_chacha20poly1305_keygen`
- `crypto\crypto_aead_chacha20poly1305_messagebytes_max`
- `crypto\crypto_aead_chacha20poly1305_npubbytes`
- `crypto\crypto_aead_chacha20poly1305_nsecbytes`
- `crypto\crypto_aead_xchacha20poly1305_ietf_abytes`
- `crypto\crypto_aead_xchacha20poly1305_ietf_decrypt`
- `crypto\crypto_aead_xchacha20poly1305_ietf_decrypt_detached`
- `crypto\crypto_aead_xchacha20poly1305_ietf_encrypt`
- `crypto\crypto_aead_xchacha20poly1305_ietf_encrypt_detached`
- `crypto\crypto_aead_xchacha20poly1305_ietf_keybytes`
- `crypto\crypto_aead_xchacha20poly1305_ietf_keygen`
- `crypto\crypto_aead_xchacha20poly1305_ietf_messagebytes_max`
- `crypto\crypto_aead_xchacha20poly1305_ietf_npubbytes`
- `crypto\crypto_aead_xchacha20poly1305_ietf_nsecbytes`
- `crypto\crypto_secretbox_xchacha20poly1305_detached`
- `crypto\crypto_secretbox_xchacha20poly1305_easy`
- `crypto\crypto_secretbox_xchacha20poly1305_keybytes`
- `crypto\crypto_secretbox_xchacha20poly1305_macbytes`
- `crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`
- `crypto\crypto_secretbox_xchacha20poly1305_noncebytes`
- `crypto\crypto_secretbox_xchacha20poly1305_open_detached`
- `crypto\crypto_secretbox_xchacha20poly1305_open_easy`
- `crypto\crypto_secretbox_xsalsa20poly1305`
- `crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`
- `crypto\crypto_secretbox_xsalsa20poly1305_keybytes`
- `crypto\crypto_secretbox_xsalsa20poly1305_keygen`
- `crypto\crypto_secretbox_xsalsa20poly1305_macbytes`
- `crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`
- `crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`
- `crypto\crypto_secretbox_xsalsa20poly1305_open`
- `crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`
- `crypto\mbedtls_chachapoly_auth_decrypt` — This function performs a complete ChaCha20-Poly1305 authenticated decryption with the previously-set key.
- `crypto\mbedtls_chachapoly_encrypt_and_tag` — This function performs a complete ChaCha20-Poly1305 authenticated encryption with the previously-set key.
- `crypto\mbedtls_chachapoly_finish` — This function finished the ChaCha20-Poly1305 operation and generates the MAC (authentication tag).
- `crypto\mbedtls_chachapoly_free` — This function releases and clears the specified ChaCha20-Poly1305 context.
- `crypto\mbedtls_chachapoly_init` — This function initializes the specified ChaCha20-Poly1305 context.
- `crypto\mbedtls_chachapoly_self_test` — The ChaCha20-Poly1305 checkup routine.
- `crypto\mbedtls_chachapoly_setkey` — This function sets the ChaCha20-Poly1305 symmetric encryption key.
- `crypto\mbedtls_chachapoly_starts` — This function starts a ChaCha20-Poly1305 encryption or decryption operation.
- `crypto\mbedtls_chachapoly_update` — Thus function feeds data to be encrypted or decrypted into an on-going ChaCha20-Poly1305 operation.
- `crypto\mbedtls_chachapoly_update_aad` — This function feeds additional data to be authenticated into an ongoing ChaCha20-Poly1305 operation.

### Shared AEAD context

Set the key, nonce and lengths, then provide additional data and message chunks and finish with tag verification.

- `crypto\crypto_aead_init_djb`
- `crypto\crypto_aead_init_ietf`
- `crypto\crypto_aead_init_x`
- `crypto\crypto_aead_lock`
- `crypto\crypto_aead_read`
- `crypto\crypto_aead_unlock`
- `crypto\crypto_aead_write`
- `crypto\crypto_secretbox`
- `crypto\crypto_secretbox_boxzerobytes`
- `crypto\crypto_secretbox_detached`
- `crypto\crypto_secretbox_easy`
- `crypto\crypto_secretbox_keybytes`
- `crypto\crypto_secretbox_keygen`
- `crypto\crypto_secretbox_macbytes`
- `crypto\crypto_secretbox_messagebytes_max`
- `crypto\crypto_secretbox_noncebytes`
- `crypto\crypto_secretbox_open`
- `crypto\crypto_secretbox_open_detached`
- `crypto\crypto_secretbox_open_easy`
- `crypto\crypto_secretbox_primitive`
- `crypto\crypto_secretbox_zerobytes`
- `crypto\psa_aead_abort` — Abort an AEAD operation.
- `crypto\psa_aead_decrypt` — Process an authenticated decryption operation.
- `crypto\psa_aead_decrypt_setup` — Set the key for a multipart authenticated decryption operation.
- `crypto\psa_aead_encrypt` — Process an authenticated encryption operation.
- `crypto\psa_aead_encrypt_setup` — Set the key for a multipart authenticated encryption operation.
- `crypto\psa_aead_finish` — Finish encrypting a message in an AEAD operation.
- `crypto\psa_aead_generate_nonce` — Generate a random nonce for an authenticated encryption operation.
- `crypto\psa_aead_operation_init`
- `crypto\psa_aead_set_lengths` — Declare the lengths of the message and additional data for AEAD.
- `crypto\psa_aead_set_nonce` — Set the nonce for an authenticated encryption or decryption operation.
- `crypto\psa_aead_update`
- `crypto\psa_aead_update_ad` — Pass additional data to an active AEAD operation.
- `crypto\psa_aead_verify` — Finish authenticating and decrypting a message in an AEAD operation.

### Protected message streams

Stream state links successive messages; push and pull handle sending and receiving.

- `crypto\crypto_secretstream_xchacha20poly1305_abytes`
- `crypto\crypto_secretstream_xchacha20poly1305_headerbytes`
- `crypto\crypto_secretstream_xchacha20poly1305_init_pull`
- `crypto\crypto_secretstream_xchacha20poly1305_init_push`
- `crypto\crypto_secretstream_xchacha20poly1305_keybytes`
- `crypto\crypto_secretstream_xchacha20poly1305_keygen`
- `crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`
- `crypto\crypto_secretstream_xchacha20poly1305_pull`
- `crypto\crypto_secretstream_xchacha20poly1305_push`
- `crypto\crypto_secretstream_xchacha20poly1305_rekey`
- `crypto\crypto_secretstream_xchacha20poly1305_statebytes`
- `crypto\crypto_secretstream_xchacha20poly1305_tag_final`
- `crypto\crypto_secretstream_xchacha20poly1305_tag_message`
- `crypto\crypto_secretstream_xchacha20poly1305_tag_push`
- `crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
