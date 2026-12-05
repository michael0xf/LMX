# Аутентифицированное шифрование

Аутентифицированное шифрование — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-aead"></a>
## Аутентифицированное шифрование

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
- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L444) — Расшифровать буфер алгоритмом CCM с проверкой подлинности.
- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L445) — Зашифровать буфер алгоритмом CCM.
- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L446) — Завершить операцию CCM и получить тег подлинности.
- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L447) — Освободить и очистить контекст CCM и вложенный контекст шифра.
- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L448) — Инициализировать контекст CCM для последующего вызова `mbedtls_ccm_setkey()` или `mbedtls_ccm_free()`.
- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L449) — Выполнить самопроверку CCM.
- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L450) — Задать длины сообщения и дополнительных данных для шифрования или расшифрования CCM.
- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L451) — Инициализировать контекст CCM в `ctx` и задать ключ шифрования.
- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L452) — Расшифровать буфер алгоритмом CCM* с проверкой подлинности.
- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L453) — Зашифровать буфер алгоритмом CCM*.
- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L454) — Начать шифрование или расшифрование CCM.
- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L455) — Передать буфер в текущую операцию шифрования или расшифрования CCM.
- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L456) — Передать буфер как связанные данные CCM: они проверяются на подлинность, но не шифруются.
- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L464) — Полностью расшифровать данные ChaCha20-Poly1305 с проверкой подлинности, используя ранее заданный ключ.
- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L465) — Полностью зашифровать данные ChaCha20-Poly1305 с проверкой подлинности, используя ранее заданный ключ.
- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L466) — Завершить операцию ChaCha20-Poly1305 и получить MAC — тег подлинности.
- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L467) — Освободить и очистить заданный контекст ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L468) — Инициализировать заданный контекст ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L469) — Выполнить самопроверку ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L470) — Задать ключ симметричного шифрования ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L471) — Начать шифрование или расшифрование ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L472) — Передать данные для шифрования или расшифрования в текущую операцию ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L473) — Добавить данные для проверки подлинности в текущую операцию ChaCha20-Poly1305.
- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L682) — Расшифровать буфер алгоритмом GCM с проверкой подлинности.
- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L683) — Зашифровать или расшифровать буфер алгоритмом GCM.
- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L684) — Завершить операцию GCM и получить тег подлинности.
- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L685) — Очистить контекст GCM и вложенный контекст шифра.
- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L686) — Инициализировать контекст GCM для последующего вызова `mbedtls_gcm_setkey()` или `mbedtls_gcm_free()`.
- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L687) — Выполнить самопроверку GCM.
- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L688) — Связать контекст GCM с алгоритмом шифрования и ключом.
- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L689) — Начать шифрование или расшифрование GCM.
- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L690) — Передать буфер в текущую операцию шифрования или расшифрования GCM.
- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L691) — Передать буфер как связанные данные GCM: они проверяются на подлинность, но не шифруются.
- [`crypto\psa_aead_abort`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1336) — Прервать операцию AEAD.
- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1337) — Выполнить расшифрование с проверкой подлинности.
- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1338) — Задать ключ для поэтапного расшифрования с проверкой подлинности.
- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1339) — Выполнить шифрование с проверкой подлинности.
- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1340) — Задать ключ для поэтапного шифрования с проверкой подлинности.
- [`crypto\psa_aead_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1341) — Завершить шифрование сообщения AEAD.
- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1342) — Сгенерировать случайный nonce для шифрования с аутентификацией.
- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1343)
- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1344) — Задать длины сообщения и дополнительных данных AEAD.
- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1345) — Задать nonce для шифрования или расшифрования с проверкой подлинности.
- [`crypto\psa_aead_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1346)
- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1347) — Передать дополнительные данные активной операции AEAD.
- [`crypto\psa_aead_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1348) — Завершить проверку подлинности и расшифрование сообщения AEAD.

<a id="example-capi_4ef88f9e4de8749e"></a>
### Пример: `crypto\crypto_aead_aegis128l_abytes`

Чтение длины тега аутентификации AEGIS-128L.

```lmx
Examples:
    usage:
        return: size_t
        run:
            return: C99Direct_capi_4ef88f9e4de8749e\invoke()
```

В проверке примера ожидается: `32`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_libsodium.help.lmx)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
