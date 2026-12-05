# Authenticated encryption

Authenticated encryption — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `k`, `npub`, `nsec` | Key k and nonce npub are 16 bytes each; pass NULL for nsec. A new message requires a new nonce for the same key. |
| `m`, `mlen`, `c`, `clen` | Encrypt reads m and writes c; decrypt reads c and writes m. Lengths are bytes. |
| `ad`, `adlen` | Additional data is authenticated and supplied unchanged for decrypt. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | The MAC is 32 bytes. Combined form appends it to ciphertext; detached writes it separately to mac. Output pointers report written lengths. |

- [`crypto\crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3716)
- [`crypto\crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5796)
- [`crypto\crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5816)
- [`crypto\crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5836)
- [`crypto\crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5856)
- [`crypto\crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3722)
- [`crypto\crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5877)
- [`crypto\crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3728)
- [`crypto\crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3734)
- [`crypto\crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3740)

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

| Arguments | Purpose and use |
| --- | --- |
| `k`, `npub`, `nsec` | Key k and nonce npub are 32 bytes each; pass NULL for nsec. A new message requires a new nonce for the same key. |
| `m`, `mlen`, `c`, `clen` | Encrypt reads m and writes c; decrypt reads c and writes m. Lengths are bytes. |
| `ad`, `adlen` | Additional data is authenticated and supplied unchanged for decrypt. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | The MAC is 32 bytes. Combined form appends it to ciphertext; detached writes it separately to mac. Output pointers report written lengths. |

- [`crypto\crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3746)
- [`crypto\crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5889)
- [`crypto\crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5909)
- [`crypto\crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5929)
- [`crypto\crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5949)
- [`crypto\crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3752)
- [`crypto\crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5970)
- [`crypto\crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3758)
- [`crypto\crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3764)
- [`crypto\crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3770)

### GCM and CCM

State associates the key, nonce and additional data with the encrypted message.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `ctx_`, `cipher`, `key`, `keybits`, `k` | The context holds the key and GCM/CCM state; keybits is bits. Libsodium AES256-GCM takes a 32-byte key k. |
| `iv`, `iv_len`, `npub`, `nsec` | IV/nonce has an explicit length; libsodium AES256-GCM uses npub[12] and nsec = NULL. CCM takes a nonce of 7…13 bytes. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length` | Libsodium distinguishes plaintext m and ciphertext c; Mbed TLS always reads input and writes output in the direction selected by mode. Lengths are bytes. |
| `ad`, `adlen`, `ad_len`, `add`, `add_len`, `total_ad_len`, `plaintext_len` | Additional data is authenticated. Incremental CCM takes total additional-data and message lengths before processing chunks. |
| `tag`, `tag_len`, `mac` | Detached form passes the tag/MAC separately. GCM takes a tag of 4…16 bytes; CCM takes 4, 6, 8, 10, 12, 14 or 16. |
| `output_size`, `output_length`, `output_len`, `mlen_p`, `clen_p`, `maclen_p` | Destination capacity limits writing; output pointers receive actual lengths. With incremental decrypt, finish tag verification before using plaintext. |
| `input_len`, `input_length` | Input byte count for the current CCM/GCM update call. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3776)
- [`crypto\crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5982)
- [`crypto\crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5995)
- [`crypto\crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6015)
- [`crypto\crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6035)
- [`crypto\crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6055)
- [`crypto\crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6075)
- [`crypto\crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6095)
- [`crypto\crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6115)
- [`crypto\crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6136)
- [`crypto\crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3782)
- [`crypto\crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3788)
- [`crypto\crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6157)
- [`crypto\crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3794)
- [`crypto\crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3800)
- [`crypto\crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3806)
- [`crypto\crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3812)
- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10503) — This function performs a CCM authenticated decryption of a buffer.
- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10524) — This function encrypts a buffer using CCM.
- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10545) — This function finishes the CCM operation and generates the authentication tag.
- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10559) — This function releases and clears the specified CCM context and underlying cipher sub-context.
- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10571) — This function initializes the specified CCM context, to make references valid, and prepare the context for mbedtls_ccm_setkey() or mbedtls_ccm_free().
- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9162) — The CCM checkup routine.
- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10583) — This function declares the lengths of the message and additional data for a CCM encryption or decryption operation.
- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10598) — This function initializes the CCM context set in the ctx parameter and sets the encryption key.
- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10613) — This function performs a CCM* authenticated decryption of a buffer.
- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10634) — This function encrypts a buffer using CCM*.
- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10655) — This function starts a CCM encryption or decryption operation.
- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10670) — This function feeds an input buffer into an ongoing CCM encryption or decryption operation.
- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10687) — This function feeds an input buffer as associated data (authenticated but not encrypted data) in a CCM encryption or decryption operation.
- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13613) — This function performs a GCM authenticated decryption of a buffer.
- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13634) — This function performs GCM encryption or decryption of a buffer.
- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13656) — This function finishes the GCM operation and generates the authentication tag.
- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13673) — This function clears a GCM context and the underlying cipher sub-context.
- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13685) — This function initializes the specified GCM context, to make references valid, and prepares the context for mbedtls_gcm_setkey() or mbedtls_gcm_free().
- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9262) — The GCM checkup routine.
- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13697) — This function associates a GCM context with a cipher algorithm and a key.
- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13712) — This function starts a GCM encryption or decryption operation.
- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13727) — This function feeds an input buffer into an ongoing GCM encryption or decryption operation.
- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13744) — This function feeds an input buffer as associated data (authenticated but not encrypted data) in a GCM encryption or decryption operation.

### ChaCha20-Poly1305 and XChaCha20-Poly1305

Encryption and tag verification use the same selected variant and nonce format.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `key`, `npub`, `n`, `nonce`, `nsec` | The key is 32 bytes. Nonces are 8 bytes for ChaCha20-Poly1305, 12 for IETF and 24 for XChaCha20; Mbed TLS uses 12. In libsodium, nsec = NULL. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length`, `len` | Encrypt transforms plaintext m into c; decrypt reverses it. Mbed TLS reads input and writes output according to mode. All lengths are bytes. |
| `ad`, `adlen`, `aad`, `aad_len` | Additional data is authenticated with the message; decrypt requires the same bytes. |
| `mac`, `tag`, `maclen_p`, `mlen_p`, `clen_p` | The tag/MAC is 16 bytes. Combined stores it with ciphertext, while detached passes it separately; length pointers receive result sizes. |
| `ctx`, `mode` | The Mbed TLS context goes through setkey → starts → update_aad → update → finish. Use decrypt output after tag verification. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3818)
- [`crypto\crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6169)
- [`crypto\crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6189)
- [`crypto\crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6209)
- [`crypto\crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6229)
- [`crypto\crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3824)
- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6250)
- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6270)
- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6290)
- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6310)
- [`crypto\crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3830)
- [`crypto\crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6331)
- [`crypto\crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3836)
- [`crypto\crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3842)
- [`crypto\crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3848)
- [`crypto\crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3854)
- [`crypto\crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6343)
- [`crypto\crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3860)
- [`crypto\crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3866)
- [`crypto\crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3872)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3878)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6355)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6375)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6395)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6415)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3884)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6436)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3890)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3896)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3902)
- [`crypto\crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9722)
- [`crypto\crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9739)
- [`crypto\crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5264)
- [`crypto\crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5270)
- [`crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5276)
- [`crypto\crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5282)
- [`crypto\crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9755)
- [`crypto\crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9772)
- [`crypto\crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9788)
- [`crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5288)
- [`crypto\crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5294)
- [`crypto\crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9804)
- [`crypto\crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5300)
- [`crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5306)
- [`crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5312)
- [`crypto\crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9816)
- [`crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5318)
- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10784) — This function performs a complete ChaCha20-Poly1305 authenticated decryption with the previously-set key.
- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10803) — This function performs a complete ChaCha20-Poly1305 authenticated encryption with the previously-set key.
- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10822) — This function finished the ChaCha20-Poly1305 operation and generates the MAC (authentication tag).
- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10835) — This function releases and clears the specified ChaCha20-Poly1305 context.
- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10847) — This function initializes the specified ChaCha20-Poly1305 context.
- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9178) — The ChaCha20-Poly1305 checkup routine.
- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10859) — This function sets the ChaCha20-Poly1305 symmetric encryption key.
- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10872) — This function starts a ChaCha20-Poly1305 encryption or decryption operation.
- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10886) — Thus function feeds data to be encrypted or decrypted into an on-going ChaCha20-Poly1305 operation.
- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10901) — This function feeds additional data to be authenticated into an ongoing ChaCha20-Poly1305 operation.

### Shared AEAD context

Set the key, nonce and lengths, then provide additional data and message chunks and finish with tag verification.

| Arguments | Purpose and use |
| --- | --- |
| Monocypher: `ctx`, `key`, `nonce` | Key is 32 bytes; init_djb/init_ietf/init_x takes an 8/12/24-byte nonce. Lock/unlock uses a 24-byte nonce; ctx retains state between write/read calls. |
| `plain_text`, `cipher_text`, `text_size`, `mac` | Lock/write reads plaintext, writes the same number of ciphertext bytes and MAC[16]; unlock/read checks the MAC and recovers plaintext. |
| `ad`, `ad_size`, `additional_data`, `additional_data_length` | Additional data is authenticated without encryption; its length is bytes. |
| PSA: `operation`, `alg`, `key`, `nonce`, `nonce_length` | Operation holds incremental AEAD state; alg selects the scheme, and key is a PSA key ID. Nonce has a byte length. |
| `plaintext`, `ciphertext`, `input`, `output`, `plaintext_size`, `ciphertext_size`, `output_size` | PSA encrypt/decrypt takes data and destination capacity; update reads input and writes output. Separate lengths report consumed or produced bytes. |
| `tag`, `tag_size`, `tag_length`, `m`, `mlen`, `c`, `clen`, `n`, `k` | PSA finish/verify passes a separate tag. Libsodium secretbox uses plaintext m, ciphertext c, nonce n and key k; its size functions specify buffer sizes. |
| `ad_length`, `plaintext_length`, `ciphertext_length`, `input_length`, `output_length`, `nonce_size` | `set_lengths` takes total additional-data and message lengths. `input_length` is the next chunk length; output `*_length` pointers receive bytes written. In one-shot calls, the input length is a value and the output length is a pointer. `nonce_size` is the capacity of the generated-nonce buffer. |

- [`crypto\crypto_aead_init_djb`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L540)
- [`crypto\crypto_aead_init_ietf`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L554)
- [`crypto\crypto_aead_init_x`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L568)
- [`crypto\crypto_aead_lock`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L582)
- [`crypto\crypto_aead_read`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L601)
- [`crypto\crypto_aead_unlock`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L619)
- [`crypto\crypto_aead_write`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L638)
- [`crypto\crypto_secretbox`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9601)
- [`crypto\crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5234)
- [`crypto\crypto_secretbox_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9617)
- [`crypto\crypto_secretbox_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9634)
- [`crypto\crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5240)
- [`crypto\crypto_secretbox_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9650)
- [`crypto\crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5246)
- [`crypto\crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5252)
- [`crypto\crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5258)
- [`crypto\crypto_secretbox_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9662)
- [`crypto\crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9678)
- [`crypto\crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9695)
- [`crypto\crypto_secretbox_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9711)
- [`crypto\crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5324)
- [`crypto\psa_aead_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21477) — Abort an AEAD operation.
- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21489) — Process an authenticated decryption operation.
- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21511) — Set the key for a multipart authenticated decryption operation.
- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21525) — Process an authenticated encryption operation.
- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21547) — Set the key for a multipart authenticated encryption operation.
- [`crypto\psa_aead_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21561) — Finish encrypting a message in an AEAD operation.
- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21579) — Generate a random nonce for an authenticated encryption operation.
- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21594)
- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21605) — Declare the lengths of the message and additional data for AEAD.
- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21619) — Set the nonce for an authenticated encryption or decryption operation.
- [`crypto\psa_aead_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21633)
- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21650) — Pass additional data to an active AEAD operation.
- [`crypto\psa_aead_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21664) — Finish authenticating and decrypting a message in an AEAD operation.

### Protected message streams

Stream state links successive messages; push and pull handle sending and receiving.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `k`, `header` | The key is 32 bytes. Init_push creates state and header[24]; the receiver passes that header to init_pull with the same key. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push reads a message and adds 17 bytes to ciphertext; pull recovers plaintext. Lengths are bytes, and *_p pointers receive written sizes. |
| `ad`, `adlen` | Additional data is authenticated for an individual message; pull receives the same bytes. |
| `tag`, `tag_p` | This is a message-type tag: MESSAGE, PUSH, REKEY or FINAL. Push takes tag and pull writes tag_p; the MAC is handled within ciphertext. |

- [`crypto\crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5330)
- [`crypto\crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5336)
- [`crypto\crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9832)
- [`crypto\crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9846)
- [`crypto\crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5342)
- [`crypto\crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9860)
- [`crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5348)
- [`crypto\crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9872)
- [`crypto\crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9891)
- [`crypto\crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9910)
- [`crypto\crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5354)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9922)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9933)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9944)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9955)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
