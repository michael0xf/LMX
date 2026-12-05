# Согласование ключей

Согласование ключей — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt получает открытый ключ получателя и секретный ключ отправителя; open — открытый ключ отправителя и свой секретный ключ. Keypair записывает оба ключа; `seed` воспроизводит пару. |
| `m`, `mlen`, `c`, `clen` | `m` — plaintext, `c` — ciphertext; encrypt читает `m` и пишет `c`, open читает `c` и пишет `m`. Длины — байты. |
| `n`, `mac`, `k` | `n` — nonce выбранного box primitive; detached хранит `mac` отдельно. Beforenm записывает общий ключ `k`, afternm читает этот готовый ключ. |

Буферы key/nonce/`mac` имеют размеры своего семейства. Низкоуровневая padded-форма box/open использует нулевой префикс по ZEROBYTES/BOXZEROBYTES; easy и detached получают сообщение без этого префикса.

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6797)
- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3986)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6811)
- [`crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6829)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6846)
- [`crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6863)
- [`crypto\crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6879)
- [`crypto\crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3992)
- [`crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3998)
- [`crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4004)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6892)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6910)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6927)
- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6944)
- [`crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4010)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6960)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6975)
- [`crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4016)
- [`crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4022)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6991)
- [`crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4028)
- [`crypto\crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7005)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7022)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7038)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4034)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4040)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7052)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4046)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4052)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4058)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7065)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7082)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4064)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4070)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7098)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4076)
- [`crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4082)

### Ключи направлений сеанса

Клиентская и серверная формы получают отдельные ключи для приёма и передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk`, `seed` | Keypair записывает открытый ключ и секретный ключ; seed_keypair получает `seed` для воспроизводимой пары. |
| `client_pk`, `client_sk`, `server_pk`, `server_sk` | Client/server session keys получает свою пару и открытый ключ другой стороны. |
| `rx`, `tx` | Выходные ключи приёма и передачи: client `rx` соответствует server `tx`, client `tx` — server `rx`. Размеры ключей возвращают size-функции семейства. |

- [`crypto\crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8867)
- [`crypto\crypto_kx_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8883)
- [`crypto\crypto_kx_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8896)
- [`crypto\crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4724)
- [`crypto\crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4730)
- [`crypto\crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8907)
- [`crypto\crypto_kx_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4736)
- [`crypto\crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8921)
- [`crypto\crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4742)

### Получение общего секрета

Вычисление использует свою закрытую и чужую открытую часть; параметры группы выбирают до обмена.

| Аргументы | Назначение и применение |
| --- | --- |
| `n`, `p`, `q`, `private_key`, `curve_point` | Scalar multiplication читает scalar `n` и point p и записывает q; Monocypher inverse получает `private_key` и `curve_point` и записывает `blind_salt`. |
| `your_secret_key`, `their_public_key`, `raw_shared_secret`, `secret_key`, `public_key`, `pk`, `sk` | X25519 использует 32-байтовые ключи и необработанный общий секрет. `public_key`-функции получают секретный ключ и записывают открытый ключ. |
| `ctx`, `dhm`, `grp`, `grp_id`, `gid`, `side`, `param` | Mbed TLS `dhm`/ECDH context и group определяют параметры обмена; `side` выбирает свою или чужую сторону при импорте ключа. |
| `output`, `output_size`, `olen`, `buf`, `blen`, `input`, `ilen`, `p`, `end` | Serialize/read/write передаёт обменные данные с длиной в байтах; `output`/`olen` принимает вычисленный секрет. ASN.1 parsing продвигает p до `end`. |
| `f_rng`, `p_rng`, `P`, `G`, `d`, `Q`, `z` | `dhm` задаёт modulus P и generator `G`; ECDH — секретный скаляр `d`, точка другой стороны Q и результат `z`. RNG передаётся со своим состоянием. |
| `dest`, `x_size`, `dhmin`, `dhminlen`, `path` | `dest` получает выбранное большое число из DHM. `x_size` задаёт размер создаваемого секретного показателя в байтах. `dhmin`/`dhminlen` — закодированные параметры DHM и их длина; PEM учитывает завершающий NUL. `path` задаёт файл этих параметров. |
| `alg`, `key`, `peer_key`, `peer_key_length`, `output_length` | В PSA `alg` выбирает алгоритм, `peer_key` содержит открытый ключ другой стороны длиной `peer_key_length` байт, `output_length` получает размер секрета. В ECDH `key` — импортируемая пара ключей Mbed TLS. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_scalarmult`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9455)
- [`crypto\crypto_scalarmult_base`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9469)
- [`crypto\crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5186)
- [`crypto\crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9482)
- [`crypto\crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9496)
- [`crypto\crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5192)
- [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5198)
- [`crypto\crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9563)
- [`crypto\crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9574)
- [`crypto\crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9588)
- [`crypto\crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5216)
- [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5222)
- [`crypto\crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5228)
- [`crypto\crypto_x25519`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1316)
- [`crypto\crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1330)
- [`crypto\crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1343)
- [`crypto\crypto_x25519_inverse`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1356)
- [`crypto\crypto_x25519_public_key`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1370)
- [`crypto\mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11907)
- [`crypto\mbedtls_dhm_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11924) — Освободить и очистить компоненты контекста DHM.
- [`crypto\mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11936) — Получить размер простого модуля в битах.
- [`crypto\mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11948) — Получить размер простого модуля в байтах.
- [`crypto\mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11960) — Скопировать параметр ключа DHM.
- [`crypto\mbedtls_dhm_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11974) — Инициализировать контекст DHM.
- [`crypto\mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11986) — Создать пару ключей DHM и экспортировать открытую часть с параметрами DHM в формате сообщения TLS `ServerKeyExchange`.
- [`crypto\mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12003)
- [`crypto\mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12020) — Разобрать параметры DHM в формате PEM или DER.
- [`crypto\mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12034) — Загрузить и разобрать параметры DHM из файла.
- [`crypto\mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12047) — Разобрать параметры DHM в сообщении TLS `ServerKeyExchange`: модуль, генератор и открытый ключ.
- [`crypto\mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12061)
- [`crypto\mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9209) — Выполнить самопроверку DHM.
- [`crypto\mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12075) — Задать простой модуль и генератор.
- [`crypto\mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12115)
- [`crypto\mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12132) — Проверить пригодность группы для ECDH.
- [`crypto\mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12144) — Вычислить общий секрет.
- [`crypto\mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12161) — Включить для контекста возможность приостановить и возобновить вычисления EC; по умолчанию она выключена.
- [`crypto\mbedtls_ecdh_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12173) — Освободить контекст.
- [`crypto\mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12185)
- [`crypto\mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12201) — Получить группу ECP для заданного контекста.
- [`crypto\mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12213) — Подготовить контекст ECDH на основе ключа EC.
- [`crypto\mbedtls_ecdh_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12227) — Инициализировать контекст ECDH.
- [`crypto\mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12239) — Создать пару ключей EC и экспортировать её в формате сообщения TLS `ServerKeyExchange`.
- [`crypto\mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12256) — Создать открытый ключ и экспортировать его как содержимое TLS `ClientKeyExchange`.
- [`crypto\mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12273) — Разобрать параметры ECDHE в сообщении TLS `ServerKeyExchange`.
- [`crypto\mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12287) — Разобрать и обработать содержимое ECDHE сообщения TLS `ClientKeyExchange`.
- [`crypto\mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L12301) — Подготовить контекст ECDH по заданным сведениям.
- [`crypto\psa_raw_key_agreement`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23128)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
