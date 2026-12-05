# Асимметричное шифрование и ключи

Асимметричное шифрование и ключи — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Здесь собраны операции с открытым и закрытым ключами: подготовка ключевой пары, шифрование, расшифрование и связанные проверки. Для RSA режим padding и параметры хеша входят в выбор операции; для box отдельно задаются ключи сторон и nonce.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2027) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L9314) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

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

- [`crypto\crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L3311)
- [`crypto\crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3152)
- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4327)
- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5105)
- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L5107)
- [`crypto\crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2244)
- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2474)
- [`crypto\crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L3326)
- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3167)
- [`crypto\crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4459)
- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5143)
- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5145)
- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5147)
- [`crypto\crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L3351)
- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3251)
- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2265)
- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L2504)
- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L3356)
- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3256)
- [`crypto\crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3768)
- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5149)
- [`crypto\crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L3028)
- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L3295)
- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5151)
- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5153)
- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4506)
- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5155)
- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L5157)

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

- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10477) — Проверить, поддерживает ли контекст операцию заданного типа.
- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13659) — Проверить, поддерживает ли контекст операцию заданного алгоритма PSA.
- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L11495)
- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13870) — Создать контекст PK из ключа, хранящегося в PSA.
- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13875) — Создать контекст PK для открытого ключа, хранящегося в PSA.
- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L15454)
- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12706)
- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L14486) — Получить контекст EC из контекста PK.
- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12711) — Зашифровать сообщение с необходимым дополнением.
- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L15181) — Освободить компоненты `mbedtls_pk_context`.
- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L15186) — Получить размер ключа в битах.
- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L15191) — Получить длину ключа в байтах.
- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L15196) — Получить имя типа.
- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L13646) — Определить допустимые атрибуты для импорта ключа в PSA.
- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L15201) — Получить тип ключа.
- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L16328) — Импортировать ключ в хранилище PSA.
- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L14501) — Получить сведения о заданном типе PK.
- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L15206) — Инициализировать `mbedtls_pk_context` со значением `NONE`.
- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L12334)
- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L11271)
- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L11810) — Разобрать открытый ключ в формате PEM или DER.
- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L15564) — Загрузить и разобрать открытый ключ.
- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L16259) — Разобрать структуру `SubjectPublicKeyInfo` в формате DER.
- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L15211) — Освободить компоненты контекста возобновления.
- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L15216) — Инициализировать контекст возобновления операции.
- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L15431) — Инициализировать контекст PK по заданным сведениям и выделить подконтекст нужного типа.
- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L13595) — Инициализировать контекст PK для работы с ключом PSA.
- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10558) — Проверить подпись, включая заполнение, если оно используется.
- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L9494) — Проверить подпись с заданными параметрами, включая проверку заполнения для соответствующих типов.
- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L10575) — Выполнить `mbedtls_pk_verify()` с возможностью приостановить и возобновить проверку.
- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L11668)
- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L11673)
- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L16316)
- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L11678)
- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L11683)
- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L16338) — Освободить все данные PKCS#7 и обнулить память.
- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L16343)
- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L12087) — Разобрать одну отделённую подпись PKCS#7 в формате DER.
- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14107)
- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14112) — Зашифровать короткое сообщение открытым ключом.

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

- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L14491) — Получить контекст RSA из контекста PK.
- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L11323) — Инициализировать контекст RSA-alt.
- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L15256)
- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L16389)
- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L15261) — Проверить, содержит ли контекст как минимум открытый ключ RSA.
- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L15266)
- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L15643) — Скопировать компоненты контекста RSA.
- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L15369) — Экспортировать основные параметры ключа RSA.
- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L15354)
- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L12287) — Экспортировать основные параметры ключа RSA в двоичном формате big-endian.
- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L15271) — Освободить компоненты ключа RSA.
- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L10224) — Создать пару ключей RSA.
- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L15276) — Получить длину модуля RSA в битах.
- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L15281) — Получить длину модуля RSA в байтах.
- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L15286) — Получить идентификатор хеш-алгоритма типа `mbedtls_md_type_t`.
- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L15291) — Получить режим заполнения инициализированного контекста RSA.
- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L15374)
- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L12292)
- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L15296) — Инициализировать контекст RSA.
- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L10072) — Выполнить операцию RSA, затем удалить заполнение сообщения.
- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L10204) — Добавить заполнение к сообщению, затем выполнить операцию RSA.
- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10760) — Выполнить операцию RSA с открытым ключом и проверить хеш сообщения.
- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L10092)
- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L15443) — Выполнить операцию RSA с открытым ключом.
- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L10055) — Выполнить расшифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-DECRYPT`.
- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L10137) — Выполнить шифрование PKCS#1 v2.1 OAEP: `RSAES-OAEP-ENCRYPT`.
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L10077) — Выполнить расшифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-DECRYPT`.
- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L10209) — Выполнить шифрование PKCS#1 v1.5: `RSAES-PKCS1-v1_5-ENCRYPT`.
- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10765) — Проверить подпись PKCS#1 v1.5: `RSASSA-PKCS1-v1_5-VERIFY`.
- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10770) — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L10745) — Проверить подпись PKCS#1 v2.1 PSS: `RSASSA-PSS-VERIFY`.
- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16632) — Выполнить самопроверку RSA.
- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L9736)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
