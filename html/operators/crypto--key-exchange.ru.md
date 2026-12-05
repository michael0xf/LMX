# Согласование ключей

Согласование ключей — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Согласование ключей получает общий секрет из своей закрытой и чужой открытой части. Функции box используют ключи сторон для защищённого обмена сообщениями; варианты beforenm/afternm позволяют отдельно подготовить и повторно использовать общее состояние.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-key-exchange"></a>
## Согласование ключей

### Защищённые сообщения между сторонами

Ключи сторон и nonce задают контекст сообщения; open проверяет и расшифровывает полученный результат.

- `crypto\crypto_box_curve25519xchacha20poly1305_beforenm`
- `crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_detached`
- `crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_easy`
- `crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_keypair`
- `crypto\crypto_box_curve25519xchacha20poly1305_macbytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`
- `crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_detached`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_easy`
- `crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`
- `crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_seal`
- `crypto\crypto_box_curve25519xchacha20poly1305_seal_open`
- `crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`
- `crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`
- `crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305`
- `crypto\crypto_box_curve25519xsalsa20poly1305_afternm`
- `crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`
- `crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_keypair`
- `crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`
- `crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_open`
- `crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`
- `crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`
- `crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`
- `crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`

### Ключи направлений сеанса

Клиентская и серверная формы получают отдельные ключи для приёма и передачи.

- `crypto\crypto_kx_client_session_keys`
- `crypto\crypto_kx_keypair`
- `crypto\crypto_kx_primitive`
- `crypto\crypto_kx_publickeybytes`
- `crypto\crypto_kx_secretkeybytes`
- `crypto\crypto_kx_seed_keypair`
- `crypto\crypto_kx_seedbytes`
- `crypto\crypto_kx_server_session_keys`
- `crypto\crypto_kx_sessionkeybytes`

### Получение общего секрета

Вычисление использует свою закрытую и чужую открытую часть; параметры группы выбирают до обмена.

- `crypto\crypto_scalarmult`
- `crypto\crypto_scalarmult_base`
- `crypto\crypto_scalarmult_bytes`
- `crypto\crypto_scalarmult_curve25519`
- `crypto\crypto_scalarmult_curve25519_base`
- `crypto\crypto_scalarmult_curve25519_bytes`
- `crypto\crypto_scalarmult_curve25519_scalarbytes`
- `crypto\crypto_scalarmult_primitive`
- `crypto\crypto_scalarmult_ristretto255`
- `crypto\crypto_scalarmult_ristretto255_base`
- `crypto\crypto_scalarmult_ristretto255_bytes`
- `crypto\crypto_scalarmult_ristretto255_scalarbytes`
- `crypto\crypto_scalarmult_scalarbytes`
- `crypto\crypto_x25519`
- `crypto\crypto_x25519_dirty_fast`
- `crypto\crypto_x25519_dirty_small`
- `crypto\crypto_x25519_inverse`
- `crypto\crypto_x25519_public_key`
- `crypto\mbedtls_dhm_calc_secret`
- `crypto\mbedtls_dhm_free` — Освободить и очистить компоненты контекста DHM.
- `crypto\mbedtls_dhm_get_bitlen` — Получить размер простого модуля в битах.
- `crypto\mbedtls_dhm_get_len` — Получить размер простого модуля в байтах.
- `crypto\mbedtls_dhm_get_value` — Скопировать параметр ключа DHM.
- `crypto\mbedtls_dhm_init` — Инициализировать контекст DHM.
- `crypto\mbedtls_dhm_make_params` — Создать пару ключей DHM и экспортировать открытую часть с параметрами DHM в формате сообщения TLS `ServerKeyExchange`.
- `crypto\mbedtls_dhm_make_public`
- `crypto\mbedtls_dhm_parse_dhm` — Разобрать параметры DHM в формате PEM или DER.
- `crypto\mbedtls_dhm_parse_dhmfile` — Загрузить и разобрать параметры DHM из файла.
- `crypto\mbedtls_dhm_read_params` — Разобрать параметры DHM в сообщении TLS `ServerKeyExchange`: модуль, генератор и открытый ключ.
- `crypto\mbedtls_dhm_read_public`
- `crypto\mbedtls_dhm_self_test` — Выполнить самопроверку DHM.
- `crypto\mbedtls_dhm_set_group` — Задать простой модуль и генератор.
- `crypto\mbedtls_ecdh_calc_secret`
- `crypto\mbedtls_ecdh_can_do` — Проверить пригодность группы для ECDH.
- `crypto\mbedtls_ecdh_compute_shared` — Вычислить общий секрет.
- `crypto\mbedtls_ecdh_enable_restart` — Включить для контекста возможность приостановить и возобновить вычисления EC; по умолчанию она выключена.
- `crypto\mbedtls_ecdh_free` — Освободить контекст.
- `crypto\mbedtls_ecdh_gen_public`
- `crypto\mbedtls_ecdh_get_grp_id` — Получить группу ECP для заданного контекста.
- `crypto\mbedtls_ecdh_get_params` — Подготовить контекст ECDH на основе ключа EC.
- `crypto\mbedtls_ecdh_init` — Инициализировать контекст ECDH.
- `crypto\mbedtls_ecdh_make_params` — Создать пару ключей EC и экспортировать её в формате сообщения TLS `ServerKeyExchange`.
- `crypto\mbedtls_ecdh_make_public` — Создать открытый ключ и экспортировать его как содержимое TLS `ClientKeyExchange`.
- `crypto\mbedtls_ecdh_read_params` — Разобрать параметры ECDHE в сообщении TLS `ServerKeyExchange`.
- `crypto\mbedtls_ecdh_read_public` — Разобрать и обработать содержимое ECDHE сообщения TLS `ClientKeyExchange`.
- `crypto\mbedtls_ecdh_setup` — Подготовить контекст ECDH по заданным сведениям.
- `crypto\psa_raw_key_agreement`

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
