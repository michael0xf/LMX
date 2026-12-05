# Асимметричное шифрование и ключи

Асимметричное шифрование и ключи — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Здесь собраны операции с открытым и закрытым ключами: подготовка ключевой пары, шифрование, расшифрование и связанные проверки. Для RSA режим padding и параметры хеша входят в выбор операции; для box отдельно задаются ключи сторон и nonce.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

<a id="purpose-public-key"></a>
## Асимметричное шифрование и ключи

### Защищённые сообщения между сторонами

Ключи сторон и nonce задают контекст сообщения; open проверяет и расшифровывает полученный результат.

- `crypto\crypto_box`
- `crypto\crypto_box_afternm`
- `crypto\crypto_box_beforenm`
- `crypto\crypto_box_beforenmbytes`
- `crypto\crypto_box_boxzerobytes`
- `crypto\crypto_box_detached`
- `crypto\crypto_box_detached_afternm`
- `crypto\crypto_box_easy`
- `crypto\crypto_box_easy_afternm`
- `crypto\crypto_box_keypair`
- `crypto\crypto_box_macbytes`
- `crypto\crypto_box_messagebytes_max`
- `crypto\crypto_box_noncebytes`
- `crypto\crypto_box_open`
- `crypto\crypto_box_open_afternm`
- `crypto\crypto_box_open_detached`
- `crypto\crypto_box_open_detached_afternm`
- `crypto\crypto_box_open_easy`
- `crypto\crypto_box_open_easy_afternm`
- `crypto\crypto_box_primitive`
- `crypto\crypto_box_publickeybytes`
- `crypto\crypto_box_seal`
- `crypto\crypto_box_seal_open`
- `crypto\crypto_box_sealbytes`
- `crypto\crypto_box_secretkeybytes`
- `crypto\crypto_box_seed_keypair`
- `crypto\crypto_box_seedbytes`
- `crypto\crypto_box_zerobytes`

### Контексты открытых ключей

Контекст объединяет ключ, его формат и поддерживаемые операции шифрования и проверки.

- `crypto\mbedtls_pk_can_do` — Проверить, поддерживает ли контекст операцию заданного типа.
- `crypto\mbedtls_pk_can_do_ext` — Проверить, поддерживает ли контекст операцию заданного алгоритма PSA.
- `crypto\mbedtls_pk_check_pair`
- `crypto\mbedtls_pk_copy_from_psa` — Создать контекст PK из ключа, хранящегося в PSA.
- `crypto\mbedtls_pk_copy_public_from_psa` — Создать контекст PK для открытого ключа, хранящегося в PSA.
- `crypto\mbedtls_pk_debug`
- `crypto\mbedtls_pk_decrypt`
- `crypto\mbedtls_pk_ec` — Получить контекст EC из контекста PK.
- `crypto\mbedtls_pk_encrypt` — Зашифровать сообщение с необходимым дополнением.
- `crypto\mbedtls_pk_free` — Освободить компоненты `mbedtls_pk_context`.
- `crypto\mbedtls_pk_get_bitlen` — Получить размер ключа в битах.
- `crypto\mbedtls_pk_get_len` — Получить длину ключа в байтах.
- `crypto\mbedtls_pk_get_name` — Получить имя типа.
- `crypto\mbedtls_pk_get_psa_attributes` — Определить допустимые атрибуты для импорта ключа в PSA.
- `crypto\mbedtls_pk_get_type` — Получить тип ключа.
- `crypto\mbedtls_pk_import_into_psa` — Импортировать ключ в хранилище PSA.
- `crypto\mbedtls_pk_info_from_type` — Получить сведения о заданном типе PK.
- `crypto\mbedtls_pk_init` — Инициализировать `mbedtls_pk_context` со значением `NONE`.
- `crypto\mbedtls_pk_parse_key`
- `crypto\mbedtls_pk_parse_keyfile`
- `crypto\mbedtls_pk_parse_public_key` — Разобрать открытый ключ в формате PEM или DER.
- `crypto\mbedtls_pk_parse_public_keyfile` — Загрузить и разобрать открытый ключ.
- `crypto\mbedtls_pk_parse_subpubkey` — Разобрать структуру `SubjectPublicKeyInfo` в формате DER.
- `crypto\mbedtls_pk_restart_free` — Освободить компоненты контекста возобновления.
- `crypto\mbedtls_pk_restart_init` — Инициализировать контекст возобновления операции.
- `crypto\mbedtls_pk_setup` — Инициализировать контекст PK по заданным сведениям и выделить подконтекст нужного типа.
- `crypto\mbedtls_pk_setup_opaque` — Инициализировать контекст PK для работы с ключом PSA.
- `crypto\mbedtls_pk_verify` — Проверить подпись, включая заполнение, если оно используется.
- `crypto\mbedtls_pk_verify_ext` — Проверить подпись с заданными параметрами, включая проверку заполнения для соответствующих типов.
- `crypto\mbedtls_pk_verify_restartable` — Выполнить `mbedtls_pk_verify()` с возможностью приостановить и возобновить проверку.
- `crypto\mbedtls_pk_write_key_der`
- `crypto\mbedtls_pk_write_key_pem`
- `crypto\mbedtls_pk_write_pubkey`
- `crypto\mbedtls_pk_write_pubkey_der`
- `crypto\mbedtls_pk_write_pubkey_pem`
- `crypto\mbedtls_pkcs7_free` — Освободить все данные PKCS#7 и обнулить память.
- `crypto\mbedtls_pkcs7_init`
- `crypto\mbedtls_pkcs7_parse_der` — Разобрать одну отделённую подпись PKCS#7 в формате DER.
- `crypto\psa_asymmetric_decrypt`
- `crypto\psa_asymmetric_encrypt` — Зашифровать короткое сообщение открытым ключом.

### RSA: ключи, padding и операции

Контекст хранит компоненты ключа и выбранные параметры; операции используют этот подготовленный контекст.

- `crypto\mbedtls_pk_rsa` — Получить контекст RSA из контекста PK.
- `crypto\mbedtls_pk_setup_rsa_alt` — Инициализировать контекст RSA-alt.
- `crypto\mbedtls_rsa_check_privkey`
- `crypto\mbedtls_rsa_check_pub_priv`
- `crypto\mbedtls_rsa_check_pubkey` — Проверить, содержит ли контекст как минимум открытый ключ RSA.
- `crypto\mbedtls_rsa_complete`
- `crypto\mbedtls_rsa_copy` — Скопировать компоненты контекста RSA.
- `crypto\mbedtls_rsa_export` — Экспортировать основные параметры ключа RSA.
- `crypto\mbedtls_rsa_export_crt`
- `crypto\mbedtls_rsa_export_raw` — Экспортировать основные параметры ключа RSA в двоичном формате big-endian.
- `crypto\mbedtls_rsa_free` — Освободить компоненты ключа RSA.
- `crypto\mbedtls_rsa_gen_key` — Создать пару ключей RSA.
- `crypto\mbedtls_rsa_get_bitlen` — Получить длину модуля RSA в битах.
- `crypto\mbedtls_rsa_get_len` — Получить длину модуля RSA в байтах.
- `crypto\mbedtls_rsa_get_md_alg` — Получить идентификатор хеш-алгоритма типа `mbedtls_md_type_t`.
- `crypto\mbedtls_rsa_get_padding_mode` — Получить режим заполнения инициализированного контекста RSA.
- `crypto\mbedtls_rsa_import`
- `crypto\mbedtls_rsa_import_raw`
- `crypto\mbedtls_rsa_init` — Инициализировать контекст RSA.
- `crypto\mbedtls_rsa_pkcs1_decrypt` — Выполнить операцию RSA, затем удалить заполнение сообщения.
- `crypto\mbedtls_rsa_pkcs1_encrypt` — Добавить заполнение к сообщению, затем выполнить операцию RSA.
- `crypto\mbedtls_rsa_pkcs1_verify` — Выполнить операцию RSA с открытым ключом и проверить хеш сообщения.
- `crypto\mbedtls_rsa_private`
- `crypto\mbedtls_rsa_public` — Выполнить операцию RSA с открытым ключом.
- `crypto\mbedtls_rsa_rsaes_oaep_decrypt` — Выполнить расшифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-DECRYPT`.
- `crypto\mbedtls_rsa_rsaes_oaep_encrypt` — Выполнить шифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-ENCRYPT`.
- `crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt` — Выполнить расшифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-DECRYPT`.
- `crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt` — Выполнить шифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-ENCRYPT`.
- `crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify` — Проверить подпись PKCS#1 v1.5: `RSASSA-PKCS1-v1_5-VERIFY`.
- `crypto\mbedtls_rsa_rsassa_pss_verify` — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- `crypto\mbedtls_rsa_rsassa_pss_verify_ext` — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- `crypto\mbedtls_rsa_self_test` — Выполнить самопроверку RSA.
- `crypto\mbedtls_rsa_set_padding`

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
