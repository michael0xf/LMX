# Authenticated encryption

Authenticated encryption — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-aead"></a>
## Authenticated encryption

- [`crypto\crypto_aead_aegis128l_abytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L103)
- [`crypto\crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L104)
- [`crypto\crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L105)
- [`crypto\crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L106)
- [`crypto\crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L107)
- [`crypto\crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L108)
- [`crypto\crypto_aead_aegis128l_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L109)
- [`crypto\crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L110)
- [`crypto\crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L111)
- [`crypto\crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L112)
- [`crypto\crypto_aead_aegis256_abytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L113)
- [`crypto\crypto_aead_aegis256_decrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L114)
- [`crypto\crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L115)
- [`crypto\crypto_aead_aegis256_encrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L116)
- [`crypto\crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L117)
- [`crypto\crypto_aead_aegis256_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L118)
- [`crypto\crypto_aead_aegis256_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L119)
- [`crypto\crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L120)
- [`crypto\crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L121)
- [`crypto\crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L122)
- [`crypto\crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L123)
- [`crypto\crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L124)
- [`crypto\crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L125)
- [`crypto\crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L126)
- [`crypto\crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L127)
- [`crypto\crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L128)
- [`crypto\crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L129)
- [`crypto\crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L130)
- [`crypto\crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L131)
- [`crypto\crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L132)
- [`crypto\crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/catalog/base_libsodium.lmx#L133)
- [`crypto\crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L134)
- [`crypto\crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L135)
- [`crypto\crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L136)
- [`crypto\crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L137)
- [`crypto\crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L138)
- [`crypto\crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L139)
- [`crypto\crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L140)
- [`crypto\crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L141)
- [`crypto\crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L142)
- [`crypto\crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L143)
- [`crypto\crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L144)
- [`crypto\crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L145)
- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L146)
- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L147)
- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L148)
- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L149)
- [`crypto\crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L150)
- [`crypto\crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L151)
- [`crypto\crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L152)
- [`crypto\crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L153)
- [`crypto\crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L154)
- [`crypto\crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L155)
- [`crypto\crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L156)
- [`crypto\crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L157)
- [`crypto\crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L158)
- [`crypto\crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L159)
- [`crypto\crypto_aead_init_djb`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L44)
- [`crypto\crypto_aead_init_ietf`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L45)
- [`crypto\crypto_aead_init_x`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L46)
- [`crypto\crypto_aead_lock`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L47)
- [`crypto\crypto_aead_read`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L48)
- [`crypto\crypto_aead_unlock`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L49)
- [`crypto\crypto_aead_write`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L50)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L160)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L161)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L162)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/catalog/base_libsodium.lmx#L163)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L164)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L165)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L166)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L167)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L168)
- [`crypto\crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L169)
- [`crypto\crypto_secretbox`](../../docs/core_catalog/catalog/base_libsodium.lmx#L614)
- [`crypto\crypto_secretbox_boxzerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L615)
- [`crypto\crypto_secretbox_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L616)
- [`crypto\crypto_secretbox_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L617)
- [`crypto\crypto_secretbox_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L618)
- [`crypto\crypto_secretbox_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L619)
- [`crypto\crypto_secretbox_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L620)
- [`crypto\crypto_secretbox_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L621)
- [`crypto\crypto_secretbox_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L622)
- [`crypto\crypto_secretbox_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L623)
- [`crypto\crypto_secretbox_open_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L624)
- [`crypto\crypto_secretbox_open_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L625)
- [`crypto\crypto_secretbox_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L626)
- [`crypto\crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L627)
- [`crypto\crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L628)
- [`crypto\crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L629)
- [`crypto\crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L630)
- [`crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L631)
- [`crypto\crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L632)
- [`crypto\crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L633)
- [`crypto\crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L634)
- [`crypto\crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/catalog/base_libsodium.lmx#L635)
- [`crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L636)
- [`crypto\crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L637)
- [`crypto\crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L638)
- [`crypto\crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L639)
- [`crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L640)
- [`crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L641)
- [`crypto\crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L642)
- [`crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L643)
- [`crypto\crypto_secretbox_zerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L644)
- [`crypto\crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L645)
- [`crypto\crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L646)
- [`crypto\crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/catalog/base_libsodium.lmx#L647)
- [`crypto\crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/catalog/base_libsodium.lmx#L648)
- [`crypto\crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L649)
- [`crypto\crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/catalog/base_libsodium.lmx#L650)
- [`crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L651)
- [`crypto\crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/catalog/base_libsodium.lmx#L652)
- [`crypto\crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/catalog/base_libsodium.lmx#L653)
- [`crypto\crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/catalog/base_libsodium.lmx#L654)
- [`crypto\crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L655)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/catalog/base_libsodium.lmx#L656)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/catalog/base_libsodium.lmx#L657)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/catalog/base_libsodium.lmx#L658)
- [`crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/catalog/base_libsodium.lmx#L659)
- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L444) — This function performs a CCM authenticated decryption of a buffer.
- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L445) — This function encrypts a buffer using CCM.
- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L446) — This function finishes the CCM operation and generates the authentication tag.
- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L447) — This function releases and clears the specified CCM context and underlying cipher sub-context.
- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L448) — This function initializes the specified CCM context, to make references valid, and prepare the context for mbedtls_ccm_setkey() or mbedtls_ccm_free().
- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L449) — The CCM checkup routine.
- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L450) — This function declares the lengths of the message and additional data for a CCM encryption or decryption operation.
- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L451) — This function initializes the CCM context set in the ctx parameter and sets the encryption key.
- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L452) — This function performs a CCM* authenticated decryption of a buffer.
- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L453) — This function encrypts a buffer using CCM*.
- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L454) — This function starts a CCM encryption or decryption operation.
- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L455) — This function feeds an input buffer into an ongoing CCM encryption or decryption operation.
- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L456) — This function feeds an input buffer as associated data (authenticated but not encrypted data) in a CCM encryption or decryption operation.
- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L464) — This function performs a complete ChaCha20-Poly1305 authenticated decryption with the previously-set key.
- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L465) — This function performs a complete ChaCha20-Poly1305 authenticated encryption with the previously-set key.
- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L466) — This function finished the ChaCha20-Poly1305 operation and generates the MAC (authentication tag).
- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L467) — This function releases and clears the specified ChaCha20-Poly1305 context.
- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L468) — This function initializes the specified ChaCha20-Poly1305 context.
- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L469) — The ChaCha20-Poly1305 checkup routine.
- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L470) — This function sets the ChaCha20-Poly1305 symmetric encryption key.
- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L471) — This function starts a ChaCha20-Poly1305 encryption or decryption operation.
- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L472) — Thus function feeds data to be encrypted or decrypted into an on-going ChaCha20-Poly1305 operation.
- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L473) — This function feeds additional data to be authenticated into an ongoing ChaCha20-Poly1305 operation.
- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L682) — This function performs a GCM authenticated decryption of a buffer.
- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L683) — This function performs GCM encryption or decryption of a buffer.
- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L684) — This function finishes the GCM operation and generates the authentication tag.
- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L685) — This function clears a GCM context and the underlying cipher sub-context.
- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L686) — This function initializes the specified GCM context, to make references valid, and prepares the context for mbedtls_gcm_setkey() or mbedtls_gcm_free().
- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L687) — The GCM checkup routine.
- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L688) — This function associates a GCM context with a cipher algorithm and a key.
- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L689) — This function starts a GCM encryption or decryption operation.
- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L690) — This function feeds an input buffer into an ongoing GCM encryption or decryption operation.
- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L691) — This function feeds an input buffer as associated data (authenticated but not encrypted data) in a GCM encryption or decryption operation.
- [`crypto\psa_aead_abort`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1336) — Abort an AEAD operation.
- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1337) — Process an authenticated decryption operation.
- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1338) — Set the key for a multipart authenticated decryption operation.
- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1339) — Process an authenticated encryption operation.
- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1340) — Set the key for a multipart authenticated encryption operation.
- [`crypto\psa_aead_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1341) — Finish encrypting a message in an AEAD operation.
- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1342) — Generate a random nonce for an authenticated encryption operation.
- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1343)
- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1344) — Declare the lengths of the message and additional data for AEAD.
- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1345) — Set the nonce for an authenticated encryption or decryption operation.
- [`crypto\psa_aead_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1346)
- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1347) — Pass additional data to an active AEAD operation.
- [`crypto\psa_aead_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1348) — Finish authenticating and decrypting a message in an AEAD operation.

<a id="example-capi_4ef88f9e4de8749e"></a>
### Example: `crypto\crypto_aead_aegis128l_abytes`

Query the authentication-tag length of the pinned AEGIS-128L API.

```lmx
Examples:
    usage:
        return: size_t
        run:
            return: C99Direct_capi_4ef88f9e4de8749e\invoke()
```

The example check expects: `32`.

[Example and result check](../../docs/core_catalog/bindings/base_libsodium.help.lmx)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
