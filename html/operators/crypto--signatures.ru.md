# Цифровые подписи

Цифровые подписи — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Подпись создают закрытым ключом, а проверяют открытым. Варианты detached передают подпись отдельно от сообщения. Операции над точками и скалярами вынесены в отдельные семейства: это составляющие криптографических алгоритмов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-signatures"></a>
## Цифровые подписи

### Точки и скаляры Ed25519

Эти операции выполняют арифметику группы и проверяют представление её элементов.

- `crypto\crypto_core_ed25519_add`
- `crypto\crypto_core_ed25519_bytes`
- `crypto\crypto_core_ed25519_from_hash`
- `crypto\crypto_core_ed25519_from_uniform`
- `crypto\crypto_core_ed25519_hashbytes`
- `crypto\crypto_core_ed25519_is_valid_point`
- `crypto\crypto_core_ed25519_nonreducedscalarbytes`
- `crypto\crypto_core_ed25519_random`
- `crypto\crypto_core_ed25519_scalar_add`
- `crypto\crypto_core_ed25519_scalar_complement`
- `crypto\crypto_core_ed25519_scalar_invert`
- `crypto\crypto_core_ed25519_scalar_mul`
- `crypto\crypto_core_ed25519_scalar_negate`
- `crypto\crypto_core_ed25519_scalar_random`
- `crypto\crypto_core_ed25519_scalar_reduce`
- `crypto\crypto_core_ed25519_scalar_sub`
- `crypto\crypto_core_ed25519_scalarbytes`
- `crypto\crypto_core_ed25519_sub`
- `crypto\crypto_core_ed25519_uniformbytes`

### Подписи Ed25519 и EdDSA

Подготовка ключа, подпись и проверка используют согласованный вариант и формат сообщения.

- `crypto\crypto_ed25519_check`
- `crypto\crypto_ed25519_key_pair`
- `crypto\crypto_ed25519_ph_check`
- `crypto\crypto_ed25519_ph_sign`
- `crypto\crypto_ed25519_sign`
- `crypto\crypto_eddsa_check`
- `crypto\crypto_eddsa_check_equation`
- `crypto\crypto_eddsa_key_pair`
- `crypto\crypto_eddsa_mul_add`
- `crypto\crypto_eddsa_reduce`
- `crypto\crypto_eddsa_scalarbase`
- `crypto\crypto_eddsa_sign`
- `crypto\crypto_eddsa_to_x25519`
- `crypto\crypto_eddsa_trim_scalar`
- `crypto\crypto_sign`
- `crypto\crypto_sign_bytes`
- `crypto\crypto_sign_detached`
- `crypto\crypto_sign_ed25519`
- `crypto\crypto_sign_ed25519_bytes`
- `crypto\crypto_sign_ed25519_detached`
- `crypto\crypto_sign_ed25519_keypair`
- `crypto\crypto_sign_ed25519_messagebytes_max`
- `crypto\crypto_sign_ed25519_open`
- `crypto\crypto_sign_ed25519_pk_to_curve25519`
- `crypto\crypto_sign_ed25519_publickeybytes`
- `crypto\crypto_sign_ed25519_secretkeybytes`
- `crypto\crypto_sign_ed25519_seed_keypair`
- `crypto\crypto_sign_ed25519_seedbytes`
- `crypto\crypto_sign_ed25519_sk_to_curve25519`
- `crypto\crypto_sign_ed25519_sk_to_pk`
- `crypto\crypto_sign_ed25519_sk_to_seed`
- `crypto\crypto_sign_ed25519_verify_detached`
- `crypto\crypto_sign_ed25519ph_final_create`
- `crypto\crypto_sign_ed25519ph_final_verify`
- `crypto\crypto_sign_ed25519ph_init`
- `crypto\crypto_sign_ed25519ph_statebytes`
- `crypto\crypto_sign_ed25519ph_update`
- `crypto\crypto_sign_edwards25519sha512batch`
- `crypto\crypto_sign_edwards25519sha512batch_keypair`
- `crypto\crypto_sign_edwards25519sha512batch_open`
- `crypto\crypto_sign_final_create`
- `crypto\crypto_sign_final_verify`
- `crypto\crypto_sign_init`
- `crypto\crypto_sign_keypair`
- `crypto\crypto_sign_messagebytes_max`
- `crypto\crypto_sign_open`
- `crypto\crypto_sign_primitive`
- `crypto\crypto_sign_publickeybytes`
- `crypto\crypto_sign_secretkeybytes`
- `crypto\crypto_sign_seed_keypair`
- `crypto\crypto_sign_seedbytes`
- `crypto\crypto_sign_statebytes`
- `crypto\crypto_sign_update`
- `crypto\crypto_sign_verify_detached`

### Создание и проверка подписи

Выберите ключ и формат сообщения или хеша; проверка возвращает результат проверки подписи.

- `crypto\crypto_scalarmult_ed25519`
- `crypto\crypto_scalarmult_ed25519_base`
- `crypto\crypto_scalarmult_ed25519_base_noclamp`
- `crypto\crypto_scalarmult_ed25519_bytes`
- `crypto\crypto_scalarmult_ed25519_noclamp`
- `crypto\crypto_scalarmult_ed25519_scalarbytes`
- `crypto\crypto_sha512`
- `crypto\crypto_sha512_final`
- `crypto\crypto_sha512_hmac`
- `crypto\crypto_sha512_hmac_final`
- `crypto\crypto_sha512_hmac_init`
- `crypto\crypto_sha512_hmac_update`
- `crypto\crypto_sha512_init`
- `crypto\crypto_sha512_update`
- `crypto\crypto_x25519_to_eddsa`
- `crypto\mbedtls_lms_calculate_public_key`
- `crypto\mbedtls_lms_export_public_key` — Экспортировать открытый ключ LMS из контекста, который уже содержит такой ключ.
- `crypto\mbedtls_lms_generate_private_key`
- `crypto\mbedtls_lms_import_public_key` — Импортировать открытый ключ LMS в контекст открытого ключа LMS.
- `crypto\mbedtls_lms_private_free`
- `crypto\mbedtls_lms_private_init`
- `crypto\mbedtls_lms_public_free` — Освободить контекст открытого ключа LMS.
- `crypto\mbedtls_lms_public_init` — Инициализировать контекст открытого ключа LMS.
- `crypto\mbedtls_lms_sign`
- `crypto\mbedtls_lms_verify` — Проверить подпись LMS с помощью контекста, содержащего открытый ключ.
- `crypto\mbedtls_mpi_safe_cond_assign` — Условно скопировать MPI, не раскрывая, выполнилось ли условие.
- `crypto\mbedtls_pk_sign`
- `crypto\mbedtls_pk_sign_ext`
- `crypto\mbedtls_pk_sign_restartable`
- `crypto\mbedtls_pkcs7_signed_data_verify` — Проверить подпись PKCS#7 по сертификату, переданному вызывающим кодом.
- `crypto\mbedtls_pkcs7_signed_hash_verify` — Проверить подпись PKCS#7 по сертификату, переданному вызывающим кодом.
- `crypto\mbedtls_rsa_pkcs1_sign`
- `crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`
- `crypto\mbedtls_rsa_rsassa_pss_sign` — Создать подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-SIGN`.
- `crypto\mbedtls_rsa_rsassa_pss_sign_ext` — Создать подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-SIGN`.

### Подписи ECDSA

Контекст ECDSA связывает параметры кривой, ключ и хеш подписываемого сообщения.

- `crypto\mbedtls_ecdsa_can_do` — Проверить, подходит ли заданная группа для ECDSA.
- `crypto\mbedtls_ecdsa_der_to_raw` — Преобразовать подпись ECDSA из DER ASN.1 в сырой формат.
- `crypto\mbedtls_ecdsa_free` — Освободить контекст ECDSA.
- `crypto\mbedtls_ecdsa_from_keypair`
- `crypto\mbedtls_ecdsa_genkey` — Создать пару ключей ECDSA на заданной кривой.
- `crypto\mbedtls_ecdsa_init` — Инициализировать контекст ECDSA.
- `crypto\mbedtls_ecdsa_raw_to_der` — Преобразовать подпись ECDSA из сырого формата в DER ASN.1.
- `crypto\mbedtls_ecdsa_read_signature` — Прочитать и проверить подпись ECDSA.
- `crypto\mbedtls_ecdsa_read_signature_restartable` — Прочитать и проверить подпись ECDSA с возможностью приостановить и возобновить проверку.
- `crypto\mbedtls_ecdsa_restart_free` — Освободить компоненты контекста возобновления.
- `crypto\mbedtls_ecdsa_restart_init` — Инициализировать контекст возобновления операции.
- `crypto\mbedtls_ecdsa_sign` — Вычислить подпись ECDSA ранее хешированного сообщения.
- `crypto\mbedtls_ecdsa_sign_det_ext` — Вычислить детерминированную подпись ECDSA ранее хешированного сообщения.
- `crypto\mbedtls_ecdsa_sign_det_restartable` — Вычислить подпись ECDSA ранее хешированного сообщения с возможностью приостановить и возобновить операцию.
- `crypto\mbedtls_ecdsa_sign_restartable` — Вычислить подпись ECDSA ранее хешированного сообщения с возможностью приостановить и возобновить операцию.
- `crypto\mbedtls_ecdsa_verify` — Проверить подпись ECDSA ранее хешированного сообщения.
- `crypto\mbedtls_ecdsa_verify_restartable` — Проверить подпись ECDSA ранее хешированного сообщения с возможностью приостановить и возобновить проверку.
- `crypto\mbedtls_ecdsa_write_signature` — Вычислить подпись ECDSA и записать её в буфер в формате RFC 4492 для ECC в TLS.
- `crypto\mbedtls_ecdsa_write_signature_restartable`

### Подписи сообщений и готовых хешей

Разные формы принимают целое сообщение или уже вычисленный хеш; алгоритм задаётся явно.

- `crypto\psa_mac_sign_finish` — Завершить вычисление MAC сообщения.
- `crypto\psa_mac_sign_setup` — Подготовить поэтапное вычисление MAC.
- `crypto\psa_sign_hash`
- `crypto\psa_sign_hash_abort` — Прервать подписание хеша.
- `crypto\psa_sign_hash_complete`
- `crypto\psa_sign_hash_get_num_ops` — Получить число уже выполненных операций подписания хеша.
- `crypto\psa_sign_hash_interruptible_operation_init`
- `crypto\psa_sign_hash_start`
- `crypto\psa_sign_message`
- `crypto\psa_verify_message` — Проверить подпись сообщения открытым ключом с предварительным хешированием.
- `crypto\psa_verify_hash` — Проверить подпись хеша или короткого сообщения открытым ключом.
- `crypto\psa_verify_hash_abort` — Прервать проверку подписи хеша.
- `crypto\psa_verify_hash_complete`
- `crypto\psa_verify_hash_get_num_ops` — Получить число уже выполненных операций проверки подписи хеша.
- `crypto\psa_verify_hash_interruptible_operation_init`
- `crypto\psa_verify_hash_start` — Начать прерываемое чтение и проверку хеша или короткого сообщения.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
