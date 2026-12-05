# Проверка подлинности сообщений

Проверка подлинности сообщений — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

MAC — проверяемый код подлинности сообщения, вычисленный с секретным ключом. Одна сторона получает код, другая проверяет его для тех же данных. Для большого сообщения используют последовательность init, update и final; verify выполняет проверку готового кода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-mac"></a>
## Проверка подлинности сообщений

### Общий MAC-контекст

Контекст удерживает алгоритм и ключ между последовательными частями сообщения.

- `crypto\crypto_auth`
- `crypto\crypto_auth_bytes`
- `crypto\crypto_auth_keybytes`
- `crypto\crypto_auth_keygen`
- `crypto\crypto_auth_primitive`
- `crypto\crypto_auth_verify`
- `crypto\mbedtls_aes_cmac_prf_128` — Вычислить псевдослучайную функцию AES-CMAC-PRF-128 по RFC 4615 для протокола обмена ключами IKE.
- `crypto\mbedtls_cipher_auth_decrypt_ext` — Выполнить шифрование или расшифрование с проверкой подлинности (AEAD/NIST_KW).
- `crypto\mbedtls_cipher_auth_encrypt_ext` — Выполнить шифрование или расшифрование с проверкой подлинности (AEAD/NIST_KW).
- `crypto\mbedtls_cipher_cmac` — Полностью вычислить CMAC входного буфера с заданным ключом.
- `crypto\mbedtls_cipher_cmac_finish` — Завершить вычисление CMAC и записать результат в выходной буфер.
- `crypto\mbedtls_cipher_cmac_reset` — Начать новое вычисление CMAC с ключом предыдущей операции.
- `crypto\mbedtls_cipher_cmac_starts` — Задать ключ CMAC и подготовить новое вычисление для проверки подлинности входных данных.
- `crypto\mbedtls_cipher_cmac_update` — Передать буфер в текущее вычисление CMAC.
- `crypto\mbedtls_cmac_self_test` — Выполнить самопроверку CMAC.
- `crypto\psa_mac_abort` — Прервать операцию MAC.
- `crypto\psa_mac_compute` — Вычислить код аутентификации сообщения MAC.
- `crypto\psa_mac_operation_init`
- `crypto\psa_mac_update` — Добавить фрагмент сообщения к последовательному вычислению MAC.
- `crypto\psa_mac_verify` — Вычислить MAC сообщения и сравнить с эталонным значением.
- `crypto\psa_mac_verify_finish` — Завершить вычисление MAC и сравнить с ожидаемым значением.
- `crypto\psa_mac_verify_setup` — Подготовить поэтапную проверку MAC.

### HMAC

HMAC связывает ключ с выбранной хеш-функцией и поддерживает однократное или потоковое вычисление.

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
- `crypto\mbedtls_hmac_drbg_free` — Вернуть HMAC_DRBG в состояние сразу после начального вызова `mbedtls_hmac_drbg_init()`.
- `crypto\mbedtls_hmac_drbg_init`
- `crypto\mbedtls_hmac_drbg_random`
- `crypto\mbedtls_hmac_drbg_random_with_add` — Обновить HMAC_DRBG дополнительными данными и сгенерировать случайные данные.
- `crypto\mbedtls_hmac_drbg_reseed` — Повторно заполнить HMAC_DRBG данными из источника энтропии.
- `crypto\mbedtls_hmac_drbg_seed`
- `crypto\mbedtls_hmac_drbg_seed_buf`
- `crypto\mbedtls_hmac_drbg_self_test` — Выполнить самопроверку HMAC_DRBG.
- `crypto\mbedtls_hmac_drbg_set_entropy_len` — Задать объём энтропии при каждом начальном или повторном заполнении генератора.
- `crypto\mbedtls_hmac_drbg_set_prediction_resistance` — Включить или выключить защиту от предсказания значений генератора.
- `crypto\mbedtls_hmac_drbg_set_reseed_interval` — Задать интервал повторного заполнения генератора энтропией.
- `crypto\mbedtls_hmac_drbg_update` — Обновить состояние контекста HMAC_DRBG.
- `crypto\mbedtls_hmac_drbg_update_seed_file` — Прочитать и обновить файл начального значения генератора.
- `crypto\mbedtls_hmac_drbg_write_seed_file` — Записать файл начального значения генератора.
- `crypto\mbedtls_md_hmac` — Полностью вычислить HMAC входного буфера с заданным ключом.
- `crypto\mbedtls_md_hmac_finish` — Завершить вычисление HMAC и записать результат в выходной буфер.
- `crypto\mbedtls_md_hmac_reset` — Подготовить вычисление HMAC нового сообщения с ключом предыдущей операции.
- `crypto\mbedtls_md_hmac_starts` — Задать ключ HMAC и подготовить проверку подлинности нового сообщения.
- `crypto\mbedtls_md_hmac_update` — Передать буфер в текущее вычисление HMAC.
- `crypto\mbedtls_oid_get_md_hmac` — Получить `md_type` по OID алгоритма HMAC.

### Poly1305 и одноразовые коды

Создание кода и его проверка используют ключ и точную последовательность байтов сообщения.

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
- `crypto\mbedtls_poly1305_finish` — Вычислить код подлинности сообщения (MAC) Poly1305.
- `crypto\mbedtls_poly1305_free` — Освободить и очистить заданный контекст Poly1305.
- `crypto\mbedtls_poly1305_init` — Инициализировать заданный контекст Poly1305.
- `crypto\mbedtls_poly1305_mac` — Вычислить MAC Poly1305 входного буфера с заданным ключом.
- `crypto\mbedtls_poly1305_self_test` — Выполнить самопроверку Poly1305.
- `crypto\mbedtls_poly1305_starts` — Задать одноразовый ключ проверки подлинности.
- `crypto\mbedtls_poly1305_update` — Передать входной буфер в текущее вычисление Poly1305.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
