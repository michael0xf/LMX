# Аутентифицированное шифрование

Аутентифицированное шифрование — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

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

### GCM и CCM

Состояние связывает ключ, nonce и дополнительные данные с шифруемым сообщением.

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
- `crypto\mbedtls_ccm_auth_decrypt` — Расшифровать буфер алгоритмом CCM с проверкой подлинности.
- `crypto\mbedtls_ccm_encrypt_and_tag` — Зашифровать буфер алгоритмом CCM.
- `crypto\mbedtls_ccm_finish` — Завершить операцию CCM и получить тег подлинности.
- `crypto\mbedtls_ccm_free` — Освободить и очистить контекст CCM и вложенный контекст шифра.
- `crypto\mbedtls_ccm_init` — Инициализировать контекст CCM для последующего вызова `mbedtls_ccm_setkey()` или `mbedtls_ccm_free()`.
- `crypto\mbedtls_ccm_self_test` — Выполнить самопроверку CCM.
- `crypto\mbedtls_ccm_set_lengths` — Задать длины сообщения и дополнительных данных для шифрования или расшифрования CCM.
- `crypto\mbedtls_ccm_setkey` — Инициализировать контекст CCM в `ctx` и задать ключ шифрования.
- `crypto\mbedtls_ccm_star_auth_decrypt` — Расшифровать буфер алгоритмом CCM* с проверкой подлинности.
- `crypto\mbedtls_ccm_star_encrypt_and_tag` — Зашифровать буфер алгоритмом CCM*.
- `crypto\mbedtls_ccm_starts` — Начать шифрование или расшифрование CCM.
- `crypto\mbedtls_ccm_update` — Передать буфер в текущую операцию шифрования или расшифрования CCM.
- `crypto\mbedtls_ccm_update_ad` — Передать буфер как связанные данные CCM: они проверяются на подлинность, но не шифруются.
- `crypto\mbedtls_gcm_auth_decrypt` — Расшифровать буфер алгоритмом GCM с проверкой подлинности.
- `crypto\mbedtls_gcm_crypt_and_tag` — Зашифровать или расшифровать буфер алгоритмом GCM.
- `crypto\mbedtls_gcm_finish` — Завершить операцию GCM и получить тег подлинности.
- `crypto\mbedtls_gcm_free` — Очистить контекст GCM и вложенный контекст шифра.
- `crypto\mbedtls_gcm_init` — Инициализировать контекст GCM для последующего вызова `mbedtls_gcm_setkey()` или `mbedtls_gcm_free()`.
- `crypto\mbedtls_gcm_self_test` — Выполнить самопроверку GCM.
- `crypto\mbedtls_gcm_setkey` — Связать контекст GCM с алгоритмом шифрования и ключом.
- `crypto\mbedtls_gcm_starts` — Начать шифрование или расшифрование GCM.
- `crypto\mbedtls_gcm_update` — Передать буфер в текущую операцию шифрования или расшифрования GCM.
- `crypto\mbedtls_gcm_update_ad` — Передать буфер как связанные данные GCM: они проверяются на подлинность, но не шифруются.

### ChaCha20-Poly1305 и XChaCha20-Poly1305

Шифрование и проверка tag используют один выбранный вариант и его формат nonce.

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
- `crypto\mbedtls_chachapoly_auth_decrypt` — Полностью расшифровать данные ChaCha20-Poly1305 с проверкой подлинности, используя ранее заданный ключ.
- `crypto\mbedtls_chachapoly_encrypt_and_tag` — Полностью зашифровать данные ChaCha20-Poly1305 с проверкой подлинности, используя ранее заданный ключ.
- `crypto\mbedtls_chachapoly_finish` — Завершить операцию ChaCha20-Poly1305 и получить MAC — тег подлинности.
- `crypto\mbedtls_chachapoly_free` — Освободить и очистить заданный контекст ChaCha20-Poly1305.
- `crypto\mbedtls_chachapoly_init` — Инициализировать заданный контекст ChaCha20-Poly1305.
- `crypto\mbedtls_chachapoly_self_test` — Выполнить самопроверку ChaCha20-Poly1305.
- `crypto\mbedtls_chachapoly_setkey` — Задать ключ симметричного шифрования ChaCha20-Poly1305.
- `crypto\mbedtls_chachapoly_starts` — Начать шифрование или расшифрование ChaCha20-Poly1305.
- `crypto\mbedtls_chachapoly_update` — Передать данные для шифрования или расшифрования в текущую операцию ChaCha20-Poly1305.
- `crypto\mbedtls_chachapoly_update_aad` — Добавить данные для проверки подлинности в текущую операцию ChaCha20-Poly1305.

### Общий AEAD-контекст

Настройте ключ, nonce и длины; затем передавайте дополнительные данные и сообщение и завершайте проверкой tag.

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
- `crypto\psa_aead_abort` — Прервать операцию AEAD.
- `crypto\psa_aead_decrypt` — Выполнить расшифрование с проверкой подлинности.
- `crypto\psa_aead_decrypt_setup` — Задать ключ для поэтапного расшифрования с проверкой подлинности.
- `crypto\psa_aead_encrypt` — Выполнить шифрование с проверкой подлинности.
- `crypto\psa_aead_encrypt_setup` — Задать ключ для поэтапного шифрования с проверкой подлинности.
- `crypto\psa_aead_finish` — Завершить шифрование сообщения AEAD.
- `crypto\psa_aead_generate_nonce` — Сгенерировать случайный nonce для шифрования с аутентификацией.
- `crypto\psa_aead_operation_init`
- `crypto\psa_aead_set_lengths` — Задать длины сообщения и дополнительных данных AEAD.
- `crypto\psa_aead_set_nonce` — Задать nonce для шифрования или расшифрования с проверкой подлинности.
- `crypto\psa_aead_update`
- `crypto\psa_aead_update_ad` — Передать дополнительные данные активной операции AEAD.
- `crypto\psa_aead_verify` — Завершить проверку подлинности и расшифрование сообщения AEAD.

### Поток защищённых сообщений

Состояние потока связывает последовательные сообщения; push и pull обрабатывают отправку и приём.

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

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
