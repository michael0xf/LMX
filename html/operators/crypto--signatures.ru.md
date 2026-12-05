# Цифровые подписи

Цифровые подписи — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Подпись создают закрытым ключом, а проверяют открытым. Варианты detached передают подпись отдельно от сообщения. Операции над точками и скалярами вынесены в отдельные семейства: это составляющие криптографических алгоритмов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2027) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L9314) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23176) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-signatures"></a>
## Цифровые подписи

### Точки и скаляры Ed25519

Эти операции выполняют арифметику группы и проверяют представление её элементов.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `q`, `r`, `h` | Add/sub читает кодированные точки `p`/`q` и записывает `r`; from_hash/from_uniform отображает вход `h` в точку. Размеры возвращают байты/hashbytes/uniformbytes. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Scalar-операции используют 32-байтовые скаляры. Reduce читает 64 байта и записывает 32; random создаёт скаляр, complement/invert/negate записывает отдельный результат. |

- [`crypto\crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L4636)
- [`crypto\crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5159)
- [`crypto\crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4422)
- [`crypto\crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L4433)
- [`crypto\crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5161)
- [`crypto\crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L4396)
- [`crypto\crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5163)
- [`crypto\crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L4401)
- [`crypto\crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4916)
- [`crypto\crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L4265)
- [`crypto\crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L4678)
- [`crypto\crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4921)
- [`crypto\crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L4348)
- [`crypto\crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L4619)
- [`crypto\crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L4662)
- [`crypto\crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4926)
- [`crypto\crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5165)
- [`crypto\crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4641)
- [`crypto\crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5167)

### Подписи Ed25519 и EdDSA

Подготовка ключа, подпись и проверка используют согласованный вариант и формат сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `secret_key`, `sk`, `public_key`, `pk`, `seed` | Keypair записывает секретный ключ[64] и открытый ключ[32] из `seed`[32]. Sign получает секретный ключ, check/verify — открытый ключ. |
| `message`, `message_size`, `m`, `mlen`, `message_hash`, `state` | Обычная форма читает байты сообщения; ph-форма Monocypher получает 64-байтовый prehash. Пошаговая libsodium ph-форма хранит hashing в `state`. |
| `signature`, `sig`, `siglen_p`, `sm`, `smlen_p`, `smlen`, `mlen_p` | Detached `signature` имеет 64 байта; signed-`message` форма объединяет подпись и сообщение. Sign пишет результат, open восстанавливает `m` и его длину. |
| `h_ram`, `r`, `a`, `b`, `c`, `reduced`, `expanded`, `point`, `scalar`, `in`, `out` | Низкоуровневые `eddsa` операции работают с точками и скалярами. Reduce преобразует `expanded`[64] в `reduced`[32]; mul_add вычисляет `r` = `a` × `b` + `c` для 32-байтовых скаляров. |
| `x25519`, `eddsa`, `curve25519_pk`, `ed25519_pk`, `curve25519_sk`, `ed25519_sk` | Преобразование получает ключ исходной схемы и записывает представление целевой; public/private варианты имеют разные функции. |

- [`crypto\crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L23185)
- [`crypto\crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L23768)
- [`crypto\crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L23797)
- [`crypto\crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L23809)
- [`crypto\crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L23203)
- [`crypto\crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L23190)
- [`crypto\crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L23785)
- [`crypto\crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L23773)
- [`crypto\crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L23733)
- [`crypto\crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L23756)
- [`crypto\crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L23709)
- [`crypto\crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L23208)
- [`crypto\crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L23820)
- [`crypto\crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L23670)
- [`crypto\crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L2194)
- [`crypto\crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5569)
- [`crypto\crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2175)
- [`crypto\crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L2199)
- [`crypto\crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5571)
- [`crypto\crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2180)
- [`crypto\crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4469)
- [`crypto\crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5573)
- [`crypto\crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L2151)
- [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L4304)
- [`crypto\crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5575)
- [`crypto\crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5577)
- [`crypto\crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4516)
- [`crypto\crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5579)
- [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L4315)
- [`crypto\crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L4474)
- [`crypto\crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L4694)
- [`crypto\crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3132)
- [`crypto\crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L4878)
- [`crypto\crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L4860)
- [`crypto\crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L4756)
- [`crypto\crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5581)
- [`crypto\crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L2930)
- [`crypto\crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L2204)
- [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4479)
- [`crypto\crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L2156)
- [`crypto\crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L4883)
- [`crypto\crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L4865)
- [`crypto\crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L4761)
- [`crypto\crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4484)
- [`crypto\crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5583)
- [`crypto\crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L2161)
- [`crypto\crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3863)
- [`crypto\crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5585)
- [`crypto\crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5587)
- [`crypto\crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4521)
- [`crypto\crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5589)
- [`crypto\crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5591)
- [`crypto\crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L2935)
- [`crypto\crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3137)

### Создание и проверка подписи

Выберите ключ и формат сообщения или хеша; проверка возвращает результат проверки подписи.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `priv_ctx`, `key`, `pk_type`, `type`, `otstype`, `rs_ctx` | PK/RSA/LMS context задаёт ключ и схему подписи; LMS `type`/`otstype` выбирают параметры дерева и одноразовой подписи, restart context хранит промежуточную работу. |
| `message`, `message_size`, `msg`, `msg_size`, `hash`, `hash_len`, `hashlen`, `md_alg` | `message`-формы получают исходные байты; `hash`-формы — готовый digest и его алгоритм. Длины — байты. |
| `sig`, `sig_size`, `sig_len`, `saltlen` | Sign записывает подпись в буфер с ёмкостью `sig_size`; `sig_len` принимает её длину. RSA-PSS `saltlen` задаёт длину salt. |
| `seed`, `seed_size`, `f_rng`, `p_rng` | LMS generation получает `seed` и его длину; операции, требующие randomness, получают RNG со своим состоянием. |
| `n`, `p`, `q`, `eddsa`, `x25519`, `X`, `Y`, `assign` | Ed25519 scalarmult читает `n`/`p` и пишет `q`; конверсия пишет `eddsa` `key` из `x25519`. MPI conditional `assign` копирует `Y` в `X` при выбранном `assign`. |
| `hmac`, `key_size`, `data`, `datalen`, `pkcs7`, `cert` | Вспомогательный SHA-512/`hmac` получает ключ и данные; PKCS#7 verification получает signed-`data` объект, сертификат и внешнее сообщение или `hash`. |
| `key_len` | Выход `lms_export_public_key`: число байтов, записанных в буфер открытого ключа. |

- [`crypto\crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L4599)
- [`crypto\crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L4567)
- [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4572)
- [`crypto\crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5505)
- [`crypto\crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4604)
- [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5507)
- [`crypto\crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L23234)
- [`crypto\crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L23275)
- [`crypto\crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L23249)
- [`crypto\crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L23286)
- [`crypto\crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L23412)
- [`crypto\crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L23434)
- [`crypto\crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L23831)
- [`crypto\crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L23439)
- [`crypto\crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L23647)
- [`crypto\mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L15575)
- [`crypto\mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L12400) — Экспортировать открытый ключ LMS из контекста, который уже содержит такой ключ.
- [`crypto\mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L10592)
- [`crypto\mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L11781) — Импортировать открытый ключ LMS в контекст открытого ключа LMS.
- [`crypto\mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L15101)
- [`crypto\mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L15106)
- [`crypto\mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L15111) — Освободить контекст открытого ключа LMS.
- [`crypto\mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L15116) — Инициализировать контекст открытого ключа LMS.
- [`crypto\mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L10188)
- [`crypto\mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L12740) — Проверить подпись LMS с помощью контекста, содержащего открытый ключ.
- [`crypto\mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L12786) — Условно скопировать MPI, не раскрывая, выполнилось ли условие.
- [`crypto\mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L10678)
- [`crypto\mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L9514)
- [`crypto\mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L10508)
- [`crypto\mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L11111) — Проверить подпись PKCS#7 по сертификату, переданному вызывающим кодом.
- [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L11124) — Проверить подпись PKCS#7 по сертификату, переданному вызывающим кодом.
- [`crypto\mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L10109)
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L10114)
- [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L10119) — Создать подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-SIGN`.
- [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L10155) — Создать подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-SIGN`.

### Подписи ECDSA

Контекст ECDSA связывает параметры кривой, ключ и хеш подписываемого сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `grp`, `gid`, `bits`, `d`, `Q`, `rs_ctx` | ECDSA context/group задаёт кривую; `d` — секретный скаляр для sign, `Q` — public point для verify. Restart context сохраняет вычисление между шагами. |
| `hash`, `hlen`, `buf`, `blen`, `md_alg`, `f_rng`, `p_rng`, `f_rng_blind`, `p_rng_blind` | Подпись вычисляется для готового `hash`; `md_alg` выбирает `hash` в deterministic-схеме. RNG и blinding RNG получают соответствующие состояния. |
| `r`, `s`, `sig`, `slen`, `sig_size` | Low-level sign/verify использует пару MPI `r`/`s`; read/write_signature — кодированную подпись с длиной/ёмкостью. |
| `der`, `der_len`, `der_size`, `raw`, `raw_size`, `raw_len` | `der`/`raw` conversion читает исходное представление и пишет целевое, получая отдельные размер входа, ёмкость выхода и фактическую длину. |

- [`crypto\mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L14446) — Проверить, подходит ли заданная группа для ECDSA.
- [`crypto\mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L13809) — Преобразовать подпись ECDSA из DER ASN.1 в сырой формат.
- [`crypto\mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L15036) — Освободить контекст ECDSA.
- [`crypto\mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L15465)
- [`crypto\mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L10644) — Создать пару ключей ECDSA на заданной кривой.
- [`crypto\mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L15041) — Инициализировать контекст ECDSA.
- [`crypto\mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L13824) — Преобразовать подпись ECDSA из сырого формата в DER ASN.1.
- [`crypto\mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L12726) — Прочитать и проверить подпись ECDSA.
- [`crypto\mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L12608) — Прочитать и проверить подпись ECDSA с возможностью приостановить и возобновить проверку.
- [`crypto\mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L15046) — Освободить компоненты контекста возобновления.
- [`crypto\mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L15051) — Инициализировать контекст возобновления операции.
- [`crypto\mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L11308) — Вычислить подпись ECDSA ранее хешированного сообщения.
- [`crypto\mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L11256) — Вычислить детерминированную подпись ECDSA ранее хешированного сообщения.
- [`crypto\mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L11389) — Вычислить подпись ECDSA ранее хешированного сообщения с возможностью приостановить и возобновить операцию.
- [`crypto\mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L11237) — Вычислить подпись ECDSA ранее хешированного сообщения с возможностью приостановить и возобновить операцию.
- [`crypto\mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L12120) — Проверить подпись ECDSA ранее хешированного сообщения.
- [`crypto\mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L12560) — Проверить подпись ECDSA ранее хешированного сообщения с возможностью приостановить и возобновить проверку.
- [`crypto\mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L10696) — Вычислить подпись ECDSA и записать её в буфер в формате RFC 4492 для ECC в TLS.
- [`crypto\mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L10527)

### Подписи сообщений и готовых хешей

Разные формы принимают целое сообщение или уже вычисленный хеш; алгоритм задаётся явно.

| Аргументы | Назначение и применение |
| --- | --- |
| `key`, `alg`, `operation` | `key` — PSA ID ключа; `alg` выбирает схему. `operation` хранит interruptible sign/verify либо пошаговый `mac` в соответствующих функциях. |
| `input`, `input_length`, `hash`, `hash_length` | Sign/verify_message получает байты сообщения; sign/verify_hash — готовый `hash`. Длины — байты. |
| `signature`, `signature_size`, `signature_length`, `mac`, `mac_size`, `mac_length` | Sign/finish записывает результат с заданной ёмкостью; verify читает `signature`. Выходные указатели длины принимают фактический размер. |

- [`crypto\psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L12504) — Завершить вычисление MAC сообщения.
- [`crypto\psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L13703) — Подготовить поэтапное вычисление MAC.
- [`crypto\psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L13994)
- [`crypto\psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L16128) — Прервать подписание хеша.
- [`crypto\psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L12543)
- [`crypto\psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L16133) — Получить число уже выполненных операций подписания хеша.
- [`crypto\psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L14277)
- [`crypto\psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L13740)
- [`crypto\psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L14047)
- [`crypto\psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L14158) — Проверить подпись сообщения открытым ключом с предварительным хешированием.
- [`crypto\psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L14128) — Проверить подпись хеша или короткого сообщения открытым ключом.
- [`crypto\psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L16138) — Прервать проверку подписи хеша.
- [`crypto\psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L16143)
- [`crypto\psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L16148) — Получить число уже выполненных операций проверки подписи хеша.
- [`crypto\psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L14282)
- [`crypto\psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L13725) — Начать прерываемое чтение и проверку хеша или короткого сообщения.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
