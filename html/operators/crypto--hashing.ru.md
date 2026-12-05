# Криптографические хеши

Криптографические хеши — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Хеш преобразует сообщение произвольной длины в результат заданного размера. Однократная форма принимает весь вход; потоковая — состояние и последовательные части. Размер результата и наличие ключа зависят от выбранного семейства.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-hashing"></a>
## Криптографические хеши

### BLAKE2 и настраиваемый хеш

Параметры семейства задают размер результата; keyed-формы дополнительно принимают ключ.

- `crypto\crypto_blake2b`
- `crypto\crypto_blake2b_final`
- `crypto\crypto_blake2b_init`
- `crypto\crypto_blake2b_keyed`
- `crypto\crypto_blake2b_keyed_init`
- `crypto\crypto_blake2b_update`
- `crypto\crypto_generichash`
- `crypto\crypto_generichash_blake2b`
- `crypto\crypto_generichash_blake2b_bytes`
- `crypto\crypto_generichash_blake2b_bytes_max`
- `crypto\crypto_generichash_blake2b_bytes_min`
- `crypto\crypto_generichash_blake2b_final`
- `crypto\crypto_generichash_blake2b_init`
- `crypto\crypto_generichash_blake2b_init_salt_personal`
- `crypto\crypto_generichash_blake2b_keybytes`
- `crypto\crypto_generichash_blake2b_keybytes_max`
- `crypto\crypto_generichash_blake2b_keybytes_min`
- `crypto\crypto_generichash_blake2b_keygen`
- `crypto\crypto_generichash_blake2b_personalbytes`
- `crypto\crypto_generichash_blake2b_salt_personal`
- `crypto\crypto_generichash_blake2b_saltbytes`
- `crypto\crypto_generichash_blake2b_statebytes`
- `crypto\crypto_generichash_blake2b_update`
- `crypto\crypto_generichash_bytes`
- `crypto\crypto_generichash_bytes_max`
- `crypto\crypto_generichash_bytes_min`
- `crypto\crypto_generichash_final`
- `crypto\crypto_generichash_init`
- `crypto\crypto_generichash_keybytes`
- `crypto\crypto_generichash_keybytes_max`
- `crypto\crypto_generichash_keybytes_min`
- `crypto\crypto_generichash_keygen`
- `crypto\crypto_generichash_primitive`
- `crypto\crypto_generichash_statebytes`
- `crypto\crypto_generichash_update`

### Контексты хеширования и проверки хеша

Общие операции выбирают алгоритм, накапливают входные данные и получают или сравнивают итог.

- `crypto\crypto_hash`
- `crypto\crypto_hash_bytes`
- `crypto\crypto_hash_primitive`
- `crypto\mbedtls_internal_ripemd160_process` — Обработать блок данных алгоритмом RIPEMD-160.
- `crypto\mbedtls_md` — Вычислить хеш буфера выбранным алгоритмом за один вызов.
- `crypto\mbedtls_md_clone` — Скопировать состояние контекста хеширования.
- `crypto\mbedtls_md_file` — Вычислить хеш содержимого заданного файла.
- `crypto\mbedtls_md_finish` — Завершить вычисление хеша и записать результат в выходной буфер.
- `crypto\mbedtls_md_free` — Очистить внутренние данные `ctx` и освободить вложенные структуры, сохранив сам `ctx`.
- `crypto\mbedtls_md_get_name` — Получить имя хеш-алгоритма из заданной структуры сведений о нём.
- `crypto\mbedtls_md_get_size` — Получить размер хеша из структуры сведений об алгоритме.
- `crypto\mbedtls_md_get_size_from_type` — Получить размер хеша по его типу.
- `crypto\mbedtls_md_get_type` — Получить тип хеша из структуры сведений об алгоритме.
- `crypto\mbedtls_md_info_from_ctx` — Получить сведения о хеш-алгоритме из заданного контекста.
- `crypto\mbedtls_md_info_from_string` — Получить сведения о хеш-алгоритме по его имени.
- `crypto\mbedtls_md_info_from_type` — Получить сведения о хеш-алгоритме по его типу.
- `crypto\mbedtls_md_init` — Инициализировать контекст хеширования без привязки к конкретному алгоритму.
- `crypto\mbedtls_md_list` — Получить список хеш-алгоритмов, поддерживаемых общим модулем хеширования.
- `crypto\mbedtls_md_psa_alg_from_type` — Получить идентификатор алгоритма PSA по заданному типу хеша.
- `crypto\mbedtls_md_setup` — Выбрать хеш-алгоритм и выделить внутренние структуры.
- `crypto\mbedtls_md_starts` — Начать вычисление хеша.
- `crypto\mbedtls_md_type_from_psa_alg` — Получить тип хеша по идентификатору алгоритма PSA.
- `crypto\mbedtls_md_update` — Передать буфер в текущее вычисление хеша.
- `crypto\mbedtls_ripemd160` — Вычислить RIPEMD-160 входного буфера.
- `crypto\mbedtls_ripemd160_clone` — Скопировать состояние контекста RIPEMD-160.
- `crypto\mbedtls_ripemd160_finish`
- `crypto\mbedtls_ripemd160_free`
- `crypto\mbedtls_ripemd160_init`
- `crypto\mbedtls_ripemd160_self_test`
- `crypto\mbedtls_ripemd160_starts`
- `crypto\mbedtls_ripemd160_update`
- `crypto\psa_can_do_hash` — Проверить поддержку указанного алгоритма хеширования в PSA.
- `crypto\psa_hash_abort` — Прервать вычисление хеша.
- `crypto\psa_hash_clone` — Скопировать операцию хеширования.
- `crypto\psa_hash_compare` — Вычислить хеш сообщения и сравнить с эталонным значением.
- `crypto\psa_hash_compute` — Вычислить хеш сообщения.
- `crypto\psa_hash_finish` — Завершить вычисление хеша сообщения.
- `crypto\psa_hash_operation_init`
- `crypto\psa_hash_setup` — Подготовить поэтапное вычисление хеша.
- `crypto\psa_hash_update` — Добавить фрагмент сообщения к последовательному вычислению хеша.
- `crypto\psa_hash_verify` — Завершить вычисление хеша и сравнить с ожидаемым значением.

### SHA-2

SHA-256 и SHA-512 имеют отдельные состояния и размеры результата; update принимает очередную часть входа.

- `crypto\crypto_hash_sha256`
- `crypto\crypto_hash_sha256_bytes`
- `crypto\crypto_hash_sha256_final`
- `crypto\crypto_hash_sha256_init`
- `crypto\crypto_hash_sha256_statebytes`
- `crypto\crypto_hash_sha256_update`
- `crypto\crypto_hash_sha512`
- `crypto\crypto_hash_sha512_bytes`
- `crypto\crypto_hash_sha512_final`
- `crypto\crypto_hash_sha512_init`
- `crypto\crypto_hash_sha512_statebytes`
- `crypto\crypto_hash_sha512_update`
- `crypto\mbedtls_internal_sha256_process` — Обработать один блок данных в текущем вычислении SHA-256.
- `crypto\mbedtls_internal_sha512_process` — Обработать один блок данных в текущем вычислении SHA-512.
- `crypto\mbedtls_sha224_self_test` — Выполнить самопроверку SHA-224.
- `crypto\mbedtls_sha256` — Вычислить хеш SHA-224 или SHA-256 буфера.
- `crypto\mbedtls_sha256_clone` — Скопировать состояние контекста SHA-256.
- `crypto\mbedtls_sha256_finish` — Завершить вычисление SHA-256 и записать результат в выходной буфер.
- `crypto\mbedtls_sha256_free` — Очистить контекст SHA-256.
- `crypto\mbedtls_sha256_init` — Инициализировать контекст SHA-256.
- `crypto\mbedtls_sha256_self_test` — Выполнить самопроверку SHA-256.
- `crypto\mbedtls_sha256_starts` — Начать вычисление хеша SHA-224 или SHA-256.
- `crypto\mbedtls_sha256_update` — Передать буфер в текущее вычисление хеша SHA-256.
- `crypto\mbedtls_sha384_self_test` — Выполнить самопроверку SHA-384.
- `crypto\mbedtls_sha512` — Вычислить хеш SHA-512 или SHA-384 буфера.
- `crypto\mbedtls_sha512_clone` — Скопировать состояние контекста SHA-512.
- `crypto\mbedtls_sha512_finish` — Завершить вычисление SHA-512 и записать результат в выходной буфер.
- `crypto\mbedtls_sha512_free` — Очистить контекст SHA-512.
- `crypto\mbedtls_sha512_init` — Инициализировать контекст SHA-512.
- `crypto\mbedtls_sha512_self_test` — Выполнить самопроверку SHA-512.
- `crypto\mbedtls_sha512_starts` — Начать вычисление хеша SHA-384 или SHA-512.
- `crypto\mbedtls_sha512_update` — Передать буфер в текущее вычисление хеша SHA-512.

### SHA-3 и Keccak

Семейство включает операции над состоянием Keccak и функции получения результата на его основе.

- `crypto\crypto_hash_sha3256`
- `crypto\crypto_hash_sha3256_bytes`
- `crypto\crypto_hash_sha3256_final`
- `crypto\crypto_hash_sha3256_init`
- `crypto\crypto_hash_sha3256_statebytes`
- `crypto\crypto_hash_sha3256_update`
- `crypto\crypto_hash_sha3512`
- `crypto\crypto_hash_sha3512_bytes`
- `crypto\crypto_hash_sha3512_final`
- `crypto\crypto_hash_sha3512_init`
- `crypto\crypto_hash_sha3512_statebytes`
- `crypto\crypto_hash_sha3512_update`
- `crypto\mbedtls_sha3` — Вычислить хеш SHA-3 буфера.
- `crypto\mbedtls_sha3_clone` — Скопировать состояние контекста SHA-3.
- `crypto\mbedtls_sha3_finish` — Завершить вычисление SHA-3 и записать результат в выходной буфер.
- `crypto\mbedtls_sha3_free` — Очистить контекст SHA-3.
- `crypto\mbedtls_sha3_init` — Инициализировать контекст SHA-3.
- `crypto\mbedtls_sha3_self_test` — Выполнить самопроверку SHA3-224, SHA3-256, SHA3-384 и SHA3-512.
- `crypto\mbedtls_sha3_starts` — Начать вычисление хеша SHA-3.
- `crypto\mbedtls_sha3_update` — Передать буфер в текущее вычисление хеша SHA-3.

### Короткие хеши с ключом

Эти функции вычисляют короткий результат с заданным ключом.

- `crypto\crypto_shorthash`
- `crypto\crypto_shorthash_bytes`
- `crypto\crypto_shorthash_keybytes`
- `crypto\crypto_shorthash_keygen`
- `crypto\crypto_shorthash_primitive`
- `crypto\crypto_shorthash_siphash24`
- `crypto\crypto_shorthash_siphash24_bytes`
- `crypto\crypto_shorthash_siphash24_keybytes`
- `crypto\crypto_shorthash_siphashx24`
- `crypto\crypto_shorthash_siphashx24_bytes`
- `crypto\crypto_shorthash_siphashx24_keybytes`

### SHAKE и расширяемый выход

Длина получаемого выхода задаётся потребителем поддерживающей это функции.

- `crypto\crypto_xof_shake128`
- `crypto\crypto_xof_shake128_blockbytes`
- `crypto\crypto_xof_shake128_domain_standard`
- `crypto\crypto_xof_shake128_init`
- `crypto\crypto_xof_shake128_init_with_domain`
- `crypto\crypto_xof_shake128_squeeze`
- `crypto\crypto_xof_shake128_statebytes`
- `crypto\crypto_xof_shake128_update`
- `crypto\crypto_xof_shake256`
- `crypto\crypto_xof_shake256_blockbytes`
- `crypto\crypto_xof_shake256_domain_standard`
- `crypto\crypto_xof_shake256_init`
- `crypto\crypto_xof_shake256_init_with_domain`
- `crypto\crypto_xof_shake256_squeeze`
- `crypto\crypto_xof_shake256_statebytes`
- `crypto\crypto_xof_shake256_update`
- `crypto\crypto_xof_turboshake128`
- `crypto\crypto_xof_turboshake128_blockbytes`
- `crypto\crypto_xof_turboshake128_domain_standard`
- `crypto\crypto_xof_turboshake128_init`
- `crypto\crypto_xof_turboshake128_init_with_domain`
- `crypto\crypto_xof_turboshake128_squeeze`
- `crypto\crypto_xof_turboshake128_statebytes`
- `crypto\crypto_xof_turboshake128_update`
- `crypto\crypto_xof_turboshake256`
- `crypto\crypto_xof_turboshake256_blockbytes`
- `crypto\crypto_xof_turboshake256_domain_standard`
- `crypto\crypto_xof_turboshake256_init`
- `crypto\crypto_xof_turboshake256_init_with_domain`
- `crypto\crypto_xof_turboshake256_squeeze`
- `crypto\crypto_xof_turboshake256_statebytes`
- `crypto\crypto_xof_turboshake256_update`

### MD2, MD4 и MD5

Для каждого алгоритма предусмотрены своё состояние, обработка частей и получение результата.

- `crypto\mbedtls_internal_md5_process` — Обработать блок данных алгоритмом MD5.
- `crypto\mbedtls_md5` — Вычислить MD5 входного буфера.
- `crypto\mbedtls_md5_clone` — Скопировать состояние контекста MD5.
- `crypto\mbedtls_md5_finish`
- `crypto\mbedtls_md5_free`
- `crypto\mbedtls_md5_init`
- `crypto\mbedtls_md5_self_test`
- `crypto\mbedtls_md5_starts`
- `crypto\mbedtls_md5_update`

### SHA-1

Однократная и потоковая формы дают результат одного выбранного алгоритма.

- `crypto\mbedtls_internal_sha1_process` — Обработать блок данных алгоритмом SHA-1.
- `crypto\mbedtls_sha1` — Вычислить хеш SHA-1 буфера.
- `crypto\mbedtls_sha1_clone` — Скопировать состояние контекста SHA-1.
- `crypto\mbedtls_sha1_finish` — Завершить вычисление SHA-1 и записать результат в выходной буфер.
- `crypto\mbedtls_sha1_free` — Очистить контекст SHA-1.
- `crypto\mbedtls_sha1_init` — Инициализировать контекст SHA-1.
- `crypto\mbedtls_sha1_self_test` — Выполнить самопроверку SHA-1.
- `crypto\mbedtls_sha1_starts` — Начать вычисление хеша SHA-1.
- `crypto\mbedtls_sha1_update` — Передать буфер в текущее вычисление хеша SHA-1.

### Перестановка Keccak

Операции инициализируют состояние, применяют перестановку и читают или изменяют его байты.

- `crypto\crypto_core_keccak1600_extract_bytes`
- `crypto\crypto_core_keccak1600_init`
- `crypto\crypto_core_keccak1600_permute_12`
- `crypto\crypto_core_keccak1600_permute_24`
- `crypto\crypto_core_keccak1600_statebytes`
- `crypto\crypto_core_keccak1600_xor_bytes`

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
