# Криптографические хеши

Криптографические хеши — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Хеш преобразует сообщение произвольной длины в результат заданного размера. Однократная форма принимает весь вход; потоковая — состояние и последовательные части. Размер результата и наличие ключа зависят от выбранного семейства.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L27484)
- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L27485)
- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L27486)
- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L27487)
- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L27488)
- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L27489)
- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L27655)
- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L27656)
- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27657)
- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27658)
- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27659)
- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L27660)
- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L27661)
- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L27662)
- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27663)
- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27664)
- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27665)
- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27666)
- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27667)
- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L27668)
- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27669)
- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27670)
- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L27671)
- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27672)
- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27673)
- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27674)
- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L27675)
- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L27676)
- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27677)
- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L27678)
- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L27679)
- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27680)
- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27681)
- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27682)
- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L27683)

### Контексты хеширования и проверки хеша

Общие операции выбирают алгоритм, накапливают входные данные и получают или сравнивают итог.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Состояние `hash` сохраняет вычисление между update и finish; clone получает отдельные источник и назначение. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | Идентификатор или descriptor выбирает `hash`; Mbed TLS setup использует `hmac` для подготовки `hmac`-возможности контекста. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Вход — байты с длиной либо файл `path`. `internal_process` RIPEMD-160 получает один полный блок. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish записывает `hash` в буфер заданной ёмкости; compare/verify читает ожидаемый `hash`. `hash_length` сообщает длину или задаёт её в форме verify. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L27687)
- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27688)
- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L27689)
- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L28491) — Обработать блок данных алгоритмом RIPEMD-160.
- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L28507) — Вычислить хеш буфера выбранным алгоритмом за один вызов.
- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28516) — Скопировать состояние контекста хеширования.
- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L28517) — Вычислить хеш содержимого заданного файла.
- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28518) — Завершить вычисление хеша и записать результат в выходной буфер.
- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L28519) — Очистить внутренние данные `ctx` и освободить вложенные структуры, сохранив сам `ctx`.
- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L28520) — Получить имя хеш-алгоритма из заданной структуры сведений о нём.
- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L28521) — Получить размер хеша из структуры сведений об алгоритме.
- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28522) — Получить размер хеша по его типу.
- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28523) — Получить тип хеша из структуры сведений об алгоритме.
- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L28529) — Получить сведения о хеш-алгоритме из заданного контекста.
- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L28530) — Получить сведения о хеш-алгоритме по его имени.
- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28531) — Получить сведения о хеш-алгоритме по его типу.
- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L28532) — Инициализировать контекст хеширования без привязки к конкретному алгоритму.
- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L28533) — Получить список хеш-алгоритмов, поддерживаемых общим модулем хеширования.
- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28534) — Получить идентификатор алгоритма PSA по заданному типу хеша.
- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28535) — Выбрать хеш-алгоритм и выделить внутренние структуры.
- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28536) — Начать вычисление хеша.
- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28537) — Получить тип хеша по идентификатору алгоритма PSA.
- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L28538) — Передать буфер в текущее вычисление хеша.
- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L28714) — Вычислить RIPEMD-160 входного буфера.
- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28715) — Скопировать состояние контекста RIPEMD-160.
- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28716)
- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L28717)
- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L28718)
- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28719)
- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28720)
- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L28721)
- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L28831) — Проверить поддержку указанного алгоритма хеширования в PSA.
- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28871) — Прервать вычисление хеша.
- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28872) — Скопировать операцию хеширования.
- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L28873) — Вычислить хеш сообщения и сравнить с эталонным значением.
- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L28874) — Вычислить хеш сообщения.
- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28875) — Завершить вычисление хеша сообщения.
- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28876)
- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28877) — Подготовить поэтапное вычисление хеша.
- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L28878) — Добавить фрагмент сообщения к последовательному вычислению хеша.
- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L28879) — Завершить вычисление хеша и сравнить с ожидаемым значением.

### SHA-2

SHA-256 и SHA-512 имеют отдельные состояния и размеры результата; update принимает очередную часть входа.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | Состояние выбранного SHA-2; clone копирует промежуточное вычисление. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update читает очередные байты; `internal_process` получает полный блок: 64 байта для SHA-256, 128 для SHA-512. |
| `is224`, `is384`, `output`, `out` | `is224` выбирает SHA-224 вместо SHA-256, `is384` — SHA-384 вместо SHA-512. Используйте выходной буфер по контракту функции: SHA-256 API объявляет 32 байта, SHA-512 API — 64. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L27690)
- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27691)
- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L27692)
- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L27693)
- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27694)
- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L27695)
- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L27708)
- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27709)
- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L27710)
- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L27711)
- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27712)
- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L27713)
- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L28493) — Обработать один блок данных в текущем вычислении SHA-256.
- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L28494) — Обработать один блок данных в текущем вычислении SHA-512.
- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28766) — Выполнить самопроверку SHA-224.
- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L28767) — Вычислить хеш SHA-224 или SHA-256 буфера.
- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28768) — Скопировать состояние контекста SHA-256.
- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28769) — Завершить вычисление SHA-256 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L28770) — Очистить контекст SHA-256.
- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L28771) — Инициализировать контекст SHA-256.
- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28772) — Выполнить самопроверку SHA-256.
- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28773) — Начать вычисление хеша SHA-224 или SHA-256.
- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L28774) — Передать буфер в текущее вычисление хеша SHA-256.
- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28776) — Выполнить самопроверку SHA-384.
- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L28784) — Вычислить хеш SHA-512 или SHA-384 буфера.
- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28785) — Скопировать состояние контекста SHA-512.
- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28786) — Завершить вычисление SHA-512 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L28787) — Очистить контекст SHA-512.
- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L28788) — Инициализировать контекст SHA-512.
- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28789) — Выполнить самопроверку SHA-512.
- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28790) — Начать вычисление хеша SHA-384 или SHA-512.
- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L28791) — Передать буфер в текущее вычисление хеша SHA-512.

### SHA-3 и Keccak

Семейство включает операции над состоянием Keccak и функции получения результата на его основе.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | `state` хранит SHA-3; Mbed TLS `id` выбирает его размер, clone копирует состояние из `src` в `dst`. |
| `input`, `ilen`, `in`, `inlen` | Байты сообщения и их длина. |
| `output`, `olen`, `out` | Выходной буфер принимает hash выбранного размера. Libsodium SHA3-256/512 записывает 32/64 байта; Mbed TLS получает ёмкость `olen`. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L27696)
- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27697)
- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L27698)
- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L27699)
- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27700)
- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L27701)
- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L27702)
- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27703)
- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L27704)
- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L27705)
- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27706)
- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L27707)
- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L28775) — Вычислить хеш SHA-3 буфера.
- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28777) — Скопировать состояние контекста SHA-3.
- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28778) — Завершить вычисление SHA-3 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L28779) — Очистить контекст SHA-3.
- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L28780) — Инициализировать контекст SHA-3.
- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28781) — Выполнить самопроверку SHA3-224, SHA3-256, SHA3-384 и SHA3-512.
- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28782) — Начать вычисление хеша SHA-3.
- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L28783) — Передать буфер в текущее вычисление хеша SHA-3.

### Короткие хеши с ключом

Эти функции вычисляют короткий результат с заданным ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `inlen` | Входные байты сообщения и их количество. |
| `k` | 16-байтовый ключ SipHash; keygen заполняет его новым значением. |
| `out` | SipHash-2-4 записывает 8 байтов, SipHash-x-2-4 — 16. Запросы байты/keybytes возвращают размеры выбранного семейства. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L28002)
- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28003)
- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28004)
- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28005)
- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28006)
- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L28007)
- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28008)
- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28009)
- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L28010)
- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L28011)
- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28012)

### SHAKE и расширяемый выход

Длина получаемого выхода задаётся потребителем поддерживающей это функции.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `domain` | `state` хранит SHAKE/TurboSHAKE; init_with_domain выбирает байт разделения доменов для этого вычисления. |
| `in`, `inlen` | Update добавляет `inlen` входных байтов до перехода к squeeze. |
| `out`, `outlen` | Squeeze записывает `outlen` байтов; последующие squeeze продолжают тот же выходной поток. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L28124)
- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28125)
- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28126)
- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L28127)
- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28128)
- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28129)
- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28130)
- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L28131)
- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L28132)
- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28133)
- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28134)
- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L28135)
- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28136)
- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28137)
- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28138)
- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L28139)
- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L28140)
- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28141)
- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28142)
- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L28143)
- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28144)
- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28145)
- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28146)
- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L28147)
- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L28148)
- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L28149)
- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L28150)
- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L28151)
- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L28152)
- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L28153)
- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28154)
- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L28155)

### MD2, MD4 и MD5

Для каждого алгоритма предусмотрены своё состояние, обработка частей и получение результата.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 16 байтов результата MD5; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L28490) — Обработать блок данных алгоритмом MD5.
- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L28508) — Вычислить MD5 входного буфера.
- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28509) — Скопировать состояние контекста MD5.
- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28510)
- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L28511)
- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L28512)
- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28513)
- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28514)
- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L28515)

### SHA-1

Однократная и потоковая формы дают результат одного выбранного алгоритма.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `dst`, `src` | `ctx` хранит состояние хеша; clone копирует его из `src` в `dst`. |
| `input`, `ilen`, `data` | `input`/`ilen` задаёт очередные байты сообщения; `internal_process` получает один полный блок выбранного хеша. |
| `output`, `verbose` | `output` принимает 20 байтов результата SHA-1; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L28492) — Обработать блок данных алгоритмом SHA-1.
- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L28758) — Вычислить хеш SHA-1 буфера.
- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L28759) — Скопировать состояние контекста SHA-1.
- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28760) — Завершить вычисление SHA-1 и записать результат в выходной буфер.
- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L28761) — Очистить контекст SHA-1.
- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L28762) — Инициализировать контекст SHA-1.
- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28763) — Выполнить самопроверку SHA-1.
- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28764) — Начать вычисление хеша SHA-1.
- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L28765) — Передать буфер в текущее вычисление хеша SHA-1.

### Перестановка Keccak

Операции инициализируют состояние, применяют перестановку и читают или изменяют его байты.

| Аргументы | Назначение и применение |
| --- | --- |
| `state` | Состояние Keccak-f[1600] содержит 25 слов по 64 бита; permutation обновляет его на месте. |
| `bytes`, `offset`, `length` | Inject XOR-добавляет входные байты в состояние, extract читает байты из него. `offset` и `length` выбирают байтовый участок состояния. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27597)
- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L27598)
- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L27599)
- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L27600)
- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L27601)
- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27602)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
