# Асимметричное шифрование и ключи

Асимметричное шифрование и ключи — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt получает открытый ключ получателя и секретный ключ отправителя; open — открытый ключ отправителя и свой секретный ключ. Keypair записывает оба ключа; `seed` воспроизводит пару. |
| `m`, `mlen`, `c`, `clen` | `m` — plaintext, `c` — ciphertext; encrypt читает `m` и пишет `c`, open читает `c` и пишет `m`. Длины — байты. |
| `n`, `mac`, `k` | `n` — nonce выбранного box primitive; detached хранит `mac` отдельно. Beforenm записывает общий ключ `k`, afternm читает этот готовый ключ. |

Буферы key/nonce/`mac` имеют размеры своего семейства. Низкоуровневая padded-форма box/open использует нулевой префикс по ZEROBYTES/BOXZEROBYTES; easy и detached получают сообщение без этого префикса.

- [`crypto\crypto_box`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6750)
- [`crypto\crypto_box_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6767)
- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L6783)
- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3974)
- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L3980)
- [`crypto\crypto_box_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7112)
- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7130)
- [`crypto\crypto_box_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7147)
- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7164)
- [`crypto\crypto_box_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7180)
- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4088)
- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4094)
- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4100)
- [`crypto\crypto_box_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7193)
- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7210)
- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7226)
- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7244)
- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7261)
- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7278)
- [`crypto\crypto_box_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7294)
- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4106)
- [`crypto\crypto_box_seal`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7305)
- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7320)
- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4112)
- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4118)
- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7336)
- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4124)
- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4130)

### Контексты открытых ключей

Контекст объединяет ключ, его формат и поддерживаемые операции шифрования и проверки.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `pk`, `pub`, `prv`, `info`, `type`, `pk_type`, `key_id`, `attributes` | `pk` context выбирает тип и ключ; `pub`/`prv` — контексты пары, PSA ID ключа связывает `pk` с ключом PSA. `attributes` определяют создаваемый или импортируемый ключ. |
| `key`, `keylen`, `pwd`, `pwdlen`, `path`, `password` | Parse получает содержимое ключа с длиной либо файл `path`; пароль передаётся отдельно для зашифрованного ключа. PEM `keylen` включает завершающий NUL. |
| `input`, `ilen`, `output`, `olen`, `osize`, `buf`, `size` | Encrypt/decrypt читает `input` и записывает `output` с ёмкостью `osize`; `olen` принимает записанную длину. Writer получает собственный буфер и его размер. |
| `md_alg`, `hash`, `hash_len`, `sig`, `sig_len`, `options`, `rs_ctx` | Verify получает `hash` и signature; `md_alg`/`options` определяют схему проверки, restart context сохраняет промежуточное вычисление. |
| `f_rng`, `p_rng`, `usage`, `alg` | RNG получает своё состояние; `usage`/`alg` задают разрешённую операцию при создании PSA-backed `pk`. |
| `p`, `end`, `start`, `items`, `pkcs7`, `buflen` | ASN.1-разбор продвигает `*p` к `end`; запись открытого ключа идёт назад от `*p` до границы `start`. `items` получает диагностические поля ключа. `pkcs7` — объект SignedData, `buflen` — длина его DER-входа. |
| `input_length`, `output_size`, `output_length`, `salt`, `salt_length` | PSA получает вход длиной `input_length`, выход ёмкостью `output_size` и записывает размер в `output_length`, всё в байтах. Для RSA-OAEP `salt` — необязательная метка длиной `salt_length`; PKCS#1 v1.5 её не использует. |

- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15970) — Проверить, поддерживает ли контекст операцию заданного типа.
- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15983) — Проверить, поддерживает ли контекст операцию заданного алгоритма PSA.
- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15997)
- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16012) — Создать контекст PK из ключа, хранящегося в PSA.
- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16025) — Создать контекст PK для открытого ключа, хранящегося в PSA.
- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16038)
- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16051)
- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16070) — Получить контекст EC из контекста PK.
- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16082) — Зашифровать сообщение с необходимым дополнением.
- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16101) — Освободить компоненты `mbedtls_pk_context`.
- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16113) — Получить размер ключа в битах.
- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16125) — Получить длину ключа в байтах.
- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16137) — Получить имя типа.
- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16149) — Определить допустимые атрибуты для импорта ключа в PSA.
- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16163) — Получить тип ключа.
- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16175) — Импортировать ключ в хранилище PSA.
- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16189) — Получить сведения о заданном типе PK.
- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16201) — Инициализировать `mbedtls_pk_context` со значением `NONE`.
- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16213)
- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16231)
- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16247) — Разобрать открытый ключ в формате PEM или DER.
- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16261) — Загрузить и разобрать открытый ключ.
- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16274) — Разобрать структуру `SubjectPublicKeyInfo` в формате DER.
- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16288) — Освободить компоненты контекста возобновления.
- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16300) — Инициализировать контекст возобновления операции.
- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16324) — Инициализировать контекст PK по заданным сведениям и выделить подконтекст нужного типа.
- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16337) — Инициализировать контекст PK для работы с ключом PSA.
- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16428) — Проверить подпись, включая заполнение, если оно используется.
- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16445) — Проверить подпись с заданными параметрами, включая проверку заполнения для соответствующих типов.
- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16464) — Выполнить `mbedtls_pk_verify()` с возможностью приостановить и возобновить проверку.
- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16482)
- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16496)
- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16510)
- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16524)
- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16538)
- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16690) — Освободить все данные PKCS#7 и обнулить память.
- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16702)
- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16714) — Разобрать одну отделённую подпись PKCS#7 в формате DER.
- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21681)
- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21701) — Зашифровать короткое сообщение открытым ключом.

### RSA: ключи, padding и операции

Контекст хранит компоненты ключа и выбранные параметры; операции используют этот подготовленный контекст.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `pub`, `prv`, `dst`, `src`, `key` | RSA context хранит параметры ключа; pair check получает контексты открытого/закрытого ключа, copy — источник и назначение. |
| `N`, `P`, `Q`, `D`, `E`, `DP`, `DQ`, `QP` | RSA-компоненты: modulus `N`, простые `P`/`Q`, закрытая/открытая экспонента `D`/`E` и CRT-параметры. Raw import/export передаёт для них отдельные длины в байтах. |
| `nbits`, `exponent`, `f_rng`, `p_rng` | Generation получает разрядность модуля в битах, открытую экспоненту и RNG со своим состоянием. |
| `padding`, `hash_id`, `label`, `label_len`, `mgf1_hash_id`, `expected_salt_len` | `padding`/`hash` задают PKCS#1-схему; OAEP использует отдельный `label`, PSS — MGF1 `hash` и ожидаемую salt length. |
| `input`, `output`, `output_max_len`, `olen`, `hash`, `hashlen`, `sig` | RSA операции получают `input`/`hash`/signature в формате выбранной схемы. Decrypt ограничивается `output_max_len` и записывает длину в `olen`. |
| `decrypt_func`, `sign_func`, `key_len_func` | Callbacks выполняют операции внешнего RSA `key` и сообщают его размер. |
| `N_len`, `P_len`, `Q_len`, `D_len`, `E_len`, `ilen`, `md_alg`, `pk` | `N_len`…`E_len` — длины входных компонентов при raw-import или ёмкости выходов при raw-export. `ilen` — длина шифруемого сообщения в байтах; `md_alg` выбирает алгоритм проверяемого хеша. `pk` — общий контейнер ключа, из которого получают контекст RSA. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16312) — Получить контекст RSA из контекста PK.
- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16350) — Инициализировать контекст RSA-alt.
- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17238)
- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17250)
- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17263) — Проверить, содержит ли контекст как минимум открытый ключ RSA.
- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17275)
- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17287) — Скопировать компоненты контекста RSA.
- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17300) — Экспортировать основные параметры ключа RSA.
- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17317)
- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17332) — Экспортировать основные параметры ключа RSA в двоичном формате big-endian.
- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17354) — Освободить компоненты ключа RSA.
- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17366) — Создать пару ключей RSA.
- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17382) — Получить длину модуля RSA в битах.
- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17394) — Получить длину модуля RSA в байтах.
- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17406) — Получить идентификатор хеш-алгоритма типа `mbedtls_md_type_t`.
- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17418) — Получить режим заполнения инициализированного контекста RSA.
- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17430)
- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17447)
- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17469) — Инициализировать контекст RSA.
- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17481) — Выполнить операцию RSA, затем удалить заполнение сообщения.
- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17499) — Добавить заполнение к сообщению, затем выполнить операцию RSA.
- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17534) — Выполнить операцию RSA с открытым ключом и проверить хеш сообщения.
- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17550)
- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17566) — Выполнить операцию RSA с открытым ключом.
- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17580) — Выполнить расшифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-DECRYPT`.
- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17600) — Выполнить шифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-ENCRYPT`.
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17619) — Выполнить расшифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-DECRYPT`.
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17637) — Выполнить шифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-ENCRYPT`.
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17672) — Проверить подпись PKCS#1 v1.5: `RSASSA-PKCS1-v1_5-VERIFY`.
- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17725) — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17741) — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9367) — Выполнить самопроверку RSA.
- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17759)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
