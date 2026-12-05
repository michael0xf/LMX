# Криптографические хеши

Криптографические хеши — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Хеш преобразует сообщение произвольной длины в результат заданного размера. Однократная форма принимает весь вход; потоковая — состояние и последовательные части. Размер результата и наличие ключа зависят от выбранного семейства.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2027) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L9314) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23176) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L23575)
- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L23842)
- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L23488)
- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L23533)
- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L23562)
- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L23424)
- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L3550)
- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L3555)
- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5219)
- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5221)
- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L5223)
- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L2680)
- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L2770)
- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L2738)
- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5225)
- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5227)
- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L5229)
- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L3995)
- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5231)
- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L3534)
- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5233)
- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5235)
- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L2863)
- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5237)
- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5239)
- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L5241)
- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L2685)
- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L2775)
- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5243)
- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L5245)
- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L5247)
- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L4000)
- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3773)
- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5249)
- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L2868)

### Контексты хеширования и проверки хеша

Общие операции выбирают алгоритм, накапливают входные данные и получают или сравнивают итог.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Состояние `hash` сохраняет вычисление между update и finish; clone получает отдельные источник и назначение. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | Идентификатор или descriptor выбирает `hash`; Mbed TLS setup использует `hmac` для подготовки `hmac`-возможности контекста. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Вход — байты с длиной либо файл `path`. `internal_process` RIPEMD-160 получает один полный блок. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish записывает `hash` в буфер заданной ёмкости; compare/verify читает ожидаемый `hash`. `hash_length` сообщает длину или задаёт её в форме verify. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L2816)
- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5251)
- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3778)
- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L10254) — Обработать блок данных алгоритмом RIPEMD-160.
- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L12465) — Вычислить хеш буфера выбранным алгоритмом за один вызов.
- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L15633) — Скопировать состояние контекста хеширования.
- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L15936) — Вычислить хеш содержимого заданного файла.
- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L15481) — Завершить вычисление хеша и записать результат в выходной буфер.
- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L15136) — Очистить внутренние данные `ctx` и освободить вложенные структуры, сохранив сам `ctx`.
- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L15914) — Получить имя хеш-алгоритма из заданной структуры сведений о нём.
- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L15919) — Получить размер хеша из структуры сведений об алгоритме.
- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L14466) — Получить размер хеша по его типу.
- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L15924) — Получить тип хеша из структуры сведений об алгоритме.
- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L15146) — Получить сведения о хеш-алгоритме из заданного контекста.
- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L15946) — Получить сведения о хеш-алгоритме по его имени.
- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L14471) — Получить сведения о хеш-алгоритме по его типу.
- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L15151) — Инициализировать контекст хеширования без привязки к конкретному алгоритму.
- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L14207) — Получить список хеш-алгоритмов, поддерживаемых общим модулем хеширования.
- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L14476) — Получить идентификатор алгоритма PSA по заданному типу хеша.
- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L10783) — Выбрать хеш-алгоритм и выделить внутренние структуры.
- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15156) — Начать вычисление хеша.
- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L16566) — Получить тип хеша по идентификатору алгоритма PSA.
- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L11727) — Передать буфер в текущее вычисление хеша.
- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L13087) — Вычислить RIPEMD-160 входного буфера.
- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L15638) — Скопировать состояние контекста RIPEMD-160.
- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L10352)
- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L15241)
- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L15246)
- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16630)
- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15251)
- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L11737)
- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L16505) — Проверить поддержку указанного алгоритма хеширования в PSA.
- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L16108) — Прервать вычисление хеша.
- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L16410) — Скопировать операцию хеширования.
- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L13961) — Вычислить хеш сообщения и сравнить с эталонным значением.
- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13946) — Вычислить хеш сообщения.
- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L12478) — Завершить вычисление хеша сообщения.
- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L14232)
- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L13606) — Подготовить поэтапное вычисление хеша.
- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L11950) — Добавить фрагмент сообщения к последовательному вычислению хеша.
- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L11933) — Завершить вычисление хеша и сравнить с ожидаемым значением.

### SHA-2

SHA-256 и SHA-512 имеют отдельные состояния и размеры результата; update принимает очередную часть входа.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | Состояние выбранного SHA-2; clone копирует промежуточное вычисление. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update читает очередные байты; `internal_process` получает полный блок: 64 байта для SHA-256, 128 для SHA-512. |
| `is224`, `is384`, `output`, `out` | `is224` выбирает SHA-224 вместо SHA-256, `is384` — SHA-384 вместо SHA-512. Используйте выходной буфер по контракту функции: SHA-256 API объявляет 32 байта, SHA-512 API — 64. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L2821)
- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5253)
- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L4823)
- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L4731)
- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5255)
- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2873)
- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L2836)
- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5265)
- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L4838)
- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L4746)
- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5267)
- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L2888)
- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L10264) — Обработать один блок данных в текущем вычислении SHA-256.
- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L10269) — Обработать один блок данных в текущем вычислении SHA-512.
- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16636) — Выполнить самопроверку SHA-224.
- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L13169) — Вычислить хеш SHA-224 или SHA-256 буфера.
- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L15653) — Скопировать состояние контекста SHA-256.
- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L15491) — Завершить вычисление SHA-256 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L15316) — Очистить контекст SHA-256.
- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L15321) — Инициализировать контекст SHA-256.
- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16638) — Выполнить самопроверку SHA-256.
- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L9641) — Начать вычисление хеша SHA-224 или SHA-256.
- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L11747) — Передать буфер в текущее вычисление хеша SHA-256.
- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16640) — Выполнить самопроверку SHA-384.
- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L13182) — Вычислить хеш SHA-512 или SHA-384 буфера.
- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L15663) — Скопировать состояние контекста SHA-512.
- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L15496) — Завершить вычисление SHA-512 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L15336) — Очистить контекст SHA-512.
- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L15341) — Инициализировать контекст SHA-512.
- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16644) — Выполнить самопроверку SHA-512.
- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L9652) — Начать вычисление хеша SHA-384 или SHA-512.
- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L11757) — Передать буфер в текущее вычисление хеша SHA-512.

### SHA-3 и Keccak

Семейство включает операции над состоянием Keccak и функции получения результата на его основе.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | `state` хранит SHA-3; Mbed TLS `id` выбирает его размер, clone копирует состояние из `src` в `dst`. |
| `input`, `ilen`, `in`, `inlen` | Байты сообщения и их длина. |
| `output`, `olen`, `out` | Выходной буфер принимает hash выбранного размера. Libsodium SHA3-256/512 записывает 32/64 байта; Mbed TLS получает ёмкость `olen`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L2826)
- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5257)
- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L4828)
- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L4736)
- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5259)
- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2878)
- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L2831)
- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5261)
- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L4833)
- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L4741)
- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5263)
- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L2883)
- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L9601) — Вычислить хеш SHA-3 буфера.
- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L15658) — Скопировать состояние контекста SHA-3.
- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L11822) — Завершить вычисление SHA-3 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L15326) — Очистить контекст SHA-3.
- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L15331) — Инициализировать контекст SHA-3.
- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16642) — Выполнить самопроверку SHA3-224, SHA3-256, SHA3-384 и SHA3-512.
- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L10455) — Начать вычисление хеша SHA-3.
- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L11752) — Передать буфер в текущее вычисление хеша SHA-3.

### Короткие хеши с ключом

Эти функции вычисляют короткий результат с заданным ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `inlen` | Входные байты сообщения и их количество. |
| `k` | 16-байтовый ключ SipHash; keygen заполняет его новым значением. |
| `out` | SipHash-2-4 записывает 8 байтов, SipHash-x-2-4 — 16. Запросы байты/keybytes возвращают размеры выбранного семейства. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L3109)
- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5557)
- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5559)
- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L4055)
- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L3858)
- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L3114)
- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5561)
- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5563)
- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L3119)
- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5565)
- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L5567)

### SHAKE и расширяемый выход

Длина получаемого выхода задаётся потребителем поддерживающей это функции.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `domain` | `state` хранит SHAKE/TurboSHAKE; init_with_domain выбирает байт разделения доменов для этого вычисления. |
| `in`, `inlen` | Update добавляет `inlen` входных байтов до перехода к squeeze. |
| `out`, `outlen` | Squeeze записывает `outlen` байтов; последующие squeeze продолжают тот же выходной поток. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L3569)
- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5647)
- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L3873)
- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L4766)
- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3616)
- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L2690)
- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5649)
- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L2903)
- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L3574)
- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5651)
- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L3878)
- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L4771)
- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3621)
- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L2695)
- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5653)
- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2908)
- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L3579)
- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5655)
- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L3883)
- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L4776)
- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3626)
- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L2700)
- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5657)
- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L2913)
- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L3584)
- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L5659)
- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L3888)
- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L4781)
- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3631)
- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L2705)
- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5661)
- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2918)

### MD2, MD4 и MD5

Для каждого алгоритма предусмотрены своё состояние, обработка частей и получение результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 16 байтов результата MD5; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L10249) — Обработать блок данных алгоритмом MD5.
- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L13082) — Вычислить MD5 входного буфера.
- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L15628) — Скопировать состояние контекста MD5.
- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L10347)
- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L15121)
- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L15126)
- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16618)
- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15131)
- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L11717)

### SHA-1

Однократная и потоковая формы дают результат одного выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 20 байтов результата SHA-1; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L10259) — Обработать блок данных алгоритмом SHA-1.
- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L13092) — Вычислить хеш SHA-1 буфера.
- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L15648) — Скопировать состояние контекста SHA-1.
- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L10357) — Завершить вычисление SHA-1 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L15301) — Очистить контекст SHA-1.
- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L15306) — Инициализировать контекст SHA-1.
- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16634) — Выполнить самопроверку SHA-1.
- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15311) — Начать вычисление хеша SHA-1.
- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L11742) — Передать буфер в текущее вычисление хеша SHA-1.

### Перестановка Keccak

Операции инициализируют состояние, применяют перестановку и читают или изменяют его байты.

| Аргументы | Назначение и применение |
| --- | --- |
| `state` | Состояние Keccak-f[1600] содержит 25 слов по 64 бита; permutation обновляет его на месте. |
| `bytes`, `offset`, `length` | Inject XOR-добавляет входные байты в состояние, extract читает байты из него. `offset` и `length` выбирают байтовый участок состояния. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2752)
- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L4716)
- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L4721)
- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L4726)
- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L5185)
- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2757)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
