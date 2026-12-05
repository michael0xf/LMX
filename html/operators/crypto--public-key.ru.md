# Асимметричное шифрование и ключи

Асимметричное шифрование и ключи — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |

<a id="purpose-public-key"></a>
## Асимметричное шифрование и ключи

- [`crypto\crypto_box`](../../docs/core_catalog/catalog/base_libsodium.lmx#L203)
- [`crypto\crypto_box_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L204)
- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L205)
- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L206)
- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L207)
- [`crypto\crypto_box_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L245)
- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L246)
- [`crypto\crypto_box_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L247)
- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L248)
- [`crypto\crypto_box_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L249)
- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L250)
- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/catalog/base_libsodium.lmx#L251)
- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L252)
- [`crypto\crypto_box_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L253)
- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L254)
- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/catalog/base_libsodium.lmx#L255)
- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L256)
- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/catalog/base_libsodium.lmx#L257)
- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/catalog/base_libsodium.lmx#L258)
- [`crypto\crypto_box_primitive`](../../docs/core_catalog/catalog/base_libsodium.lmx#L259)
- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L260)
- [`crypto\crypto_box_seal`](../../docs/core_catalog/catalog/base_libsodium.lmx#L261)
- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/catalog/base_libsodium.lmx#L262)
- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L263)
- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L264)
- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/catalog/base_libsodium.lmx#L265)
- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L266)
- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L267)
- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L877) — Проверить, поддерживает ли контекст операцию заданного типа.
- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L878) — Проверить, поддерживает ли контекст операцию заданного алгоритма PSA.
- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L879)
- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L880) — Создать контекст PK из ключа, хранящегося в PSA.
- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L881) — Создать контекст PK для открытого ключа, хранящегося в PSA.
- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L882)
- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L883)
- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L884) — Получить контекст EC из контекста PK.
- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L885) — Зашифровать сообщение с необходимым дополнением.
- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L886) — Освободить компоненты `mbedtls_pk_context`.
- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L887) — Получить размер ключа в битах.
- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L888) — Получить длину ключа в байтах.
- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L889) — Получить имя типа.
- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L890) — Определить допустимые атрибуты для импорта ключа в PSA.
- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L891) — Получить тип ключа.
- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L892) — Импортировать ключ в хранилище PSA.
- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L893) — Получить сведения о заданном типе PK.
- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L894) — Инициализировать `mbedtls_pk_context` со значением `NONE`.
- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L895)
- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L896)
- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L897) — Разобрать открытый ключ в формате PEM или DER.
- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L898) — Загрузить и разобрать открытый ключ.
- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L899) — Разобрать структуру `SubjectPublicKeyInfo` в формате DER.
- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L900) — Освободить компоненты контекста возобновления.
- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L901) — Инициализировать контекст возобновления операции.
- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L902) — Получить контекст RSA из контекста PK.
- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L906) — Инициализировать контекст PK по заданным сведениям и выделить подконтекст нужного типа.
- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L907) — Инициализировать контекст PK для работы с ключом PSA.
- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L908) — Инициализировать контекст RSA-alt.
- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L912) — Проверить подпись, включая заполнение, если оно используется.
- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L913) — Проверить подпись с заданными параметрами, включая проверку заполнения для соответствующих типов.
- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L914) — Выполнить `mbedtls_pk_verify()` с возможностью приостановить и возобновить проверку.
- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L915)
- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L916)
- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L917)
- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L918)
- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L919)
- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L928) — Освободить все данные PKCS#7 и обнулить память.
- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L929)
- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L930) — Разобрать одну отделённую подпись PKCS#7 в формате DER.
- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L978)
- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L979)
- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L980) — Проверить, содержит ли контекст как минимум открытый ключ RSA.
- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L981)
- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L982) — Скопировать компоненты контекста RSA.
- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L983) — Экспортировать основные параметры ключа RSA.
- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L984)
- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L985) — Экспортировать основные параметры ключа RSA в двоичном формате big-endian.
- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L986) — Освободить компоненты ключа RSA.
- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L987) — Создать пару ключей RSA.
- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L988) — Получить длину модуля RSA в битах.
- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L989) — Получить длину модуля RSA в байтах.
- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L990) — Получить идентификатор хеш-алгоритма типа `mbedtls_md_type_t`.
- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L991) — Получить режим заполнения инициализированного контекста RSA.
- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L992)
- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L993)
- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L994) — Инициализировать контекст RSA.
- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L995) — Выполнить операцию RSA, затем удалить заполнение сообщения.
- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L996) — Добавить заполнение к сообщению, затем выполнить операцию RSA.
- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L998) — Выполнить операцию RSA с открытым ключом и проверить хеш сообщения.
- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L999)
- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1000) — Выполнить операцию RSA с открытым ключом.
- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1001) — Выполнить расшифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-DECRYPT`.
- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1002) — Выполнить шифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-ENCRYPT`.
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1003) — Выполнить расшифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-DECRYPT`.
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1004) — Выполнить шифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-ENCRYPT`.
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1006) — Проверить подпись PKCS#1 v1.5: `RSASSA-PKCS1-v1_5-VERIFY`.
- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1009) — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1010) — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1011) — Выполнить самопроверку RSA.
- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1012)
- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1349)
- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1350) — Зашифровать короткое сообщение открытым ключом.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
