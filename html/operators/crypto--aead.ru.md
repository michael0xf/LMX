# Аутентифицированное шифрование

Аутентифицированное шифрование — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

AEAD одновременно шифрует сообщение и проверяет его подлинность. Дополнительные данные участвуют в проверке, но сохраняются открытыми. Вариант detached хранит tag отдельно от ciphertext; остальные соответствующие варианты помещают его вместе с зашифрованным сообщением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-aead"></a>
## Аутентифицированное шифрование

### AEGIS-128L

Семейство объединяет encrypt/decrypt, detached-формы и запросы размеров ключа, nonce и tag.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `npub`, `nsec` | Ключ `k` и nonce `npub` имеют по 16 байт; `nsec` передаётся как NULL. Для нового сообщения nonce при том же ключе должен быть новым. |
| `m`, `mlen`, `c`, `clen` | Encrypt читает `m` и записывает `c`; decrypt читает `c` и записывает `m`. Длины задаются в байтах. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются и передаются при decrypt без изменения. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | `mac` — 32 байта. Combined-форма добавляет их к шифротексту, detached записывает отдельно в `mac`. Выходные указатели сообщают записанные длины. |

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
#### Пример: `crypto\crypto_aead_aegis128l_abytes`

Чтение длины тега аутентификации AEGIS-128L.

**Проверяемые значения**

| Входы | Результат |
| --- | --- |
| Без аргументов | `32` |

```lmx
Examples:
    usage:
        return: size_t
        run:
            return: C99Direct_capi_4ef88f9e4de8749e\invoke()
```

В проверке примера ожидается: `32`.

[Пример на LMX](../../docs/core_catalog/bindings/base_libsodium.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/base_libsodium.help.lmx#L56)


### AEGIS-256

Функции семейства используют согласованные размеры ключа, nonce и tag выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `npub`, `nsec` | Ключ `k` и nonce `npub` имеют по 32 байт; `nsec` передаётся как NULL. Для нового сообщения nonce при том же ключе должен быть новым. |
| `m`, `mlen`, `c`, `clen` | Encrypt читает `m` и записывает `c`; decrypt читает `c` и записывает `m`. Длины задаются в байтах. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются и передаются при decrypt без изменения. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | `mac` — 32 байта. Combined-форма добавляет их к шифротексту, detached записывает отдельно в `mac`. Выходные указатели сообщают записанные длины. |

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

### GCM и CCM

Состояние связывает ключ, nonce и дополнительные данные с шифруемым сообщением.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `ctx_`, `cipher`, `key`, `keybits`, `k` | Context хранит ключ и состояние GCM/CCM; `keybits` измеряется в битах. Libsodium AES256-GCM получает 32-байтовый ключ `k`. |
| `iv`, `iv_len`, `npub`, `nsec` | `iv`/nonce передаётся с длиной; AES256-GCM libsodium использует `npub`[12] и `nsec` = NULL. CCM принимает nonce длиной 7…13 байтов. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length` | Libsodium различает plaintext `m` и ciphertext `c`; Mbed TLS всегда читает `input` и пишет `output` в направлении, выбранном `mode`. Длины — байты. |
| `ad`, `adlen`, `ad_len`, `add`, `add_len`, `total_ad_len`, `plaintext_len` | Подлинность дополнительных данных проверяется вместе с сообщением. Пошаговый CCM получает полные длины дополнительных данных и сообщения до обработки их частей. |
| `tag`, `tag_len`, `mac` | `tag`/`mac` передаётся отдельно в detached-форме. GCM принимает `tag` длиной 4…16 байтов; CCM — 4, 6, 8, 10, 12, 14 или 16. |
| `output_size`, `output_length`, `output_len`, `mlen_p`, `clen_p`, `maclen_p` | Ёмкость назначения ограничивает запись; выходные указатели принимают фактические длины. При пошаговом decrypt проверку `tag` завершают до использования plaintext. |
| `input_len`, `input_length` | Число входных байтов очередного вызова CCM/GCM update. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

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
- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10503) — Расшифровать буфер алгоритмом CCM с проверкой подлинности.
- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10524) — Зашифровать буфер алгоритмом CCM.
- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10545) — Завершить операцию CCM и получить тег подлинности.
- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10559) — Освободить и очистить контекст CCM и вложенный контекст шифра.
- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10571) — Инициализировать контекст CCM для последующего вызова `mbedtls_ccm_setkey()` или `mbedtls_ccm_free()`.
- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9162) — Выполнить самопроверку CCM.
- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10583) — Задать длины сообщения и дополнительных данных для шифрования или расшифрования CCM.
- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10598) — Инициализировать контекст CCM в `ctx` и задать ключ шифрования.
- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10613) — Расшифровать буфер алгоритмом CCM* с проверкой подлинности.
- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10634) — Зашифровать буфер алгоритмом CCM*.
- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10655) — Начать шифрование или расшифрование CCM.
- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10670) — Передать буфер в текущую операцию шифрования или расшифрования CCM.
- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10687) — Передать буфер как связанные данные CCM: они проверяются на подлинность, но не шифруются.
- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13613) — Расшифровать буфер алгоритмом GCM с проверкой подлинности.
- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13634) — Зашифровать или расшифровать буфер алгоритмом GCM.
- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13656) — Завершить операцию GCM и получить тег подлинности.
- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13673) — Очистить контекст GCM и вложенный контекст шифра.
- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13685) — Инициализировать контекст GCM для последующего вызова `mbedtls_gcm_setkey()` или `mbedtls_gcm_free()`.
- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9262) — Выполнить самопроверку GCM.
- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13697) — Связать контекст GCM с алгоритмом шифрования и ключом.
- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13712) — Начать шифрование или расшифрование GCM.
- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13727) — Передать буфер в текущую операцию шифрования или расшифрования GCM.
- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13744) — Передать буфер как связанные данные GCM: они проверяются на подлинность, но не шифруются.

### ChaCha20-Poly1305 и XChaCha20-Poly1305

Шифрование и проверка tag используют один выбранный вариант и его формат nonce.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `key`, `npub`, `n`, `nonce`, `nsec` | Ключ — 32 байта. `nonce`: ChaCha20-Poly1305 — 8, IETF — 12, XChaCha20 — 24 байта; Mbed TLS использует 12. В libsodium `nsec` = NULL. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length`, `len` | Encrypt преобразует plaintext `m` в `c`; decrypt — обратно. Mbed TLS читает `input` и пишет `output` по `mode`. Все длины — байты. |
| `ad`, `adlen`, `aad`, `aad_len` | Подлинность дополнительных данных проверяется вместе с сообщением; при decrypt нужны те же байты. |
| `mac`, `tag`, `maclen_p`, `mlen_p`, `clen_p` | `tag`/`mac` — 16 байтов. Combined хранит его вместе с ciphertext, detached передаёт отдельно; указатели длины принимают размеры результата. |
| `ctx`, `mode` | Mbed TLS context проходит setkey → starts → update_aad → update → finish. При decrypt результат используют после проверки `tag`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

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
- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10784) — Полностью расшифровать данные ChaCha20-Poly1305 с проверкой подлинности, используя ранее заданный ключ.
- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10803) — Полностью зашифровать данные ChaCha20-Poly1305 с проверкой подлинности, используя ранее заданный ключ.
- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10822) — Завершить операцию ChaCha20-Poly1305 и получить MAC — тег подлинности.
- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10835) — Освободить и очистить заданный контекст ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10847) — Инициализировать заданный контекст ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9178) — Выполнить самопроверку ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10859) — Задать ключ симметричного шифрования ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10872) — Начать шифрование или расшифрование ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10886) — Передать данные для шифрования или расшифрования в текущую операцию ChaCha20-Poly1305.
- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10901) — Добавить данные для проверки подлинности в текущую операцию ChaCha20-Poly1305.

### Общий AEAD-контекст

Настройте ключ, nonce и длины; затем передавайте дополнительные данные и сообщение и завершайте проверкой tag.

| Аргументы | Назначение и применение |
| --- | --- |
| Monocypher: `ctx`, `key`, `nonce` | `key` — 32 байта; init_djb/init_ietf/init_x получает `nonce` 8/12/24 байта. Lock/unlock использует 24-байтовый `nonce`; `ctx` сохраняет состояние между write/read. |
| `plain_text`, `cipher_text`, `text_size`, `mac` | Lock/write читает `plaintext`, записывает столько же `ciphertext`-байтов и `mac`[16]; unlock/read проверяет `mac` и восстанавливает `plaintext`. |
| `ad`, `ad_size`, `additional_data`, `additional_data_length` | Дополнительные данные проверяются на подлинность без шифрования; их длина измеряется в байтах. |
| PSA: `operation`, `alg`, `key`, `nonce`, `nonce_length` | `operation` хранит пошаговый AEAD; `alg` выбирает схему, `key` — PSA ID ключа. `nonce` передаётся с длиной в байтах. |
| `plaintext`, `ciphertext`, `input`, `output`, `plaintext_size`, `ciphertext_size`, `output_size` | PSA encrypt/decrypt получает данные и ёмкость назначения; update читает `input` и пишет `output`. Длины отдельно сообщают прочитанный или записанный объём. |
| `tag`, `tag_size`, `tag_length`, `m`, `mlen`, `c`, `clen`, `n`, `k` | PSA finish/verify передаёт `tag` отдельно. Libsodium secretbox использует `plaintext` `m`, `ciphertext` `c`, `nonce` `n` и `key` `k`; размеры определяются его size-функциями. |
| `ad_length`, `plaintext_length`, `ciphertext_length`, `input_length`, `output_length`, `nonce_size` | `set_lengths` получает полные длины дополнительных данных и сообщения. `input_length` — длина очередной порции; выходные указатели `*_length` получают фактически записанное число байтов. При однопроходном вызове длина входа передаётся значением, длина выхода — указателем. `nonce_size` — ёмкость буфера генерируемого nonce. |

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
- [`crypto\psa_aead_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21477) — Прервать операцию AEAD.
- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21489) — Выполнить расшифрование с проверкой подлинности.
- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21511) — Задать ключ для поэтапного расшифрования с проверкой подлинности.
- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21525) — Выполнить шифрование с проверкой подлинности.
- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21547) — Задать ключ для поэтапного шифрования с проверкой подлинности.
- [`crypto\psa_aead_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21561) — Завершить шифрование сообщения AEAD.
- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21579) — Сгенерировать случайный nonce для шифрования с аутентификацией.
- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21594)
- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21605) — Задать длины сообщения и дополнительных данных AEAD.
- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21619) — Задать nonce для шифрования или расшифрования с проверкой подлинности.
- [`crypto\psa_aead_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21633)
- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21650) — Передать дополнительные данные активной операции AEAD.
- [`crypto\psa_aead_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21664) — Завершить проверку подлинности и расшифрование сообщения AEAD.

### Поток защищённых сообщений

Состояние потока связывает последовательные сообщения; push и pull обрабатывают отправку и приём.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `k`, `header` | Key — 32 байта. `init_push` создаёт `state` и `header`[24]; получатель передаёт этот `header` в init_pull с тем же ключом. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push читает сообщение и добавляет 17 байтов к ciphertext; pull восстанавливает plaintext. Длины — байты, указатели *_p получают записанный размер. |
| `ad`, `adlen` | Дополнительные аутентифицируемые данные аутентифицируются для отдельного сообщения; pull получает те же байты. |
| `tag`, `tag_p` | Это тег типа сообщения: MESSAGE, PUSH, REKEY или FINAL. Push получает `tag`, pull записывает его в `tag_p`; MAC обрабатывается внутри ciphertext. |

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

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
