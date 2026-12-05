# Пароли и получение ключей

Пароли и получение ключей — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Пароль обрабатывают функцией получения ключа с солью и явно выбранными затратами памяти и времени. Сохранённое представление хеша проверяют соответствующей функцией verify. KDF от готового ключа решает отдельную задачу: получает ключи для разных контекстов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-passwords"></a>
## Пароли и получение ключей

### Хеширование и проверка пароля

Выберите соль и затраты вычисления; сохранённую строковую форму проверяют вместе с записанными в ней параметрами.

- `crypto\apr_crypto_passphrase` — Создать ключ из парольной фразы.
- `crypto\crypto_pwhash`
- `crypto\crypto_pwhash_alg_default`
- `crypto\crypto_pwhash_bytes_max`
- `crypto\crypto_pwhash_bytes_min`
- `crypto\crypto_pwhash_memlimit_interactive`
- `crypto\crypto_pwhash_memlimit_max`
- `crypto\crypto_pwhash_memlimit_min`
- `crypto\crypto_pwhash_memlimit_moderate`
- `crypto\crypto_pwhash_memlimit_sensitive`
- `crypto\crypto_pwhash_opslimit_interactive`
- `crypto\crypto_pwhash_opslimit_max`
- `crypto\crypto_pwhash_opslimit_min`
- `crypto\crypto_pwhash_opslimit_moderate`
- `crypto\crypto_pwhash_opslimit_sensitive`
- `crypto\crypto_pwhash_passwd_max`
- `crypto\crypto_pwhash_passwd_min`
- `crypto\crypto_pwhash_primitive`
- `crypto\crypto_pwhash_saltbytes`
- `crypto\crypto_pwhash_str`
- `crypto\crypto_pwhash_str_alg`
- `crypto\crypto_pwhash_str_needs_rehash`
- `crypto\crypto_pwhash_str_verify`
- `crypto\crypto_pwhash_strbytes`
- `crypto\crypto_pwhash_strprefix`

### Argon2

Вход включает пароль, соль и параметры памяти и вычислений выбранного варианта Argon2.

- `crypto\crypto_argon2`
- `crypto\crypto_pwhash_alg_argon2i13`
- `crypto\crypto_pwhash_alg_argon2id13`
- `crypto\crypto_pwhash_argon2i`
- `crypto\crypto_pwhash_argon2i_alg_argon2i13`
- `crypto\crypto_pwhash_argon2i_bytes_max`
- `crypto\crypto_pwhash_argon2i_bytes_min`
- `crypto\crypto_pwhash_argon2i_memlimit_interactive`
- `crypto\crypto_pwhash_argon2i_memlimit_max`
- `crypto\crypto_pwhash_argon2i_memlimit_min`
- `crypto\crypto_pwhash_argon2i_memlimit_moderate`
- `crypto\crypto_pwhash_argon2i_memlimit_sensitive`
- `crypto\crypto_pwhash_argon2i_opslimit_interactive`
- `crypto\crypto_pwhash_argon2i_opslimit_max`
- `crypto\crypto_pwhash_argon2i_opslimit_min`
- `crypto\crypto_pwhash_argon2i_opslimit_moderate`
- `crypto\crypto_pwhash_argon2i_opslimit_sensitive`
- `crypto\crypto_pwhash_argon2i_passwd_max`
- `crypto\crypto_pwhash_argon2i_passwd_min`
- `crypto\crypto_pwhash_argon2i_saltbytes`
- `crypto\crypto_pwhash_argon2i_str`
- `crypto\crypto_pwhash_argon2i_str_needs_rehash`
- `crypto\crypto_pwhash_argon2i_str_verify`
- `crypto\crypto_pwhash_argon2i_strbytes`
- `crypto\crypto_pwhash_argon2i_strprefix`
- `crypto\crypto_pwhash_argon2id`
- `crypto\crypto_pwhash_argon2id_alg_argon2id13`
- `crypto\crypto_pwhash_argon2id_bytes_max`
- `crypto\crypto_pwhash_argon2id_bytes_min`
- `crypto\crypto_pwhash_argon2id_memlimit_interactive`
- `crypto\crypto_pwhash_argon2id_memlimit_max`
- `crypto\crypto_pwhash_argon2id_memlimit_min`
- `crypto\crypto_pwhash_argon2id_memlimit_moderate`
- `crypto\crypto_pwhash_argon2id_memlimit_sensitive`
- `crypto\crypto_pwhash_argon2id_opslimit_interactive`
- `crypto\crypto_pwhash_argon2id_opslimit_max`
- `crypto\crypto_pwhash_argon2id_opslimit_min`
- `crypto\crypto_pwhash_argon2id_opslimit_moderate`
- `crypto\crypto_pwhash_argon2id_opslimit_sensitive`
- `crypto\crypto_pwhash_argon2id_passwd_max`
- `crypto\crypto_pwhash_argon2id_passwd_min`
- `crypto\crypto_pwhash_argon2id_saltbytes`
- `crypto\crypto_pwhash_argon2id_str`
- `crypto\crypto_pwhash_argon2id_str_needs_rehash`
- `crypto\crypto_pwhash_argon2id_str_verify`
- `crypto\crypto_pwhash_argon2id_strbytes`
- `crypto\crypto_pwhash_argon2id_strprefix`

### Ключи из готового ключевого материала

Получение дочерних ключей связывает исходный ключ с контекстом, идентификатором или дополнительными данными выбранной KDF.

- `crypto\crypto_kdf_blake2b_bytes_max`
- `crypto\crypto_kdf_blake2b_bytes_min`
- `crypto\crypto_kdf_blake2b_contextbytes`
- `crypto\crypto_kdf_blake2b_derive_from_key`
- `crypto\crypto_kdf_blake2b_keybytes`
- `crypto\crypto_kdf_bytes_max`
- `crypto\crypto_kdf_bytes_min`
- `crypto\crypto_kdf_contextbytes`
- `crypto\crypto_kdf_derive_from_key`
- `crypto\crypto_kdf_keybytes`
- `crypto\crypto_kdf_keygen`
- `crypto\crypto_kdf_primitive`
- `crypto\psa_key_derivation_abort` — Прервать выработку ключа.
- `crypto\psa_key_derivation_get_capacity` — Получить текущий доступный объём вывода операции выработки ключа.
- `crypto\psa_key_derivation_input_bytes` — Передать входные данные для выработки или согласования ключа.
- `crypto\psa_key_derivation_input_integer` — Передать числовое значение для выработки или согласования ключа.
- `crypto\psa_key_derivation_input_key` — Передать ключ как входные данные для выработки ключа.
- `crypto\psa_key_derivation_key_agreement`
- `crypto\psa_key_derivation_operation_init`
- `crypto\psa_key_derivation_output_bytes` — Получить выходные байты операции выработки ключа.
- `crypto\psa_key_derivation_output_key` — Получить ключ из текущей операции выработки ключа.
- `crypto\psa_key_derivation_output_key_custom` — Получить ключ из текущей операции выработки с пользовательскими параметрами создания.
- `crypto\psa_key_derivation_output_key_ext`
- `crypto\psa_key_derivation_set_capacity` — Задать максимальный объём вывода операции выработки ключа.
- `crypto\psa_key_derivation_setup` — Подготовить операцию выработки ключа.
- `crypto\psa_key_derivation_verify_bytes` — Сравнить результат выработки ключа с ожидаемым значением.
- `crypto\psa_key_derivation_verify_key` — Сравнить результат выработки ключа с ожидаемым значением в объекте ключа.

### HKDF: извлечение и расширение

Extract получает промежуточный ключ, expand строит выход требуемой длины с заданным info.

- `crypto\crypto_kdf_hkdf_sha256_bytes_max`
- `crypto\crypto_kdf_hkdf_sha256_bytes_min`
- `crypto\crypto_kdf_hkdf_sha256_expand`
- `crypto\crypto_kdf_hkdf_sha256_extract`
- `crypto\crypto_kdf_hkdf_sha256_extract_final`
- `crypto\crypto_kdf_hkdf_sha256_extract_init`
- `crypto\crypto_kdf_hkdf_sha256_extract_update`
- `crypto\crypto_kdf_hkdf_sha256_keybytes`
- `crypto\crypto_kdf_hkdf_sha256_keygen`
- `crypto\crypto_kdf_hkdf_sha256_statebytes`
- `crypto\crypto_kdf_hkdf_sha512_bytes_max`
- `crypto\crypto_kdf_hkdf_sha512_bytes_min`
- `crypto\crypto_kdf_hkdf_sha512_expand`
- `crypto\crypto_kdf_hkdf_sha512_extract`
- `crypto\crypto_kdf_hkdf_sha512_extract_final`
- `crypto\crypto_kdf_hkdf_sha512_extract_init`
- `crypto\crypto_kdf_hkdf_sha512_extract_update`
- `crypto\crypto_kdf_hkdf_sha512_keybytes`
- `crypto\crypto_kdf_hkdf_sha512_keygen`
- `crypto\crypto_kdf_hkdf_sha512_statebytes`
- `crypto\crypto_sha512_hkdf`
- `crypto\crypto_sha512_hkdf_expand`
- `crypto\mbedtls_hkdf` — Выработать ключ с помощью HKDF — извлечения и расширения на основе HMAC.
- `crypto\mbedtls_hkdf_expand` — Развернуть `prk` в дополнительные псевдослучайные ключи HKDF.
- `crypto\mbedtls_hkdf_extract` — Извлечь из ключевого материала `ikm` псевдослучайный ключ `prk` фиксированной длины.

### scrypt

Параметры памяти и числа вычислений определяют стоимость получения ключа из пароля.

- `crypto\crypto_pwhash_scryptsalsa208sha256`
- `crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_ll`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`
- `crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`
- `crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`
- `crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`
- `crypto\crypto_pwhash_scryptsalsa208sha256_str`
- `crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`
- `crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`
- `crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`
- `crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`

### Обмен ключами на основе пароля

Состояние PAKE связывает пароль, роли сторон и очередность входных и выходных сообщений.

- `crypto\mbedtls_ecjpake_check` — Проверить готовность контекста ECJPAKE к работе.
- `crypto\mbedtls_ecjpake_derive_secret` — Вычислить общий секрет, соответствующий TLS Pre-Master Secret.
- `crypto\mbedtls_ecjpake_free` — Очистить контекст ECJPAKE и освободить вложенные структуры данных.
- `crypto\mbedtls_ecjpake_init` — Инициализировать контекст ECJPAKE.
- `crypto\mbedtls_ecjpake_read_round_one` — Прочитать и обработать сообщение первого раунда; для TLS — содержимое расширения `ClientHello` или `ServerHello` без байтов типа и длины.
- `crypto\mbedtls_ecjpake_read_round_two` — Прочитать и обработать сообщение второго раунда; для TLS — содержимое `ClientKeyExchange` или `ServerKeyExchange`.
- `crypto\mbedtls_ecjpake_self_test`
- `crypto\mbedtls_ecjpake_set_point_format` — Задать формат точки для последующего чтения и записи.
- `crypto\mbedtls_ecjpake_setup` — Подготовить контекст ECJPAKE к работе.
- `crypto\mbedtls_ecjpake_write_round_one` — Сформировать сообщение первого раунда: содержимое расширения TLS Client/ServerHello без типа и длины расширения.
- `crypto\mbedtls_ecjpake_write_round_two` — Сформировать сообщение второго раунда: содержимое TLS Client/ServerKeyExchange.
- `crypto\mbedtls_ecjpake_write_shared_key` — Записать общий ключевой материал для передачи функции выработки ключа по RFC 8236.
- `crypto\psa_crypto_driver_pake_get_cipher_suite` — Получить набор шифров из входных данных.
- `crypto\psa_crypto_driver_pake_get_password` — Получить пароль из входных данных.
- `crypto\psa_crypto_driver_pake_get_password_len` — Получить длину пароля в байтах из входных данных.
- `crypto\psa_crypto_driver_pake_get_peer` — Получить идентификатор другой стороны из входных данных.
- `crypto\psa_crypto_driver_pake_get_peer_len` — Получить длину идентификатора другой стороны в байтах.
- `crypto\psa_crypto_driver_pake_get_user` — Получить идентификатор пользователя из входных данных.
- `crypto\psa_crypto_driver_pake_get_user_len` — Получить длину идентификатора пользователя в байтах.
- `crypto\psa_pake_abort` — Прервать операцию PAKE.
- `crypto\psa_pake_cipher_suite_init`
- `crypto\psa_pake_cs_get_algorithm` — Получить алгоритм PAKE из набора шифров PAKE.
- `crypto\psa_pake_cs_get_bits` — Получить размер примитива в битах из набора шифров PAKE.
- `crypto\psa_pake_cs_get_family` — Получить семейство PAKE из набора шифров PAKE.
- `crypto\psa_pake_cs_get_hash` — Получить хеш-алгоритм из набора шифров PAKE.
- `crypto\psa_pake_cs_get_primitive` — Получить примитив из набора шифров PAKE.
- `crypto\psa_pake_cs_set_algorithm` — Задать алгоритм PAKE набора шифров.
- `crypto\psa_pake_cs_set_hash` — Задать алгоритм хеширования набора шифров PAKE.
- `crypto\psa_pake_cs_set_primitive` — Задать примитив набора шифров PAKE.
- `crypto\psa_pake_get_implicit_key` — Получить неявно подтверждённый общий секрет PAKE.
- `crypto\psa_pake_input` — Передать входные данные для шага обмена ключами с аутентификацией по паролю.
- `crypto\psa_pake_operation_init`
- `crypto\psa_pake_output` — Получить выходные данные шага обмена ключами с парольной аутентификацией.
- `crypto\psa_pake_set_password_key` — Задать пароль для обмена ключами с аутентификацией по паролю через идентификатор ключа.
- `crypto\psa_pake_set_peer` — Задать идентификатор другой стороны обмена ключами с аутентификацией по паролю.
- `crypto\psa_pake_set_role` — Задать роль приложения при обмене ключами с аутентификацией по паролю.
- `crypto\psa_pake_set_user` — Задать идентификатор пользователя при обмене ключами с аутентификацией по паролю.
- `crypto\psa_pake_setup` — Задать параметры сеанса обмена ключами с аутентификацией по паролю.

### PKCS и PBKDF2

Эти семейства получают ключевой материал по параметрам соответствующего формата и функции получения ключа.

- `crypto\mbedtls_oid_get_pkcs12_pbe_alg` — Получить `md_type` и `cipher_type` по OID алгоритма PKCS#12 PBE.
- `crypto\mbedtls_pkcs12_derivation` — Получить по PKCS#12 псевдослучайные биты заданного назначения из пароля и соли.
- `crypto\mbedtls_pkcs12_pbe`
- `crypto\mbedtls_pkcs12_pbe_ext` — Зашифровать или расшифровать данные по паролю с помощью PKCS12 PBE на основе шифра и `mbedtls_md`.
- `crypto\mbedtls_pkcs5_pbes2`
- `crypto\mbedtls_pkcs5_pbes2_ext` — Выполнить PBES2 по PKCS#5.
- `crypto\mbedtls_pkcs5_pbkdf2_hmac`
- `crypto\mbedtls_pkcs5_pbkdf2_hmac_ext` — Выполнить PBKDF2 по PKCS#5 с HMAC без отдельного контекста HMAC.
- `crypto\mbedtls_pkcs5_self_test`

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
