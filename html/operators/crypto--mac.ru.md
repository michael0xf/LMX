# Проверка подлинности сообщений

Проверка подлинности сообщений — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-mac"></a>
## Проверка подлинности сообщений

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
- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L369) — Вычислить псевдослучайную функцию AES-CMAC-PRF-128 по RFC 4615 для протокола обмена ключами IKE.
- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L474) — Выполнить шифрование или расшифрование с проверкой подлинности (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L475) — Выполнить шифрование или расшифрование с проверкой подлинности (AEAD/NIST_KW).
- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L477) — Полностью вычислить CMAC входного буфера с заданным ключом.
- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L478) — Завершить вычисление CMAC и записать результат в выходной буфер.
- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L479) — Начать новое вычисление CMAC с ключом предыдущей операции.
- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L480) — Задать ключ CMAC и подготовить новое вычисление для проверки подлинности входных данных.
- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L481) — Передать буфер в текущее вычисление CMAC.
- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L515) — Выполнить самопроверку CMAC.
- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L696) — Вернуть HMAC_DRBG в состояние сразу после начального вызова `mbedtls_hmac_drbg_init()`.
- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L697)
- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L698)
- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L699) — Обновить HMAC_DRBG дополнительными данными и сгенерировать случайные данные.
- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L700) — Повторно заполнить HMAC_DRBG данными из источника энтропии.
- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L701)
- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L702)
- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L703) — Выполнить самопроверку HMAC_DRBG.
- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L704) — Задать объём энтропии при каждом начальном или повторном заполнении генератора.
- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L705) — Включить или выключить защиту от предсказания значений генератора.
- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L706) — Задать интервал повторного заполнения генератора энтропией.
- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L707) — Обновить состояние контекста HMAC_DRBG.
- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L709) — Прочитать и обновить файл начального значения генератора.
- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L710) — Записать файл начального значения генератора.
- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L751) — Полностью вычислить HMAC входного буфера с заданным ключом.
- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L752) — Завершить вычисление HMAC и записать результат в выходной буфер.
- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L753) — Подготовить вычисление HMAC нового сообщения с ключом предыдущей операции.
- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L754) — Задать ключ HMAC и подготовить проверку подлинности нового сообщения.
- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L755) — Передать буфер в текущее вычисление HMAC.
- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L860) — Получить `md_type` по OID алгоритма HMAC.
- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L951) — Вычислить код подлинности сообщения (MAC) Poly1305.
- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L952) — Освободить и очистить заданный контекст Poly1305.
- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L953) — Инициализировать заданный контекст Poly1305.
- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L954) — Вычислить MAC Poly1305 входного буфера с заданным ключом.
- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L955) — Выполнить самопроверку Poly1305.
- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L956) — Задать одноразовый ключ проверки подлинности.
- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L957) — Передать входной буфер в текущее вычисление Poly1305.
- [`crypto\psa_mac_abort`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1453) — Прервать операцию MAC.
- [`crypto\psa_mac_compute`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1454) — Вычислить код аутентификации сообщения MAC.
- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1455)
- [`crypto\psa_mac_update`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1458) — Добавить фрагмент сообщения к последовательному вычислению MAC.
- [`crypto\psa_mac_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1459) — Вычислить MAC сообщения и сравнить с эталонным значением.
- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1460) — Завершить вычисление MAC и сравнить с ожидаемым значением.
- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1461) — Подготовить поэтапную проверку MAC.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
