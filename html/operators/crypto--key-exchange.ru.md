# Согласование ключей

Согласование ключей — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-key-exchange"></a>
## Согласование ключей

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L208)
- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L209)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L210)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L211)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L212)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L213)
- [`crypto\crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L214)
- [`crypto\crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L215)
- [`crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L216)
- [`crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L217)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L218)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L219)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L220)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L221)
- [`crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L222)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/catalog/base_libsodium.lmx#L223)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L224)
- [`crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L225)
- [`crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L226)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L227)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L228)
- [`crypto\crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/catalog/base_libsodium.lmx#L229)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L230)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L231)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L232)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L233)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L234)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L235)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L236)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L237)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L238)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L239)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L240)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L241)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L242)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L243)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L244)
- [`crypto\crypto_kx_client_session_keys`](../../docs/core_catalog/catalog/base_libsodium.lmx#L477)
- [`crypto\crypto_kx_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L478)
- [`crypto\crypto_kx_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L479)
- [`crypto\crypto_kx_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L480)
- [`crypto\crypto_kx_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L481)
- [`crypto\crypto_kx_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L482)
- [`crypto\crypto_kx_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L483)
- [`crypto\crypto_kx_server_session_keys`](../../docs/core_catalog/catalog/base_libsodium.lmx#L484)
- [`crypto\crypto_kx_sessionkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L485)
- [`crypto\crypto_scalarmult`](../../docs/core_catalog/catalog/base_libsodium.lmx#L595)
- [`crypto\crypto_scalarmult_base`](../../docs/core_catalog/catalog/base_libsodium.lmx#L596)
- [`crypto\crypto_scalarmult_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L597)
- [`crypto\crypto_scalarmult_curve25519`](../../docs/core_catalog/catalog/base_libsodium.lmx#L598)
- [`crypto\crypto_scalarmult_curve25519_base`](../../docs/core_catalog/catalog/base_libsodium.lmx#L599)
- [`crypto\crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L600)
- [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L601)
- [`crypto\crypto_scalarmult_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L608)
- [`crypto\crypto_scalarmult_ristretto255`](../../docs/core_catalog/catalog/base_libsodium.lmx#L609)
- [`crypto\crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/catalog/base_libsodium.lmx#L610)
- [`crypto\crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L611)
- [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L612)
- [`crypto\crypto_scalarmult_scalarbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L613)
- [`crypto\crypto_x25519`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L99)
- [`crypto\crypto_x25519_dirty_fast`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L100)
- [`crypto\crypto_x25519_dirty_small`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L101)
- [`crypto\crypto_x25519_inverse`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L102)
- [`crypto\crypto_x25519_public_key`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L103)
- [`crypto\mbedtls_dhm_calc_secret`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L552)
- [`crypto\mbedtls_dhm_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L553) — Освободить и очистить компоненты контекста DHM.
- [`crypto\mbedtls_dhm_get_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L554) — Получить размер простого модуля в битах.
- [`crypto\mbedtls_dhm_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L555) — Получить размер простого модуля в байтах.
- [`crypto\mbedtls_dhm_get_value`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L556) — Скопировать параметр ключа DHM.
- [`crypto\mbedtls_dhm_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L557) — Инициализировать контекст DHM.
- [`crypto\mbedtls_dhm_make_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L558) — Создать пару ключей DHM и экспортировать открытую часть с параметрами DHM в формате сообщения TLS `ServerKeyExchange`.
- [`crypto\mbedtls_dhm_make_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L559)
- [`crypto\mbedtls_dhm_parse_dhm`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L560) — Разобрать параметры DHM в формате PEM или DER.
- [`crypto\mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L561) — Загрузить и разобрать параметры DHM из файла.
- [`crypto\mbedtls_dhm_read_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L562) — Разобрать параметры DHM в сообщении TLS `ServerKeyExchange`: модуль, генератор и открытый ключ.
- [`crypto\mbedtls_dhm_read_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L563)
- [`crypto\mbedtls_dhm_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L564) — Выполнить самопроверку DHM.
- [`crypto\mbedtls_dhm_set_group`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L565) — Задать простой модуль и генератор.
- [`crypto\mbedtls_ecdh_calc_secret`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L568)
- [`crypto\mbedtls_ecdh_can_do`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L569) — Проверить пригодность группы для ECDH.
- [`crypto\mbedtls_ecdh_compute_shared`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L570) — Вычислить общий секрет.
- [`crypto\mbedtls_ecdh_enable_restart`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L571) — Включить для контекста возможность приостановить и возобновить вычисления EC; по умолчанию она выключена.
- [`crypto\mbedtls_ecdh_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L572) — Освободить контекст.
- [`crypto\mbedtls_ecdh_gen_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L573)
- [`crypto\mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L574) — Получить группу ECP для заданного контекста.
- [`crypto\mbedtls_ecdh_get_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L575) — Подготовить контекст ECDH на основе ключа EC.
- [`crypto\mbedtls_ecdh_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L576) — Инициализировать контекст ECDH.
- [`crypto\mbedtls_ecdh_make_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L577) — Создать пару ключей EC и экспортировать её в формате сообщения TLS `ServerKeyExchange`.
- [`crypto\mbedtls_ecdh_make_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L578) — Создать открытый ключ и экспортировать его как содержимое TLS `ClientKeyExchange`.
- [`crypto\mbedtls_ecdh_read_params`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L579) — Разобрать параметры ECDHE в сообщении TLS `ServerKeyExchange`.
- [`crypto\mbedtls_ecdh_read_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L580) — Разобрать и обработать содержимое ECDHE сообщения TLS `ClientKeyExchange`.
- [`crypto\mbedtls_ecdh_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L581) — Подготовить контекст ECDH по заданным сведениям.
- [`crypto\psa_raw_key_agreement`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1486)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
