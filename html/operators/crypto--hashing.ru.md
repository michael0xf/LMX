# Криптографические хеши

Криптографические хеши — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state` | Состояние BLAKE2b; init фиксирует длину хеша и ключ, update добавляет части, final записывает результат. |
| `message`, `message_size`, `in`, `inlen` | Входные байты и длина сообщения в байтах. |
| `hash`, `hash_size`, `out`, `outlen` | Буфер результата выбранной длины. Monocypher допускает 1…64 байта; границы libsodium generichash возвращают bytes_min/bytes_max. |
| `key`, `key_size`, `keylen`, `k`, `salt`, `personal` | Optional `key` включает keyed hashing; `salt`/`personal` — отдельные фиксированные поля BLAKE2b. Размеры задаются аргументами или size-функциями семейства. |

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L673)
- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L688)
- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L701)
- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L714)
- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L731)
- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L746)
- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7846)
- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7863)
- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4316)
- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4322)
- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4328)
- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7880)
- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7894)
- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7909)
- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4334)
- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4340)
- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4346)
- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7926)
- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4352)
- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7938)
- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4358)
- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4364)
- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7957)
- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4370)
- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4376)
- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4382)
- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7971)
- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7985)
- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4388)
- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4394)
- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4400)
- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8000)
- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8012)
- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4406)
- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8023)

### Контексты хеширования и проверки хеша

Общие операции выбирают алгоритм, накапливают входные данные и получают или сравнивают итог.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Состояние `hash` сохраняет вычисление между update и finish; clone получает отдельные источник и назначение. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | Идентификатор или descriptor выбирает `hash`; Mbed TLS setup использует `hmac` для подготовки `hmac`-возможности контекста. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Вход — байты с длиной либо файл `path`. `internal_process` RIPEMD-160 получает один полный блок. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish записывает `hash` в буфер заданной ёмкости; compare/verify читает ожидаемый `hash`. `hash_length` сообщает длину или задаёт её в форме verify. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8037)
- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4412)
- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8051)
- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14045) — Обработать блок данных алгоритмом RIPEMD-160.
- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14265) — Вычислить хеш буфера выбранным алгоритмом за один вызов.
- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14370) — Скопировать состояние контекста хеширования.
- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14383) — Вычислить хеш содержимого заданного файла.
- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14397) — Завершить вычисление хеша и записать результат в выходной буфер.
- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14410) — Очистить внутренние данные `ctx` и освободить вложенные структуры, сохранив сам `ctx`.
- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14422) — Получить имя хеш-алгоритма из заданной структуры сведений о нём.
- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14434) — Получить размер хеша из структуры сведений об алгоритме.
- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14446) — Получить размер хеша по его типу.
- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14458) — Получить тип хеша из структуры сведений об алгоритме.
- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14540) — Получить сведения о хеш-алгоритме из заданного контекста.
- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14552) — Получить сведения о хеш-алгоритме по его имени.
- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14564) — Получить сведения о хеш-алгоритме по его типу.
- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14576) — Инициализировать контекст хеширования без привязки к конкретному алгоритму.
- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14588) — Получить список хеш-алгоритмов, поддерживаемых общим модулем хеширования.
- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14599) — Получить идентификатор алгоритма PSA по заданному типу хеша.
- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14611) — Выбрать хеш-алгоритм и выделить внутренние структуры.
- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14625) — Начать вычисление хеша.
- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14637) — Получить тип хеша по идентификатору алгоритма PSA.
- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14649) — Передать буфер в текущее вычисление хеша.
- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17148) — Вычислить RIPEMD-160 входного буфера.
- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17162) — Скопировать состояние контекста RIPEMD-160.
- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17175)
- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17188)
- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17200)
- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9359)
- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17212)
- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17224)
- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21734) — Проверить поддержку указанного алгоритма хеширования в PSA.
- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22276) — Прервать вычисление хеша.
- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22288) — Скопировать операцию хеширования.
- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22301) — Вычислить хеш сообщения и сравнить с эталонным значением.
- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22317) — Вычислить хеш сообщения.
- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22334) — Завершить вычисление хеша сообщения.
- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22349)
- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22360) — Подготовить поэтапное вычисление хеша.
- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22373) — Добавить фрагмент сообщения к последовательному вычислению хеша.
- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22387) — Завершить вычисление хеша и сравнить с ожидаемым значением.

### SHA-2

SHA-256 и SHA-512 имеют отдельные состояния и размеры результата; update принимает очередную часть входа.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | Состояние выбранного SHA-2; clone копирует промежуточное вычисление. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update читает очередные байты; `internal_process` получает полный блок: 64 байта для SHA-256, 128 для SHA-512. |
| `is224`, `is384`, `output`, `out` | `is224` выбирает SHA-224 вместо SHA-256, `is384` — SHA-384 вместо SHA-512. Используйте выходной буфер по контракту функции: SHA-256 API объявляет 32 байта, SHA-512 API — 64. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8062)
- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4418)
- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8076)
- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8089)
- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4424)
- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8101)
- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8221)
- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4454)
- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8235)
- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8248)
- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4460)
- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8260)
- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14071) — Обработать один блок данных в текущем вычислении SHA-256.
- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14084) — Обработать один блок данных в текущем вычислении SHA-512.
- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9383) — Выполнить самопроверку SHA-224.
- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17876) — Вычислить хеш SHA-224 или SHA-256 буфера.
- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17891) — Скопировать состояние контекста SHA-256.
- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17904) — Завершить вычисление SHA-256 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17917) — Очистить контекст SHA-256.
- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17929) — Инициализировать контекст SHA-256.
- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9391) — Выполнить самопроверку SHA-256.
- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17941) — Начать вычисление хеша SHA-224 или SHA-256.
- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17954) — Передать буфер в текущее вычисление хеша SHA-256.
- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9399) — Выполнить самопроверку SHA-384.
- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18062) — Вычислить хеш SHA-512 или SHA-384 буфера.
- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18077) — Скопировать состояние контекста SHA-512.
- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18090) — Завершить вычисление SHA-512 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18103) — Очистить контекст SHA-512.
- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18115) — Инициализировать контекст SHA-512.
- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9415) — Выполнить самопроверку SHA-512.
- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18127) — Начать вычисление хеша SHA-384 или SHA-512.
- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18140) — Передать буфер в текущее вычисление хеша SHA-512.

### SHA-3 и Keccak

Семейство включает операции над состоянием Keccak и функции получения результата на его основе.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | `state` хранит SHA-3; Mbed TLS `id` выбирает его размер, clone копирует состояние из `src` в `dst`. |
| `input`, `ilen`, `in`, `inlen` | Байты сообщения и их длина. |
| `output`, `olen`, `out` | Выходной буфер принимает hash выбранного размера. Libsodium SHA3-256/512 записывает 32/64 байта; Mbed TLS получает ёмкость `olen`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8115)
- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4430)
- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8129)
- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8142)
- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4436)
- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8154)
- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8168)
- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4442)
- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8182)
- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8195)
- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4448)
- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8207)
- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17968) — Вычислить хеш SHA-3 буфера.
- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17984) — Скопировать состояние контекста SHA-3.
- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17997) — Завершить вычисление SHA-3 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18011) — Очистить контекст SHA-3.
- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18023) — Инициализировать контекст SHA-3.
- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9407) — Выполнить самопроверку SHA3-224, SHA3-256, SHA3-384 и SHA3-512.
- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18035) — Начать вычисление хеша SHA-3.
- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L18048) — Передать буфер в текущее вычисление хеша SHA-3.

### Короткие хеши с ключом

Эти функции вычисляют короткий результат с заданным ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `inlen` | Входные байты сообщения и их количество. |
| `k` | 16-байтовый ключ SipHash; keygen заполняет его новым значением. |
| `out` | SipHash-2-4 записывает 8 байтов, SipHash-x-2-4 — 16. Запросы байты/keybytes возвращают размеры выбранного семейства. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9966)
- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5360)
- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5366)
- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9981)
- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L9993)
- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10004)
- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5372)
- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5378)
- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10019)
- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5384)
- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5390)

### SHAKE и расширяемый выход

Длина получаемого выхода задаётся потребителем поддерживающей это функции.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `domain` | `state` хранит SHAKE/TurboSHAKE; init_with_domain выбирает байт разделения доменов для этого вычисления. |
| `in`, `inlen` | Update добавляет `inlen` входных байтов до перехода к squeeze. |
| `out`, `outlen` | Squeeze записывает `outlen` байтов; последующие squeeze продолжают тот же выходной поток. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10911)
- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5630)
- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10926)
- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10937)
- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10949)
- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10962)
- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5636)
- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10976)
- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10990)
- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5642)
- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11005)
- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11016)
- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11028)
- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11041)
- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5648)
- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11055)
- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11069)
- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5654)
- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11084)
- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11095)
- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11107)
- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11120)
- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5660)
- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11134)
- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11148)
- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5666)
- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11163)
- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11174)
- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11186)
- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11199)
- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5672)
- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11213)

### MD2, MD4 и MD5

Для каждого алгоритма предусмотрены своё состояние, обработка частей и получение результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 16 байтов результата MD5; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14032) — Обработать блок данных алгоритмом MD5.
- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14280) — Вычислить MD5 входного буфера.
- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14294) — Скопировать состояние контекста MD5.
- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14307)
- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14320)
- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14332)
- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9278)
- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14344)
- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14356)

### SHA-1

Однократная и потоковая формы дают результат одного выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 20 байтов результата SHA-1; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14058) — Обработать блок данных алгоритмом SHA-1.
- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17786) — Вычислить хеш SHA-1 буфера.
- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17800) — Скопировать состояние контекста SHA-1.
- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17813) — Завершить вычисление SHA-1 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17826) — Очистить контекст SHA-1.
- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17838) — Инициализировать контекст SHA-1.
- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9375) — Выполнить самопроверку SHA-1.
- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17850) — Начать вычисление хеша SHA-1.
- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L17862) — Передать буфер в текущее вычисление хеша SHA-1.

### Перестановка Keccak

Операции инициализируют состояние, применяют перестановку и читают или изменяют его байты.

| Аргументы | Назначение и применение |
| --- | --- |
| `state` | Состояние Keccak-f[1600] содержит 25 слов по 64 бита; permutation обновляет его на месте. |
| `bytes`, `offset`, `length` | Inject XOR-добавляет входные байты в состояние, extract читает байты из него. `offset` и `length` выбирают байтовый участок состояния. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7564)
- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7579)
- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7591)
- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7603)
- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4214)
- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7615)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
